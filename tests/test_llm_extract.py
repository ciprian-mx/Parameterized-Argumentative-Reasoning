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
    sch = json_schema()
    assert sch["properties"]["speaker"] == {"type": "string"}
    assert {"type": "null"} in sch["properties"]["attacks"]["anyOf"]


def test_parse_output():
    assert parse_output('{"speaker": "Aria", "attacks": "Sophia"}', W) == LineResult("Aria", "Sophia", [])
    assert parse_output('<think></think>\n{"speaker": "aria", "attacks": null}', W) == LineResult("Aria", None, [])
    assert parse_output("no json here", W).flags == ["invalid_json"]
    r = parse_output('{"speaker": "Bob", "attacks": "Zed"}', W)
    assert r.attacks is None and r.flags == ["unknown_speaker", "target_not_witness"]
    # a self-attack is kept (the witness is undecided, D2) ...
    r = parse_output('{"speaker": "Aria", "attacks": "Aria"}', W, "Witness Aria says that Aria is a spy")
    assert r.attacks == "Aria" and r.flags == ["self_attack"]
    # ... unless the name occurs once: the model copied the speaker into "attacks"
    r = parse_output('{"speaker": "Aria", "attacks": "Aria"}', W, "Witness Aria says that the car is red")
    assert r.attacks is None and r.flags == ["self_attack_dropped"]
    # "null" written as a string is no name
    r = parse_output('{"speaker": "null", "attacks": "null"}', None, "The same witness also says that Bo is a spy")
    assert (r.speaker, r.attacks) == (None, None) and "unknown_speaker" in r.flags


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


# --------------------------------------------------------------------------- audit fixes (Dec 4)

def test_segment_on_every_layout():
    """Question anywhere (first, last, before a footer), rule before or after the facts,
    headings ("The facts are:", "Testimonies:") never read as testimonies."""
    from argpart.stress import make_axis
    from argpart.synth import make_suite
    from test_stress import ROW
    rows = make_axis("layout", [ROW] * 40, n=40)
    rows += make_suite([dict(ROW, id=f"train-{i:04d}") for i in range(40)], n=40, axes=["layout"])["layout"]
    seen = set()
    for r in rows:
        g = r["gold"]
        seen.add(g["layout"])
        for key in ("binary_prompt", "multi_label_prompt"):
            s = segment(r[key])
            assert "believable testimony" in s.rule, (g["layout"], key, s.rule)
            assert s.question and s.question.endswith("?") and s.question in r[key], (g["layout"], s.question)
            if g["layout"] not in ("paragraph", "multi", "inline", "block"):      # one sentence per line
                assert len(s.testimonies) == len(g["utterances"]), (g["layout"], key, s.testimonies)
            assert not any(t.endswith(":") for t in s.testimonies), (g["layout"], s.testimonies)
    assert {"numbered", "bullets", "no_colon", "question_first", "rule_after",
            "lettered", "labelled", "star", "rule_last"} <= seen


def test_clean_name_edge_cases():
    from argpart.llm_extract import clean_name
    assert clean_name("witness Bob") == "Bob" and clean_name("witnesses Bob") == "Bob"
    assert clean_name("Witness") == "Witness"                   # a bare role noun is left alone
    assert clean_name("Bob.") == "Bob" and clean_name("Bob,") == "Bob"
    assert clean_name("A. B.") == "A. B." and clean_name("A.") == "A"
    for junk in ("null", "None", "n/a", "  ", "", None, 3, True, ["Ana"]):
        assert clean_name(junk) is None, junk


def test_align_keeps_internal_periods_and_apostrophes_of_the_name_as_written():
    from argpart.llm_extract import align_to_line
    assert align_to_line("J Smith", "Witness J. Smith says that Amy is lying") == "J. Smith"
    assert align_to_line("Amy", "Witness Bob says that Amy is lying.") == "Amy"  # sentence-final period
    assert align_to_line("OBrien", "Witness O'Brien says that Amy is lying") == "O'Brien"
    # "Brien" is not a word of "O'Brien" (no match inside a name), and too far to be aligned
    assert align_to_line("Brien", "Witness O'Brien says that Amy is lying") == "Brien"
    # a possessive is still a mention of the name
    r = parse_output('{"speaker": "Ana", "attacks": "Bob"}', None, "Witness Ana says that Bob's story is a lie")
    assert (r.speaker, r.attacks) == ("Ana", "Bob")


