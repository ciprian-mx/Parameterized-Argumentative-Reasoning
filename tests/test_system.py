"""End-to-end tests of the system with scripted engines (no GPU)."""
import json

import pytest

from argpart.system import MAX_LISTED_WITNESSES, combine_hybrid, predict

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
    """Answers each testimony from `answers` (speaker = 2nd word of the line) and every
    query-fallback request with `fallback_line`. Records the chats it receives."""

    def __init__(self, fallback_line=0, broken=False, answers=None):
        self.calls, self.fallback_line, self.broken = 0, fallback_line, broken
        self.answers = dict(ANSWERS if answers is None else answers)
        self.seen: list[list[dict]] = []

    def generate(self, messages, schemas):
        out = []
        for m in messages:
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
            out.append(json.dumps({"speaker": speaker, "attacks": self.answers.get(speaker)}))
        return out

    def fallback_calls(self):
        return [m for m in self.seen if "Testimony: " not in m[-1]["content"]]


def test_llm_route_on_both_templates_without_witness_field():
    for lines in (TRAIN_LINES, STEGING_LINES):
        (p,) = predict([row(lines)], "llm", Scripted())
        assert p.binary == "yes" and sorted(p.multi_label) == ["Ana", "Cy", "Dan"]
        assert "Yara" not in p.graph["witnesses"] and "target_not_witness" in p.flags


def test_witness_field_is_used_when_present():
    # Eve never speaks: only the witness field says she is a witness (unattacked -> believed)
    r = dict(row(TRAIN_LINES), witnesses=["Ana", "Bob", "Cy", "Dan", "Eve"])
    eng = Scripted()
    (p,) = predict([r], "llm", eng)
    assert p.graph["witnesses"] == ["Ana", "Bob", "Cy", "Dan", "Eve"] and p.binary == "yes"
    assert "Eve" in p.multi_label
    assert all("Witnesses: Ana, Bob, Cy, Dan, Eve" in m[-1]["content"] for m in eng.seen)


def test_a_long_witness_field_snaps_names_but_stays_out_of_the_prompt():
    many = ["Ana", "Bob", "Cy", "Dan"] + [f"Silent{i}" for i in range(MAX_LISTED_WITNESSES)]
    eng = Scripted()
    (p,) = predict([dict(row(TRAIN_LINES), witnesses=many)], "llm", eng)
    assert all("Witnesses:" not in m[-1]["content"] for m in eng.seen)      # keeps the prompt short
    assert "Silent0" in p.multi_label and p.binary == "yes"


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
    bad = {"id": "bad", "binary_prompt": None, "multi_label_prompt": None}
    rows = [row(TRAIN_LINES, "a"), row(STEGING_LINES, "b"), bad]
    offline = combine_hybrid(predict(rows, "parser"), predict(rows, "llm", Scripted()))
    online = predict(rows, "hybrid", Scripted())

    def full(p):
        return (p.id, p.binary, p.multi_label, p.route, p.flags, p.graph)
    assert [full(p) for p in offline] == [full(p) for p in online]


def test_combine_hybrid_rejects_mismatched_runs():
    a, b = predict([row(TRAIN_LINES, "a")], "parser"), predict([row(TRAIN_LINES, "b")], "parser")
    with pytest.raises(ValueError):
        combine_hybrid(a, a + b)
    with pytest.raises(ValueError):
        combine_hybrid(a, b)


def test_query_fallback_when_question_is_paraphrased():
    r = row(TRAIN_LINES, question="is it believable that the milk was warm?")
    (p,) = predict([r], "llm", Scripted(fallback_line=0))
    assert "query_uncertain" in p.flags and p.binary == "yes"


