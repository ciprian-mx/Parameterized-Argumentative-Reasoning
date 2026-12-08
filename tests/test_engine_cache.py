import json

from argpart.engine import CachedEngine


class Counting:
    def __init__(self):
        self.seen = []

    def generate(self, messages, schemas):
        self.seen.extend(m[-1]["content"] for m in messages)
        return [json.dumps({"echo": m[-1]["content"]}) for m in messages]


def chats(*texts):
    return [[{"role": "user", "content": t}] for t in texts]


def test_cache_resumes_and_deduplicates(tmp_path):
    path = tmp_path / "cache.jsonl"
    inner = Counting()
    eng = CachedEngine(inner, path, "m", chunk=2)
    out1 = eng.generate(chats("a", "b", "a", "c"), [{}] * 4)
    assert inner.seen == ["a", "b", "c"]                       # "a" asked once
    assert json.loads(out1[2])["echo"] == "a"
    inner2 = Counting()                                         # a new process: same file
    eng2 = CachedEngine(inner2, path, "m")
    out2 = eng2.generate(chats("c", "d", "a"), [{}] * 3)
    assert inner2.seen == ["d"] and eng2.hits == 2
    assert [json.loads(t)["echo"] for t in out2] == ["c", "d", "a"]


def test_cut_line_is_ignored_and_model_id_is_part_of_the_key(tmp_path):
    path = tmp_path / "cache.jsonl"
    CachedEngine(Counting(), path, "m").generate(chats("a"), [{}])
    with open(path, "a", encoding="utf-8") as f:
        f.write('{"k": "broken')                                # crash in the middle of a write
    inner = Counting()
    CachedEngine(inner, path, "other-model").generate(chats("a"), [{}])
    assert inner.seen == ["a"]                                  # different model: no reuse


def test_a_cut_line_does_not_swallow_the_next_answer(tmp_path):
    path = tmp_path / "cache.jsonl"
    CachedEngine(Counting(), path, "m").generate(chats("a"), [{}])
    with open(path, "a", encoding="utf-8") as f:
        f.write('{"k": "broken')                                # crash in the middle of a write
    CachedEngine(Counting(), path, "m").generate(chats("b"), [{}])
    with open(path, "a", encoding="utf-8") as f:
        f.write('[1, 2]\n{"k": 1, "v": "x"}\n{"k": "z", "v": null}\n')   # not records: ignored
    inner = Counting()
    eng = CachedEngine(inner, path, "m")
    eng.generate(chats("a", "b"), [{}, {}])
    assert inner.seen == [] and eng.hits == 2                  # "b" was written on a line of its own


def test_cache_model_id_keeps_old_keys_valid():
    from argpart.engine import cache_model_id
    assert cache_model_id("Qwen/Qwen3.5-4B", "0.34.0") == "Qwen/Qwen3.5-4B|vllm=0.34.0"
    assert cache_model_id("m", "1", max_tokens=128, seed=3) == "m|vllm=1|max_tokens=128|seed=3"


def test_logprobs_are_captured_when_requested(monkeypatch):
    import argpart.engine as E
    monkeypatch.setattr(E, "_sampling_params", lambda schema, max_tokens, logprobs=None: logprobs)

    class Tok:
        def apply_chat_template(self, m, **kw):
            return list(range(len(m[-1]["content"])))

    class Out:
        def __init__(self, text, lp):
            tids = [10, 11]
            lp_seq = [{10: type("LP", (), {"logprob": lp})()}, {11: type("LP", (), {"logprob": lp})()}]
            self.outputs = [type("O", (), {"text": text, "token_ids": tids, "logprobs": lp_seq})()]

    class FakeLLM:
        def get_tokenizer(self):
            return Tok()

        def chat(self, msgs, sampling_params, use_tqdm, chat_template_kwargs):
            return [Out("ok", -0.25) for _ in msgs]

    eng = object.__new__(E.VLLMEngine)
    eng.llm, eng.max_model_len, eng.max_tokens, eng.logprobs = FakeLLM(), 100, 10, 5
    out = eng.generate(chats("short", "x" * 95), [{}, {}])
    assert out == ["ok", ""]
    assert eng.last_logprobs == [-0.25, None]


def test_a_chat_too_long_for_the_context_gets_an_empty_answer(monkeypatch):
    import argpart.engine as E
    monkeypatch.setattr(E, "_sampling_params", lambda schema, max_tokens, logprobs=None: None)   # no vLLM here

    class Tok:
        def apply_chat_template(self, m, **kw):
            return list(range(len(m[-1]["content"])))           # one token per character

    class Out:
        def __init__(self, text):
            self.outputs = [type("O", (), {"text": text})()]

    class FakeLLM:
        def __init__(self):
            self.batches = []

        def get_tokenizer(self):
            return Tok()

        def chat(self, msgs, sampling_params, use_tqdm, chat_template_kwargs):
            self.batches.append([m[-1]["content"] for m in msgs])
            if any(len(m[-1]["content"]) > 90 for m in msgs):
                raise ValueError("prompt longer than max_model_len")   # vLLM fails the whole batch
            return [Out("ok:" + m[-1]["content"]) for m in msgs]

    eng = object.__new__(E.VLLMEngine)                         # skip __init__ (it loads a model)
    eng.llm, eng.max_model_len, eng.max_tokens = FakeLLM(), 100, 10
    out = eng.generate(chats("short", "x" * 95, "also short"), [{}] * 3)
    assert out == ["ok:short", "", "ok:also short"]
    assert eng.llm.batches == [["short", "also short"]]


def test_an_answer_skipped_for_length_is_not_cached(tmp_path):
    class SkipsLong(Counting):
        def generate(self, messages, schemas):
            out = super().generate(messages, schemas)
            self.skipped = {i for i, m in enumerate(messages) if len(m[0]["content"]) > 5}
            return ["" if i in self.skipped else t for i, t in enumerate(out)]

    inner = SkipsLong()
    eng = CachedEngine(inner, tmp_path / "c.jsonl", "m")
    expected = [json.dumps({"echo": "a"}), ""]
    assert eng.generate(chats("a", "toolong"), [{}, {}]) == expected
    assert eng.generate(chats("a", "toolong"), [{}, {}]) == expected
    assert inner.seen == ["a", "toolong", "toolong"]          # asked again, never read from the cache


def test_too_long_handles_batch_encoding_and_missing_enable_thinking():
    import argpart.engine as E

    class BatchEncodingLike(dict):
        pass

    class TokBatch:
        def apply_chat_template(self, m, **kw):
            n = len(m[-1]["content"])
            return BatchEncodingLike(input_ids=list(range(n)), attention_mask=[1] * n)

    class TokNoThinking:
        def apply_chat_template(self, m, tokenize=True, add_generation_prompt=True):
            return list(range(len(m[-1]["content"])))

    class TokBroken:
        def apply_chat_template(self, m, **kw):
            raise RuntimeError("broken tokenizer")

    for tok in (TokBatch(), TokNoThinking(), TokBroken()):
        eng = object.__new__(E.VLLMEngine)
        eng.llm = type("L", (), {"get_tokenizer": lambda self: tok})()
        eng.max_model_len, eng.max_tokens = 4096, 64
        # 15000 chars -> 15000 tokens (or 5000 under //3 fallback), always > 4000
        assert eng._too_long(chats("short", "x" * 15000)) == [False, True], type(tok).__name__


def test_cached_engine_rejects_mismatched_schema_count(tmp_path):
    import pytest
    eng = CachedEngine(Counting(), tmp_path / "c.jsonl", "m")
    with pytest.raises(ValueError):
        eng.generate(chats("a", "b"), [{}])
