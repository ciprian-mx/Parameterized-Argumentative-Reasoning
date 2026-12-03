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
