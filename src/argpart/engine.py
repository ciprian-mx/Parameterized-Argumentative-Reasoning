"""vLLM wrapper shared by the evaluation and submission scripts.

`Engine.generate(messages, schemas)` returns one text per chat, decoded greedily under a
JSON schema. Tests substitute any object with the same `generate` method, so the rest
of the system never imports vLLM (the laptop cannot run models).
"""
from __future__ import annotations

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

    def generate(self, messages: list[list[dict]], schemas: list[dict]) -> list[str]:
        if not messages:
            return []
        sps = [_sampling_params(s, self.max_tokens) for s in schemas]
        outs = self.llm.chat(messages, sampling_params=sps, use_tqdm=True,
                             chat_template_kwargs={"enable_thinking": False})
        return [o.outputs[0].text for o in outs]


def param_count(model: str) -> int | None:
    """Total parameters of the checkpoint (all tensors, embeddings included)."""
    try:
        from huggingface_hub import get_safetensors_metadata
        return sum(get_safetensors_metadata(model).parameter_count.values())
    except Exception as e:  # noqa: BLE001 - network / missing metadata: report, do not fail
        print("could not read the parameter count:", e)
        return None