def test_align_and_boundary_audit_review_fixes():
    from argpart.llm_extract import _in_line, align_to_line, clean_name
    # single-letter witness at sentence end is not mutated to "A."
    assert align_to_line("A", '"Bob is lying," said A.') == "A"
    assert clean_name("A.") == "A"
    # short names (len <= 2) are never fuzzy-snapped onto articles/copulas like "a" or "is"
    assert align_to_line("x", "Witness Ana says that Bob is a spy") == "x"
    assert align_to_line("it", "Witness Ana says that Bob is a spy") == "it"
    # "O" must not match inside "O'Neil", while possessives still align cleanly without "'s"
    assert not _in_line("O", "Witness O'Neil says that Bob is lying")
    assert align_to_line("Janiyah", "Witness Bob says that Janiah's testimony is false") == "Janiah"
    assert align_to_line("Christophers", "Witness Bob says that Christopher's testimony is false") == "Christopher"
    assert clean_name("Skya's") == "Skya"


def test_four_field_prompt_styles_parsing_and_guards():
    from argpart.llm_extract import FEW_SHOT_4FIELD, PROMPT_STYLES, extract_rule_phrases
    assert PROMPT_STYLES == ("baseline_2field", "few_shot", "rules", "few_shot_rules")
    assert extract_rule_phrases("unless there is believable testimony that they are a faker, not believable. Now consider") == [
        "a faker", "not believable"
    ]
    # Prompt styles
    m_fs = build_messages("Rule", None, "Witness A says that B is lying", prompt_style="few_shot")
    m_rl = build_messages("Rule", None, "Witness A says that B is lying", prompt_style="rules")
    m_fr = build_messages("Rule", None, "Witness A says that B is lying", prompt_style="few_shot_rules")
    assert len(m_fs) == 2 + 2 * len(FEW_SHOT_4FIELD)
    assert len(m_rl) == 2  # zero-shot rules only
    assert len(m_fr) == 2 + 2 * len(FEW_SHOT_4FIELD)
    assert json_schema("few_shot")["required"] == ["speaker", "verb", "attacks", "accusation_phrase"]

    # 4-field parsing + phrase_not_in_line check
    raw = '{"speaker": "Egīls", "verb": "says", "attacks": "Ken\'ichi", "accusation_phrase": "mendacious"}'
    r = parse_output(raw, None, "Witness Egīls says that Ken'ichi is mendacious")
    assert (r.speaker, r.verb, r.attacks, r.accusation_phrase) == ("Egīls", "says", "Ken'ichi", "mendacious")
    assert r.flags == []
    r_bad_ph = parse_output('{"speaker": "Bob", "verb": "says", "attacks": "Ana", "accusation_phrase": "invented"}',
                            None, "Witness Bob says that Ana is lying")
    assert "phrase_not_in_line" in r_bad_ph.flags

    # strict allowed_phrases filtering in assemble()
    res = [
        LineResult("Bob", "Ana", verb="says", accusation_phrase="a faker"),
        LineResult("Cy", "Bob", verb="says", accusation_phrase="mendacious"),
    ]
    att_sem, fl_sem = assemble(res, ["Ana", "Bob", "Cy"])
    att_str, fl_str = assemble(res, ["Ana", "Bob", "Cy"], allowed_phrases={"a faker"})
    assert att_sem == [("Bob", "Ana"), ("Cy", "Bob")] and fl_sem == []
    assert att_str == [("Bob", "Ana")] and "filtered_off_rule_phrase" in fl_str

    # false self-attack guard for function-word witnesses "a" and "Is"
    ra = parse_output('{"speaker": "a", "attacks": "a"}', None, "Witness a says that Di-Qiang is a deceiver")
    assert ra.attacks is None and "self_attack_dropped" in ra.flags
    ri = parse_output('{"speaker": "Is", "attacks": "Is"}', None, "Witness Is says that Vaido is a saboteur")
    assert ri.attacks is None and "self_attack_dropped" in ri.flags
    # OBJ_RE ignores non-JSON braces after valid JSON or handles valid object cleanly
    rj = parse_output('note {bad} then {"speaker": "Ana", "attacks": null}', None, "Witness Ana says that sun is hot")
    assert rj.speaker == "Ana" and rj.attacks is None


def test_parse_output_drops_hallucinated_speaker_even_with_witness_list():
    r = parse_output('{"speaker": "Charlie", "attacks": "Bob"}', ["Ana", "Bob", "Charlie"],
                     "Witness Ana says that Bob is lying")
    assert (r.speaker, r.attacks) == (None, None) and "speaker_not_in_line" in r.flags