def test_query_fallback_maps_the_candidate_back_to_its_line():
    # the queried line is the 3rd testimony; the model answers candidate 0 (the most similar
    # line), which must be mapped back to testimony 2, not read as testimony 0 (Bob, OUT)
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
    from argpart.query import MAX_FALLBACK_CHARS
    lines = TRAIN_LINES + [f"Witness Extra{i} says that the box {i} is open" for i in range(600)]
    eng = Scripted(fallback_line=0, answers={**ANSWERS, **{f"Extra{i}": None for i in range(600)}})
    r = row(lines, question="is it believable that the milk was warm?")
    (p,) = predict([r], "llm", eng)
    assert "query_uncertain" in p.flags and p.binary == "yes"
    fb_text = eng.fallback_calls()[-1][-1]["content"]
    assert len(fb_text) <= MAX_FALLBACK_CHARS + 300          # budgeted by size (~10,000 chars)
    assert fb_text.count("\n") < len(lines)                  # far fewer than all 604 lines


def test_query_fallback_truncates_single_oversized_candidate():
    from argpart.query import MAX_FALLBACK_CHARS
    big_fact = "Witness Ana says that the milk is warm " + ("details " * 2000)
    lines = [big_fact, "Witness Bob says that Ana is lying"]
    eng = Scripted(fallback_line=0, answers={"Ana": None, "Bob": "Ana"})
    r = row(lines, question="is it believable that the milk was warm?")
    (p,) = predict([r], "llm", eng)
    fb_text = eng.fallback_calls()[-1][-1]["content"]
    assert len(fb_text) <= MAX_FALLBACK_CHARS + 300
    assert p.binary == "no" and p.graph["queried"] == "Ana"


# --------------------------------------------------------------------------- robustness (audit, Dec 4)

class Exploding(Scripted):
    """Raises for any batch that contains a chat about 'Boom', like vLLM rejecting a
    prompt longer than the context window."""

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


def test_question_before_the_facts_is_found():
    r = row(TRAIN_LINES)
    r["binary_prompt"] = ("The following is a reasoning puzzle. Witnesses should always be believed unless "
                          "there is believable testimony that they are lying.\n\n"
                          "Final question: can we believe that the milk is warm?\n\n"
                          "The facts are:\n" + "\n".join(TRAIN_LINES))
    eng = Scripted()
    (p,) = predict([r], "llm", eng)
    assert p.binary == "yes" and eng.fallback_calls() == [] and "query_not_found" not in p.flags


def test_a_question_about_a_witness_asks_whether_that_witness_is_believed():
    # as a statement, "witness Bob" ties between Bob's and Cy's lines; asked about the
    # witness, the answer is whether Bob (attacked by Cy, who is believed) is believed
    (p,) = predict([row(TRAIN_LINES, question="can we believe witness Bob?")], "llm", Scripted())
    assert p.binary == "no" and "witness_question" in p.flags and p.graph["queried"] == "Bob"
    (q,) = predict([row(TRAIN_LINES, question="is witness Cy to be believed?")], "llm", Scripted())
    assert q.binary == "yes" and q.graph["queried"] == "Cy"


DUP = {"Bob": None, "Cy": "Bob", "Dan": None, "Eve": None}


def test_a_statement_made_by_several_witnesses_is_believable_if_any_is_believed():
    lines = ["Witness Bob says that the milk is warm",     # Bob: OUT
             "Witness Cy says that Bob is lying",
             "Witness Dan says that the milk is warm"]     # Dan: IN -> "yes" (D15)
    (p,) = predict([row(lines)], "llm", Scripted(answers=DUP))
    assert p.binary == "yes" and "several_speakers" in p.flags


def test_a_denial_of_the_statement_does_not_count_as_making_it():
    # Eve's line is the closest match to the question, but she denies the statement:
    # the question asks about Bob's statement (Bob is OUT -> "no")
    lines = ["Witness Bob firmly says that the milk is warm",
             "Witness Cy says that Bob is lying",
             "Witness Eve denies that the milk is warm"]
    (p,) = predict([row(lines)], "llm", Scripted(answers=DUP))
    assert p.binary == "no" and p.graph["queried"] == "Bob"


def test_a_self_attacking_witness_is_not_believed():
    lines = TRAIN_LINES + ["Witness Sam says that Sam is lying"]
    (p,) = predict([row(lines)], "llm", Scripted(answers={**ANSWERS, "Sam": "Sam"}))
    assert "Sam" in p.graph["witnesses"] and "Sam" not in p.multi_label and "self_attack" in p.flags


