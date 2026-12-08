"""vLLM wrapper shared by the evaluation and submission scripts.

`Engine.generate(messages, schemas)` returns one text per chat, decoded greedily under a
JSON schema. Tests substitute any object with the same `generate` method, so the rest
of the system never imports vLLM (the laptop cannot run models).
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Protocol


class Engine(Protocol):
    def generate(self, messages: list[list[dict]], schemas: list[dict]) -> list[str]: ...


def _sampling_params(schema: dict, max_tokens: int, logprobs: int | None = None):
    from vllm import SamplingParams
    kw = dict(temperature=0.0, max_tokens=max_tokens)
    if logprobs is not None:
        kw["logprobs"] = logprobs
    try:  # newer vLLM
        from vllm.sampling_params import StructuredOutputsParams
        return SamplingParams(**kw, structured_outputs=StructuredOutputsParams(json=schema))
    except ImportError:  # older vLLM
        from vllm.sampling_params import GuidedDecodingParams
        return SamplingParams(**kw, guided_decoding=GuidedDecodingParams(json=schema))


def _token_count(tok, m: list[dict]) -> int | None:
    """Count prompt tokens across transformers versions (plain list[int] or BatchEncoding dict)
    and tokenizers with or without `enable_thinking`."""
    for kw in (dict(tokenize=True, add_generation_prompt=True, enable_thinking=False),
               dict(tokenize=True, add_generation_prompt=True)):
        try:
            res = tok.apply_chat_template(m, **kw)
            if isinstance(res, dict) or hasattr(res, "input_ids"):
                ids = res["input_ids"] if isinstance(res, dict) else res.input_ids
                return len(ids[0]) if ids and isinstance(ids[0], list) else len(ids)
            return len(res)
        except TypeError:
            continue
        except Exception:  # noqa: BLE001
            return None
    return None


def _mean_logprob(output) -> float | None:
    """Mean chosen-token logprob across generated tokens of one vLLM CompletionOutput."""
    lp_seq = getattr(output, "logprobs", None)
    tok_ids = getattr(output, "token_ids", None)
    if not lp_seq or not tok_ids:
        return None
    vals = []
    for step_lp, tid in zip(lp_seq, tok_ids):
        if isinstance(step_lp, dict) and tid in step_lp:
            entry = step_lp[tid]
            val = getattr(entry, "logprob", entry)
            if isinstance(val, (int, float)):
                vals.append(float(val))
    return (sum(vals) / len(vals)) if vals else None


class VLLMEngine:
    """Greedy, schema-constrained chat generation; thinking disabled (Qwen3/3.5)."""

    def __init__(self, model: str, max_model_len: int = 4096, max_tokens: int = 64, seed: int = 0,
                 max_num_seqs: int = 128, gpu_memory_utilization: float = 0.85,
                 logprobs: int | None = None):
        """`max_num_seqs`: concurrent sequences. Hybrid models (Qwen3.5: Gated DeltaNet)
        need one state-cache block per sequence; vLLM's default (256) can exceed what
        fits next to the weights on a 24 GB L4, and the engine then refuses to start."""
        from vllm import LLM
        base = dict(model=model, dtype="auto", max_model_len=max_model_len,
                    gpu_memory_utilization=gpu_memory_utilization, max_num_seqs=max_num_seqs,
                    enable_prefix_caching=True, seed=seed)
        self.load_args = None
        last_err: Exception | None = None
        # Multimodal checkpoints (Qwen3.5): skip the vision encoder when this vLLM allows it.
        # Only an option this vLLM rejects moves on to the next one; any other error stops.
        for extra in (dict(language_model_only=True),
                      dict(limit_mm_per_prompt={"image": 0, "video": 0}), {}):
            try:
                self.llm = LLM(**base, **extra)
                self.load_args = extra
                break
            except (TypeError, ValueError) as e:
                last_err = e
                print(f"LLM({extra}) failed: {e}")
        if self.load_args is None:
            raise RuntimeError(f"could not load {model}") from last_err
        self.model = model
        self.max_tokens = max_tokens
        self.max_model_len = max_model_len
        self.seed = seed
        self.logprobs = logprobs
        self.skipped: set[int] = set()   # chats of the last call too long for the context window
        self.last_logprobs: list[float | None] = []
        import vllm
        self.vllm_version = vllm.__version__

    def _too_long(self, messages: list[list[dict]]) -> list[bool]:
        """Chats whose prompt would not fit in the context window (vLLM rejects the
        whole batch for one of them). Falls back to a conservative char estimate if the
        tokenizer is unavailable, so the guard is never silently disabled."""
        limit = self.max_model_len - self.max_tokens - 32
        try:
            tok = self.llm.get_tokenizer()
        except Exception:  # noqa: BLE001
            tok = None
        out = []
        for m in messages:
            n = _token_count(tok, m) if tok is not None else None
            if n is None:
                n = sum(len(turn.get("content", "")) for turn in m) // 3
            out.append(n > limit)
        return out

    def generate(self, messages: list[list[dict]], schemas: list[dict]) -> list[str]:
        """One text per chat; a chat too long for the context window gets "" (parsed as
        an invalid answer) instead of making vLLM reject the batch. Their positions are
        left in `self.skipped`, so the cache does not store these ""."""
        self.skipped = set()
        self.last_logprobs = [None] * len(messages)
        if not messages:
            return []
        long = self._too_long(messages)
        self.skipped = {i for i, x in enumerate(long) if x}
        keep = [i for i, x in enumerate(long) if not x]
        texts = [""] * len(messages)
        if keep:
            lp_k = getattr(self, "logprobs", None)
            sps = [_sampling_params(schemas[i], self.max_tokens, lp_k)
                   if lp_k is not None else _sampling_params(schemas[i], self.max_tokens)
                   for i in keep]
            outs = self.llm.chat([messages[i] for i in keep], sampling_params=sps, use_tqdm=True,
                                 chat_template_kwargs={"enable_thinking": False})
            for i, o in zip(keep, outs):
                texts[i] = o.outputs[0].text
                self.last_logprobs[i] = _mean_logprob(o.outputs[0])
        if len(keep) < len(messages):
            print(f"{len(messages) - len(keep)} chat(s) longer than the context window: answered with ''")
        return texts


class CachedEngine:
    """Disk cache in front of any engine: an interrupted run resumes where it stopped.

    Every answer is appended to a JSONL file (key = hash of model id + chat + schema)
    as soon as its chunk is generated; a later call only sends the missing chats to
    the wrapped engine. On Colab, put the file on Google Drive, which survives a
    disconnect (the local disk does not).
    """

    def __init__(self, engine, path: str | Path, model_id: str, chunk: int = 2000, verbose: bool = False):
        self.engine, self.path, self.model_id, self.chunk = engine, Path(path), model_id, chunk
        self.verbose = verbose
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.cache: dict[str, str] = {}
        if self.path.exists():
            cut = False
            with open(self.path, "rb") as fb:    # a line cut by a crash: end it, so the
                fb.seek(0, os.SEEK_END)          # next answer starts on a line of its own
                if fb.tell() > 0:
                    fb.seek(-1, os.SEEK_END)
                    cut = fb.read(1) != b"\n"
            if cut:
                with open(self.path, "ab") as fb:
                    fb.write(b"\n")
            with open(self.path, encoding="utf-8", errors="replace") as f:
                for line in f:
                    try:
                        rec = json.loads(line)
                    except json.JSONDecodeError:   # the cut line itself: ignore it
                        continue
                    if isinstance(rec, dict) and isinstance(rec.get("k"), str) and isinstance(rec.get("v"), str):
                        self.cache[rec["k"]] = rec["v"]
        self.hits = self.misses = 0

    def key(self, messages: list[dict], schema: dict) -> str:
        blob = json.dumps([self.model_id, messages, schema], sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(blob.encode("utf-8")).hexdigest()

    def generate(self, messages: list[list[dict]], schemas: list[dict]) -> list[str]:
        if len(messages) != len(schemas):
            raise ValueError(f"{len(messages)} messages but {len(schemas)} schemas")
        keys = [self.key(m, s) for m, s in zip(messages, schemas)]
        todo = list(dict.fromkeys(k for k in keys if k not in self.cache))
        self.hits += len(keys) - len(todo)
        self.misses += len(todo)
        first = {k: i for i, k in reversed(list(enumerate(keys)))}
        uncached: dict[str, str] = {}
        for start in range(0, len(todo), self.chunk):
            part = todo[start:start + self.chunk]
            texts = self.engine.generate([messages[first[k]] for k in part],
                                         [schemas[first[k]] for k in part])
            if len(texts) != len(part):
                raise RuntimeError(f"{len(texts)} answers for {len(part)} chats")
            skipped = getattr(self.engine, "skipped", set())
            written = 0
            with open(self.path, "a", encoding="utf-8") as f:
                for j, (k, t) in enumerate(zip(part, texts)):
                    if j in skipped:       # did not fit in the context window: not an answer to keep
                        uncached[k] = t
                        continue
                    self.cache[k] = t
                    f.write(json.dumps({"k": k, "v": t}, ensure_ascii=False) + "\n")
                    written += 1
                f.flush()
                os.fsync(f.fileno())
            if self.verbose:
                print(f"  cache: +{written} answers ({len(self.cache)} in {self.path.name})", flush=True)
        return [self.cache[k] if k in self.cache else uncached[k] for k in keys]


def cache_model_id(model: str, vllm_version: str, max_tokens: int = 64, seed: int = 0) -> str:
    """Identity of the answers in the cache. Settings that can change an answer are part
    of it; the defaults are left out, so caches written before they were added stay valid."""
    mid = f"{model}|vllm={vllm_version}"
    if max_tokens != 64:
        mid += f"|max_tokens={max_tokens}"
    if seed != 0:
        mid += f"|seed={seed}"
    return mid


def param_count(model: str) -> int | None:
    """Total parameters of the checkpoint (all tensors, embeddings included)."""
    try:
        from huggingface_hub import get_safetensors_metadata
        return sum(get_safetensors_metadata(model).parameter_count.values())
    except Exception as e:  # noqa: BLE001 - network / missing metadata: report, do not fail
        print("could not read the parameter count:", e)
        return None