def test_segment_wrapped_custom_rules_and_decoy_questions():
    wrapped = (
        "The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless someone credible claims that they are a spy.\n\n"
        "Witness Alice says that Bob is a spy\n"
        "Witness Bob says that the door is locked\n\n"
        "Final question: can we believe that the door is locked?"
    )
    sw = segment(wrapped)
    assert "a spy." in sw.rule and len(sw.testimonies) == 2

    custom_after = (
        "Consider the statements:\n\n"
        "Agent Alice says that Bob is a spy\n"
        "Agent Bob says that the door is locked\n\n"
        "Trust every agent unless a reliable agent says they are a spy.\n\n"
        "Final question: can we believe that the door is locked?"
    )
    sa = segment(custom_after)
    assert "a spy." in sa.rule and len(sa.testimonies) == 2

    collision = (
        "Trust every agent unless a reliable agent says they are a spy.\n\n"
        "Agent Alice says that Bob solved the reasoning puzzle\n"
        "Agent Bob says that Alice is a spy\n\n"
        "Final question: can we believe that Bob solved the reasoning puzzle?"
    )
    sc = segment(collision)
    assert "unless a reliable agent" in sc.rule and len(sc.testimonies) == 2

    decoy_q = (
        "The following is a reasoning puzzle. Witnesses should always be believed unless there is believable testimony that they are lying.\n\n"
        "Can we believe that the door is locked?\n\n"
        "The facts are:\n"
        "Witness Alice says that the door is locked\n"
        "Witness Bob asks whether Alice is lying?"
    )
    sd = segment(decoy_q)
    assert sd.question == "Can we believe that the door is locked?" and len(sd.testimonies) == 2


def test_gold_lines_handles_repeated_speakers():
    prompt = (
        "The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless there is believable testimony that they are lying. Now consider the\nfollowing facts:\n\n"
        "Witness Ann says that the sky is blue\n"
        "Witness Ann says that Bob is lying\n"
        "Witness Bob says that the door is locked\n\n"
        "Final question: which witnesses can be believed?"
    )
    witnesses, gold = gold_lines(prompt)
    assert witnesses == ["Ann", "Bob"]
    assert gold == [("Ann", None), ("Ann", "Bob"), ("Bob", None)]


def test_diacritic_and_damerau_alignment_and_snap():
    from argpart.llm_extract import FEW_SHOT_4FIELD, _snap, align_to_line, clean_name

    # Possessive fact example is included in FEW_SHOT_4FIELD
    assert any("'" in line and ans["attacks"] is None for _, line, ans in FEW_SHOT_4FIELD)

    # NFD -> NFC normalization in clean_name
    assert clean_name("Tha\u0309o") == "Th\u1ea3o"

    # Diacritic-folded alignment (including Vietnamese Thảo, Thảo-77, and Đorđe)
    assert align_to_line("Thao", "Witness Egīls says that Thảo is a charlatan") == "Thảo"
    assert align_to_line("Tháo", "Witness Egīls says that Thảo is a charlatan") == "Thảo"
    assert align_to_line("Tha\u0309o", "Witness Egīls says that Thảo is a charlatan") == "Thảo"
    assert align_to_line("Tao", "Witness Egīls says that Thảo is a charlatan") == "Thảo"
    assert align_to_line("Thao-77", "Witness Gábor-52 says that Thảo-77 is a fraud") == "Thảo-77"
    assert align_to_line("Dorde", "Witness Đorđe says that Thảo is a charlatan") == "Đorđe"

    # Damerau-Levenshtein transposition + unique 2-edit recovery on 6-letter nonce names
    assert align_to_line("vwjwyc", "Witness vxlkex says that vwjywc is qrihw") == "vwjywc"
    assert align_to_line("fneuku", "Witness tidprj says that fneuuk is mjvli") == "fneuuk"
    assert align_to_line("vwaxwc", "Witness vxlkex says that vwjywc is qrihw") == "vwjywc"
    assert align_to_line("fnaauk", "Witness tidprj says that fneuuk is mjvli") == "fneuuk"

    # Non-regression: short names, substring non-match, stopwords, and ambiguous 2-edit candidates stay untouched
    assert align_to_line("Brien", "Witness O'Brien says that Amy is lying") == "Brien"
    assert align_to_line("wittes", "Witness Ana says that Bob is lying") == "wittes"
    assert align_to_line("qwerzx", "Witness qwerty says that qwerab is blorf") == "qwerzx"

    # Diacritic-folded _snap when unique, but refuses ambiguity
    assert _snap("Thao", ["Egīls", "Thảo"]) == "Thảo"
    assert _snap("Thao", ["Thảo", "Thao"]) == "Thao"  # exact match wins
    assert _snap("Thao", ["Thảo", "Tháo"]) is None    # ambiguous folded matches refused
