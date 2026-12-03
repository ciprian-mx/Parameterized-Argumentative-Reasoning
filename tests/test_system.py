"""End-to-end tests of the system with scripted engines (no GPU)."""
import json

from argpart.system import combine_hybrid, predict

HEAD = ("The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless there is believable testimony that they are lying. Now consider the\n"
        "following facts:\n\n")
TRAIN_LINES = ["Witness Ana says that the milk is warm",
               "Witness Bob says that Ana is lying",
               "Witness Cy says that Bob is lying",
               "Witness Dan says that Yara is lying"]      # Yara is not a witness: a distractor
STEGING_LINES = ["Witness Ana says that the milk is warm.",
                 "Witness Bob says that witness Ana is lying.",
                 "Witness Cy says that witness Bob is lying.",
                 "Witness Dan says that witness Yara is lying."]
# Per-line answers of a perfect extractor (it copies the accused name, even Yara).
ANSWERS = {"Ana": None, "Bob": "Ana", "Cy": "Bob", "Dan": "Yara"}


def row(lines, rid="t-1", question="can we believe that the milk is warm?"):
    body = HEAD + "\n".join(lines)
    return {"id": rid, "binary_prompt": body + f"\n\nFinal question: {question}",
            "multi_label_prompt": body + "\n\nFinal question: which witnesses can be believed?",
            "binary": "yes", "multi_label": ["Ana", "Cy", "Dan"]}


class Scripted:
    """Answers each testimony from ANSWERS; answers query-fallback requests with `line`."""

    def __init__(self, fallback_line=0, broken=False):
        self.calls, self.fallback_line, self.broken = 0, fallback_line, broken

    def generate(self, messages, schemas):
        out = []
        for m in messages:
            self.calls += 1
            content = m[-1]["content"]
            if "Testimony: " not in content:      # query fallback
                out.append(json.dumps({"line": self.fallback_line}))
                continue
            if self.broken:
                out.append("not json")
                continue
            speaker = content.split("Testimony: ", 1)[1].split()[1]
            out.append(json.dumps({"speaker": speaker, "attacks": ANSWERS[speaker]}))
        return out


def test_llm_route_on_both_templates_without_witness_field():
    for lines in (TRAIN_LINES, STEGING_LINES):
        (p,) = predict([row(lines)], "llm", Scripted())
        assert p.binary == "yes" and sorted(p.multi_label) == ["Ana", "Cy", "Dan"]
        assert "Yara" not in p.graph["witnesses"] and "target_not_witness" in p.flags


def test_witness_field_is_used_when_present():
    r = dict(row(TRAIN_LINES), witnesses=["Ana", "Bob", "Cy", "Dan"])
    (p,) = predict([r], "llm", Scripted())
    assert p.graph["witnesses"] == ["Ana", "Bob", "Cy", "Dan"] and p.binary == "yes"


def test_each_distinct_line_is_extracted_once():
    engine = Scripted()
    predict([row(TRAIN_LINES)], "llm", engine)
    assert engine.calls == len(TRAIN_LINES)


def test_hybrid_routes_by_parser_flags():
    engine = Scripted()
    preds = predict([row(TRAIN_LINES, "a"), row(STEGING_LINES, "b")], "hybrid", engine)
    assert [p.route for p in preds] == ["parser", "llm"]
    assert all(p.binary == "yes" for p in preds)
    assert any(f.startswith("parser:") for f in preds[1].flags)


def test_combine_hybrid_matches_predict_hybrid():
    rows = [row(TRAIN_LINES, "a"), row(STEGING_LINES, "b")]
    offline = combine_hybrid(predict(rows, "parser"), predict(rows, "llm", Scripted()))
    online = predict(rows, "hybrid", Scripted())
    assert [p.to_submission() for p in offline] == [p.to_submission() for p in online]


def test_query_fallback_when_question_is_paraphrased():
    r = row(TRAIN_LINES, question="is it believable that the milk was warm?")
    (p,) = predict([r], "llm", Scripted(fallback_line=0))
    assert "query_uncertain" in p.flags and p.binary == "yes"


def test_broken_model_output_never_crashes():
    (p,) = predict([row(TRAIN_LINES)], "llm", Scripted(broken=True))
    assert p.binary == "no" and "invalid_json" in p.flags and "query_not_found" in p.flags


class Misspelling(Scripted):
    """Like Scripted, but writes 'Bobb' for Bob, as the model does with rare names."""

    def generate(self, messages, schemas):
        return [t.replace('"Bob"', '"Bobb"') for t in super().generate(messages, schemas)]


def test_misspelled_names_are_aligned_to_the_testimony():
    (p,) = predict([row(TRAIN_LINES)], "llm", Misspelling())
    assert sorted(p.multi_label) == ["Ana", "Cy", "Dan"] and "name_aligned" in p.flags
    (q,) = predict([row(TRAIN_LINES)], "llm", Misspelling(), align=False)
    # Without alignment Bob is lost as a witness (his name was miscopied), and so is his attack.
    assert "Bob" not in q.graph["witnesses"] and "speaker_not_in_line" in q.flags
    assert ["Bob", "Ana"] in p.graph["attacks"] and ["Bob", "Ana"] not in q.graph["attacks"]


def test_a_malformed_puzzle_does_not_stop_the_set():
    bad = {"id": "bad", "binary_prompt": None, "multi_label_prompt": None}
    preds = predict([row(TRAIN_LINES, "ok"), bad], "llm", Scripted())
    assert preds[0].binary == "yes"
    assert preds[1].id == "bad" and "crash_fallback" in preds[1].flags and preds[1].binary == "no"


def test_query_fallback_on_a_huge_puzzle_shows_only_candidates():
    lines = TRAIN_LINES + [f"Witness Extra{i} says that the box {i} is open" for i in range(600)]

    class Recording(Scripted):
        def generate(self, messages, schemas):
            self.last = messages
            return super().generate(messages, schemas)

    eng = Recording(fallback_line=0)
    r = row(lines, question="is it believable that the milk was warm?")
    r["binary_prompt"] = r["binary_prompt"]
    ANSWERS.update({f"Extra{i}": None for i in range(600)})
    (p,) = predict([r], "llm", eng)
    assert "query_uncertain" in p.flags and p.binary == "yes"
    assert eng.last[0][-1]["content"].count("\n") < 60            # 40 candidates, not 604 lines
