"""End-to-end tests of the system (llm / parser / rewriter) with scripted engines (no GPU)."""
import json

import pytest

from argpart.system import predict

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
ANSWERS = {"Ana": None, "Bob": "Ana", "Cy": "Bob", "Dan": "Yara"}


def row(lines, rid="t-1", question="can we believe that the milk is warm?"):
    body = HEAD + "\n".join(lines)
    return {"id": rid, "binary_prompt": body + f"\n\nFinal question: {question}",
            "multi_label_prompt": body + "\n\nFinal question: which witnesses can be believed?",
            "binary": "yes", "multi_label": ["Ana", "Cy", "Dan"]}


class Scripted:
    """Answers each testimony from `answers` and query-fallback requests with `fallback_line`."""

    def __init__(self, fallback_line=0, broken=False, answers=None, phrase_map=None):
        self.calls, self.fallback_line, self.broken = 0, fallback_line, broken
        self.answers = dict(ANSWERS if answers is None else answers)
        self.phrase_map = dict(phrase_map or {})
        self.seen: list[list[dict]] = []

    def generate(self, messages, schemas):
        out = []
        for m, sch in zip(messages, schemas):
            self.calls += 1
            self.seen.append(m)
            content = m[-1]["content"]
            if "Testimony: " not in content:      # query fallback
                out.append(json.dumps({"line": self.fallback_line}))
                continue
            if self.broken:
                out.append("not json")
                continue
            speaker = content.split("Testimony: ", 1)[1].split()[1]
            tgt = self.answers.get(speaker)
            props = sch.get("properties", {})
            if "verb" in props:
                phr = self.phrase_map.get(speaker, "lying" if tgt else None)
                out.append(json.dumps({"speaker": speaker, "verb": "says",
                                       "attacks": tgt, "accusation_phrase": phr}))
            else:
                out.append(json.dumps({"speaker": speaker, "attacks": tgt}))
        return out

    def fallback_calls(self):
        return [m for m in self.seen if "Testimony: " not in m[-1]["content"]]


def test_llm_route_on_both_templates_without_witness_field():
    for lines in (TRAIN_LINES, STEGING_LINES):
        (p,) = predict([row(lines)], "llm", Scripted())
        assert p.binary == "yes" and sorted(p.multi_label) == ["Ana", "Cy", "Dan"]
        assert "Yara" not in p.graph["witnesses"] and "target_not_witness" in p.flags


def test_each_distinct_line_is_extracted_once_from_multi_label_only():
    r = row(TRAIN_LINES)
    # Add an extra binary-only distractor line (like Test 3 B3/B5): must NOT inflate LLM calls or witnesses!
    r["binary_prompt"] = HEAD + "\n".join(TRAIN_LINES + ["Witness ExtraB says that Water is wet."]) + \
        "\n\nFinal question: can we believe that the milk is warm?"
    engine = Scripted(answers={**ANSWERS, "ExtraB": None})
    (p,) = predict([r], "llm", engine)
    assert engine.calls == len(TRAIN_LINES)
    assert "ExtraB" not in p.graph["witnesses"]


def test_binary_only_queried_line_still_resolves():
    r = row(TRAIN_LINES)
    r["binary_prompt"] = HEAD + "\n".join(TRAIN_LINES + ["Witness Ana says that the water is cold"]) + \
        "\n\nFinal question: can we believe that the water is cold?"
    engine = Scripted()
    (p,) = predict([r], "llm", engine)
    assert engine.calls == len(TRAIN_LINES) + 1
    assert p.binary == "yes" and p.graph["queried"] == "Ana"


def test_four_field_prompt_styles_and_strict_rule_phrases():
    lines = ["Witness Ana says that the milk is warm",
             "Witness Bob says that Ana is a faker",
             "Witness Cy says that Bob is mendacious"]
    eng = Scripted(answers={"Ana": None, "Bob": "Ana", "Cy": "Bob"},
                   phrase_map={"Bob": "a faker", "Cy": "mendacious"})
    r = row(lines)
    r["binary_prompt"] = r["binary_prompt"].replace("they are lying.", "they are a faker.")
    r["multi_label_prompt"] = r["multi_label_prompt"].replace("they are lying.", "they are a faker.")

    # Default semantic reading counts mendacious as an attack (Bob OUT, Ana IN)
    (p_sem,) = predict([r], "llm", eng, prompt_style="few_shot_rules")
    assert p_sem.binary == "yes" and p_sem.graph["strict_binary"] == "no"
    # Strict flag filters out Cy->Bob (Bob IN, Ana OUT)
    (p_str,) = predict([r], "llm", eng, prompt_style="few_shot_rules", strict_rule_phrases=True)
    assert p_str.binary == "no" and sorted(p_str.multi_label) == ["Bob", "Cy"]


def test_query_fallback_when_question_is_paraphrased():
    r = row(TRAIN_LINES, question="is it believable that the milk was warm?")
    (p,) = predict([r], "llm", Scripted(fallback_line=0))
    assert "query_uncertain" in p.flags and p.binary == "yes"


