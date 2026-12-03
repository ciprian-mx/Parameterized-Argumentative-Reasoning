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


def _sampling_params(schema: dict, max_tokens: int):
    from vllm import SamplingParams
    try:  # newer vLLM
        from vllm.sampling_params import StructuredOutputsParams
        return SamplingParams(temperature=0.0, max_tokens=max_tokens,
                              structured_outputs=StructuredOutputsParams(json=schema))
    except ImportError:  # older vLLM
        from vllm.sampling_params import GuidedDecodingParams
        return SamplingParams(temperature=0.0, max_tokens=max_tokens,
                              guided_decoding=GuidedDecodingParams(json=schema))


class VLLMEngine:
    """Greedy, schema-constrained chat generation; thinking disabled (Qwen3/3.5)."""

    def __init__(self, model: str, max_model_len: int = 4096, max_tokens: int = 64, seed: int = 0,
                 max_num_seqs: int = 128, gpu_memory_utilization: float = 0.85):
        """`max_num_seqs`: concurrent sequences. Hybrid models (Qwen3.5: Gated DeltaNet)
        need one state-cache block per sequence; vLLM's default (256) can exceed what
        fits next to the weights on a 24 GB L4, and the engine then refuses to start."""
        from vllm import LLM
        base = dict(model=model, dtype="auto", max_model_len=max_model_len,
                    gpu_memory_utilization=gpu_memory_utilization, max_num_seqs=max_num_seqs,
                    enable_prefix_caching=True, seed=seed)
        self.load_args = None
        # Multimodal checkpoints (Qwen3.5): skip the vision encoder when this vLLM allows it.
        for extra in (dict(language_model_only=True),
                      dict(limit_mm_per_prompt={"image": 0, "video": 0}), {}):
            try:
                self.llm = LLM(**base, **extra)
                self.load_args = extra
                break
            except (TypeError, ValueError) as e:
                print(f"LLM({extra}) failed: {e}")
        if self.load_args is None:
            raise RuntimeError(f"could not load {model}")
        self.model = model
        self.max_tokens = max_tokens
        import vllm
        self.vllm_version = vllm.__version__

    def generate(self, messages: list[list[dict]], schemas: list[dict]) -> list[str]:
        if not messages:
            return []
        sps = [_sampling_params(s, self.max_tokens) for s in schemas]
        outs = self.llm.chat(messages, sampling_params=sps, use_tqdm=True,
                             chat_template_kwargs={"enable_thinking": False})
        return [o.outputs[0].text for o in outs]


class CachedEngine:
    """Disk cache in front of any engine: an interrupted run resumes where it stopped.

    Every answer is appended to a JSONL file (key = hash of model id + chat + schema)
    as soon as its chunk is generated; a later call only sends the missing chats to
    the wrapped engine. On Colab, put the file on Google Drive, which survives a
    disconnect (the local disk does not).
    """

    def __init__(self, engine, path: str | Path, model_id: str, chunk: int = 2000):
        self.engine, self.path, self.model_id, self.chunk = engine, Path(path), model_id, chunk
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.cache: dict[str, str] = {}
        if self.path.exists():
            with open(self.path, encoding="utf-8") as f:
                for line in f:
                    try:
                        rec = json.loads(line)
                    except json.JSONDecodeError:   # a line cut by a crash: ignore it
                        continue
                    self.cache[rec["k"]] = rec["v"]
        self.hits = self.misses = 0

    def key(self, messages: list[dict], schema: dict) -> str:
        blob = json.dumps([self.model_id, messages, schema], sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(blob.encode("utf-8")).hexdigest()

    def generate(self, messages: list[list[dict]], schemas: list[dict]) -> list[str]:
        keys = [self.key(m, s) for m, s in zip(messages, schemas)]
        todo = list(dict.fromkeys(k for k in keys if k not in self.cache))
        self.hits += len(keys) - len(todo)
        self.misses += len(todo)
        first = {k: i for i, k in reversed(list(enumerate(keys)))}
        for start in range(0, len(todo), self.chunk):
            part = todo[start:start + self.chunk]
            texts = self.engine.generate([messages[first[k]] for k in part],
                                         [schemas[first[k]] for k in part])
            with open(self.path, "a", encoding="utf-8") as f:
                for k, t in zip(part, texts):
                    self.cache[k] = t
                    f.write(json.dumps({"k": k, "v": t}, ensure_ascii=False) + "\n")
                f.flush()
                os.fsync(f.fileno())
        return [self.cache[k] for k in keys]


def param_count(model: str) -> int | None:
    """Total parameters of the checkpoint (all tensors, embeddings included)."""
    try:
        from huggingface_hub import get_safetensors_metadata
        return sum(get_safetensors_metadata(model).parameter_count.values())
    except Exception as e:  # noqa: BLE001 - network / missing metadata: report, do not fail
        print("could not read the parameter count:", e)
        return None
