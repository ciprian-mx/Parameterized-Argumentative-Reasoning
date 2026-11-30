import json

from argpart.llm_extract import (
    FEW_SHOT,
    LineResult,
    assemble,
    build_messages,
    gold_lines,
    json_schema,
    parse_output,
    segment,
)

TRAIN_LIKE = """The following is a reasoning puzzle. Witnesses should always be believed
unless there is believable testimony that they are a spy. Now consider the
following facts:

Witness Sophia says that Grayson is a spy
Witness Grayson says that the account was hacked
Witness Aria says that Sophia is a spy

Final question: which witnesses can be believed?"""

STEGING = """The following is a reasoning puzzle. Witnesses should be believed unless there is testimony that they are lying. Now consider the following facts:
Witness Andrew says that the rain is heavy.
Witness Mila says that witness Andrew is lying.
Question: should it be believed that the rain is heavy?
End your answer with: "Answer: yes or no\""""

W = ["Sophia", "Grayson", "Aria"]


def test_segment_train_template():
    s = segment(TRAIN_LIKE)
    assert s.rule.endswith("following facts:")
    assert s.testimonies == ["Witness Sophia says that Grayson is a spy",
                             "Witness Grayson says that the account was hacked",
                             "Witness Aria says that Sophia is a spy"]
    assert s.question.startswith("Final question")


def test_segment_steging_template():
    s = segment(STEGING)
    assert len(s.testimonies) == 2
    assert s.question.startswith("Question: should it be believed")


def test_messages_and_schema():
    msgs = build_messages("Rule", W, "Witness Aria says that Sophia is a spy")
    assert msgs[0]["role"] == "system" and len(msgs) == 2 + 2 * len(FEW_SHOT)
    assert msgs[-1]["content"].endswith("Testimony: Witness Aria says that Sophia is a spy")
    assert len(build_messages("Rule", W, "x", few_shot=False)) == 2
    sch = json_schema(W)
    assert sch["properties"]["speaker"] == {"type": "string"}
    assert {"type": "null"} in sch["properties"]["attacks"]["anyOf"]


def test_parse_output():
    assert parse_output('{"speaker": "Aria", "attacks": "Sophia"}', W) == LineResult("Aria", "Sophia", [])
    assert parse_output('<think></think>\n{"speaker": "aria", "attacks": null}', W) == LineResult("Aria", None, [])
    assert parse_output("no json here", W).flags == ["invalid_json"]
    r = parse_output('{"speaker": "Bob", "attacks": "Zed"}', W)
    assert r.attacks is None and r.flags == ["unknown_speaker", "target_not_witness"]
    r = parse_output('{"speaker": "Aria", "attacks": "Aria"}', W)
    assert r.attacks is None and r.flags == ["self_attack"]


def test_few_shot_is_valid_json():
    for _, ans in FEW_SHOT:
        assert set(json.loads(json.dumps(ans))) == {"speaker", "attacks"}


def test_assemble_and_gold():
    witnesses, gold = gold_lines(TRAIN_LIKE)
    assert witnesses == W
    assert gold == [("Sophia", "Grayson"), ("Grayson", None), ("Aria", "Sophia")]
    results = [LineResult(s, a) for s, a in gold] + [LineResult("Aria", "Sophia")]
    attacks, flags = assemble(results, witnesses)
    assert attacks == [("Sophia", "Grayson"), ("Aria", "Sophia")] and flags == []


def test_messages_without_witness_list():
    msgs = build_messages("Rule", None, "Witness Aria says that Sophia is a spy")
    assert all("Witnesses:" not in m["content"] for m in msgs)


def test_clean_name_and_snap_to_speakers():
    from argpart.llm_extract import clean_name, snap_to_speakers
    assert clean_name(" witness  Mary Ann. ") == "Mary Ann"
    lines = ["Witness Ana says that the milk is warm", "Witness Bob says that ana is lying",
             "Witness Cy says that Yara is lying", "Witness Dan says that the car is red"]
    raw = [LineResult("Ana", None), LineResult("Bob", "ana"), LineResult("Cy", "Yara"),
           LineResult("Dann", None)]   # "Dann" is a copying error: not in its line
    witnesses, res = snap_to_speakers(raw, lines)
    assert witnesses == ["Ana", "Bob", "Cy"]
    assert res[1].attacks == "Ana"                      # snapped to the speaker's spelling
    assert res[2].attacks is None and "target_not_witness" in res[2].flags
    assert res[3].speaker is None and "speaker_not_in_line" in res[3].flags


def test_align_to_line_fixes_autocorrected_names():
    from argpart.llm_extract import align_to_line
    assert align_to_line("Janiyah", "Witness Janiah says that Emory is an impostor") == "Janiah"
    assert align_to_line("Skye", "Witness Daxton says that Skya is not credible") == "Skya"
    assert align_to_line("Grayson", "According to witness Parker, Greyson is a fake.") == "Greyson"
    assert align_to_line("Mary Ann", "Witness Mary Ann says that Amity is lying") == "Mary Ann"
    assert align_to_line("Bob", "Witness Ana says that the milk is warm") == "Bob"   # too far: unchanged
    assert align_to_line(None, "anything") is None


def test_parse_output_aligns_then_snaps():
    line = "Witness Janiah says that Emory is an impostor"
    # Both Janiah and Janiyah are witnesses: the enum-free answer must not pick the wrong one.
    r = parse_output('{"speaker": "Janiyah", "attacks": "Emory"}', ["Janiah", "Janiyah", "Emory"], line)
    assert (r.speaker, r.attacks) == ("Janiah", "Emory") and r.flags == ["name_aligned"]