def test_query_fallback_maps_the_candidate_back_to_its_line():
    lines = [TRAIN_LINES[1], TRAIN_LINES[2], TRAIN_LINES[0], TRAIN_LINES[3]]
    r = row(lines, question="is it believable that the milk was warm?")
    eng = Scripted(fallback_line=0)
    (p,) = predict([r], "llm", eng)
    assert "query_uncertain" in p.flags and p.binary == "yes" and p.graph["queried"] == "Ana"
    assert len(eng.fallback_calls()) == 1


def test_broken_model_output_never_crashes():
    (p,) = predict([row(TRAIN_LINES)], "llm", Scripted(broken=True))
    assert p.binary == "no" and "invalid_json" in p.flags and "query_not_found" in p.flags


class Misspelling(Scripted):
    def generate(self, messages, schemas):
        return [t.replace('"Bob"', '"Bobb"') for t in super().generate(messages, schemas)]


def test_misspelled_names_are_aligned_to_the_testimony():
    (p,) = predict([row(TRAIN_LINES)], "llm", Misspelling())
    assert sorted(p.multi_label) == ["Ana", "Cy", "Dan"] and "name_aligned" in p.flags
    (q,) = predict([row(TRAIN_LINES)], "llm", Misspelling(), align=False)
    assert "Bob" not in q.graph["witnesses"] and "speaker_not_in_line" in q.flags
    assert ["Bob", "Ana"] in p.graph["attacks"] and ["Bob", "Ana"] not in q.graph["attacks"]


def test_a_malformed_puzzle_does_not_stop_the_set():
    bad = {"id": "bad", "binary_prompt": None, "multi_label_prompt": None}
    preds = predict([row(TRAIN_LINES, "ok"), bad], "llm", Scripted())
    assert preds[0].binary == "yes"
    assert preds[1].id == "bad" and "crash_fallback" in preds[1].flags and preds[1].binary == "no"


def test_query_fallback_on_a_huge_puzzle_shows_only_candidates():
    from argpart.query import MAX_FALLBACK_CHARS
    lines = TRAIN_LINES + [f"Witness Extra{i} says that the box {i} is open" for i in range(600)]
    eng = Scripted(fallback_line=0, answers={**ANSWERS, **{f"Extra{i}": None for i in range(600)}})
    r = row(lines, question="is it believable that the milk was warm?")
    (p,) = predict([r], "llm", eng)
    assert "query_uncertain" in p.flags and p.binary == "yes"
    fb_text = eng.fallback_calls()[-1][-1]["content"]
    assert len(fb_text) <= MAX_FALLBACK_CHARS + 300
    assert fb_text.count("\n") < len(lines)


class Exploding(Scripted):
    def generate(self, messages, schemas):
        if any("Boom" in m[-1]["content"] for m in messages):
            raise ValueError("prompt too long")
        return super().generate(messages, schemas)


def test_a_failing_generation_only_costs_its_own_puzzle():
    bad = row(TRAIN_LINES[:3] + ["Witness Boom says that the dog barked"], "boom")
    preds = predict([row(TRAIN_LINES, "ok1"), bad, row(STEGING_LINES, "ok2")], "llm", Exploding())
    assert [p.route for p in preds] == ["llm", "parser", "llm"]
    assert preds[0].binary == "yes" and preds[2].binary == "yes"
    assert "generate_error" in preds[1].flags and "crash_fallback" in preds[1].flags


def test_no_question_means_no_fallback_call():
    r = row(TRAIN_LINES)
    r["binary_prompt"] = r["binary_prompt"].rsplit("\n\nFinal question", 1)[0]
    eng = Scripted()
    (p,) = predict([r], "llm", eng)
    assert eng.fallback_calls() == [] and "no_question" in p.flags and p.binary == "no"


def test_a_self_attacking_witness_is_not_believed():
    lines = TRAIN_LINES + ["Witness Sam says that Sam is lying"]
    (p,) = predict([row(lines)], "llm", Scripted(answers={**ANSWERS, "Sam": "Sam"}))
    assert "Sam" in p.graph["witnesses"] and "Sam" not in p.multi_label and "self_attack" in p.flags


class Short(Scripted):
    def generate(self, messages, schemas):
        return super().generate(messages, schemas)[:-1]


def test_short_answer_list_triggers_fallback():
    (q,) = predict([row(TRAIN_LINES)], "llm", Short())
    assert "generate_error" in q.flags and q.route == "parser"


def test_missing_id_and_duplicate_ids_and_empty_multi_rule():
    (p_bad,) = predict([{"binary_prompt": None, "multi_label_prompt": None}], "llm", Scripted())
    assert "crash_fallback" in p_bad.flags and p_bad.route == "none"
    r1 = row(TRAIN_LINES, rid="dup-id")
    r2 = row(["Witness Ana says that the milk is warm", "Witness Bob says that Ana is lying"], rid="dup-id")
    p1, p2 = predict([r1, r2], "parser")
    assert p1.binary == "yes" and p2.binary == "no"
    r3 = row(TRAIN_LINES, rid="r3")
    r3["multi_label_prompt"] = ""
    eng = Scripted()
    (p3,) = predict([r3], "llm", eng)
    assert p3.binary == "no" and p3.route == "llm"