def test_hybrid_keeps_the_parser_when_the_only_flag_is_informational():
    # Ann testifies twice: the parser reads both lines (exact), so the hybrid keeps its answer
    lines = ["Witness Ann says that Bo is lying", "Witness Bo says that the milk is warm",
             "Witness Ann says that Cy is lying", "Witness Cy says that the sky is blue"]
    body = HEAD + "\n".join(lines) + "\n\nFinal question: "
    r = {"id": "dup", "binary_prompt": body + "can we believe that the milk is warm?",
         "multi_label_prompt": body + "which witnesses can be believed?"}
    (p,) = predict([r], "parser")
    assert p.flags == ["duplicate_speaker"] and p.binary == "no" and p.multi_label == ["Ann"]
    eng = Scripted()
    (h,) = predict([r], "hybrid", eng)
    assert h.route == "parser" and eng.calls == 0 and h.multi_label == ["Ann"]
    (c,) = combine_hybrid([p], predict([r], "llm", Scripted(answers={"Ann": "Bo", "Bo": None, "Cy": None})))
    assert c.route == "parser"


class FallbackFails(Scripted):
    """Extraction works; every query-fallback request raises."""

    def generate(self, messages, schemas):
        if any("Testimony: " not in m[-1]["content"] for m in messages):
            raise RuntimeError("server error")
        return super().generate(messages, schemas)


class Short(Scripted):
    """Returns one answer too few: must not silently drop a testimony."""

    def generate(self, messages, schemas):
        return super().generate(messages, schemas)[:-1]


def test_a_failed_fallback_or_a_short_answer_list_is_flagged_not_hidden():
    r = row(TRAIN_LINES, question="is it believable that the milk was warm?")
    (p,) = predict([r], "llm", FallbackFails())
    assert {"query_uncertain", "generate_error", "query_not_found"} <= set(p.flags) and p.binary == "no"
    assert sorted(p.multi_label) == ["Ana", "Cy", "Dan"]          # Task 2 is unaffected
    (q,) = predict([row(TRAIN_LINES)], "llm", Short())
    assert "generate_error" in q.flags and q.route == "parser"     # the parser answers instead


def test_known_witnesses_still_drops_hallucinated_speaker_not_in_line():
    class Hallucinate(Scripted):
        def generate(self, messages, schemas):
            out = super().generate(messages, schemas)
            # On Bob's line ("Witness Bob says that Ana is lying"), hallucinate speaker "Cy"
            return [t.replace('"speaker": "Bob"', '"speaker": "Cy"') for t in out]

    r = dict(row(TRAIN_LINES), witnesses=["Ana", "Bob", "Cy", "Dan"])
    (p,) = predict([r], "llm", Hallucinate())
    assert "speaker_not_in_line" in p.flags
    assert ["Cy", "Ana"] not in p.graph["attacks"]


def test_missing_id_and_duplicate_ids_and_empty_multi_rule():
    # Missing "id" never crashes predict()
    (p_bad,) = predict([{"binary_prompt": None, "multi_label_prompt": None}], "llm", Scripted())
    assert "crash_fallback" in p_bad.flags and p_bad.route == "none"
    # Duplicate IDs do not overwrite each other
    r1 = row(TRAIN_LINES, rid="dup-id")
    r2 = row(["Witness Ana says that the milk is warm", "Witness Bob says that Ana is lying"], rid="dup-id")
    p1, p2 = predict([r1, r2], "parser")
    assert p1.binary == "yes" and p2.binary == "no"
    # Empty seg_m.rule falls back to seg_b.rule
    r3 = row(TRAIN_LINES, rid="r3")
    r3["multi_label_prompt"] = ""
    eng = Scripted()
    (p3,) = predict([r3], "llm", eng)
    assert any("believable testimony" in m[-1]["content"] for m in eng.seen) and p3.binary == "yes"
