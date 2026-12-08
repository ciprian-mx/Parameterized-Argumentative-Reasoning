from argpart.metadata import graph_metadata
from argpart.parser import parse_prompt
from argpart.pipeline import predict_row

HEADER = ("The following is a reasoning puzzle. Witnesses should always be believed\n"
          "unless there is believable testimony that they are {phrase}. Now consider the\n"
          "following facts:\n\n")
BIN_Q = ("\nFinal question: can we believe that {q}?\n"
         'End your answer with: "Answer: yes or no".')
MULTI_Q = ("\nFinal question: which witnesses can be believed?\n"
           'End your answer with: "Answer: list of names that can be believed".\n'
           "E.g. Answer: ['Alice', 'Bob']")

TRAIN_EXAMPLE = [
    "Witness Sophia says that Grayson is a spy",
    "Witness Brooklyn says that Grayson is a spy",
    "Witness Aidan says that Sophia is a spy",
    "Witness Grayson says that the account was hacked",
    "Witness Aria says that Aidan is a spy",
]


def make(lines, q="the account was hacked", phrase="a spy"):
    body = "\n".join(lines) + "\n"
    return (HEADER.format(phrase=phrase) + body + BIN_Q.format(q=q),
            HEADER.format(phrase=phrase) + body + MULTI_Q)


def test_parse_train_example():
    b, _ = make(TRAIN_EXAMPLE)
    pz = parse_prompt(b)
    assert pz.kind == "binary"
    assert pz.attack_phrase == "a spy"
    assert pz.witnesses == ["Sophia", "Brooklyn", "Aidan", "Grayson", "Aria"]
    assert set(pz.attacks) == {("Sophia", "Grayson"), ("Brooklyn", "Grayson"),
                               ("Aidan", "Sophia"), ("Aria", "Aidan")}
    assert pz.facts == {"Grayson": "the account was hacked"}
    assert pz.queried == ["Grayson"]


def test_predict_train_example_matches_gold():
    b, m = make(TRAIN_EXAMPLE)
    p = predict_row({"id": "x", "binary_prompt": b, "multi_label_prompt": m})
    assert p.binary == "no"
    assert sorted(p.multi_label) == ["Aria", "Brooklyn", "Sophia"]
    assert p.flags == []


def test_multi_word_attack_phrase():
    lines = ["Witness Ann says that Bo is a snake-oil salesman", "Witness Bo says that the door is locked"]
    pz = parse_prompt(make(lines, q="the door is locked", phrase="a snake-oil salesman")[0])
    assert pz.attacks == [("Ann", "Bo")]
    assert pz.queried == ["Bo"]


def test_fact_with_is_is_not_an_attack():
    # "the door is locked" contains " is " but its subject is not a witness.
    lines = ["Witness Ann says that the door is locked"]
    pz = parse_prompt(make(lines, q="the door is locked")[0])
    assert pz.attacks == [] and pz.facts == {"Ann": "the door is locked"}


def test_other_phrase_is_flagged_not_used():
    lines = ["Witness Ann says that Bo is lying", "Witness Bo says that the door is locked"]
    b, m = make(lines, q="the door is locked", phrase="a spy")
    pz = parse_prompt(b)
    assert pz.attacks == []
    assert pz.other_is == [("Ann", "Bo", "lying")]
    assert "other_is" in predict_row({"id": "x", "binary_prompt": b, "multi_label_prompt": m}).flags


def test_unknown_line_and_missing_query_are_flagged():
    lines = ["Witness Ann says that the door is locked", "Bo claims that Ann lied"]
    b, m = make(lines, q="the window was open")
    p = predict_row({"id": "x", "binary_prompt": b, "multi_label_prompt": m})
    assert p.binary == "no"                     # fallback
    assert {"unparsed_lines", "query_not_found"} <= set(p.flags)


def test_metadata_chain_and_star():
    chain = graph_metadata(["A", "B", "C"], [("B", "A"), ("C", "B")], "A")
    assert chain["shape"] == "chain" and chain["query_depth"] == 2
    star = graph_metadata(["A", "B", "C", "D"], [("B", "A"), ("C", "A"), ("D", "C")], "A")
    assert star["shape"] == "star" and star["query_depth"] == 2 and star["query_in_degree"] == 2


def test_a_witness_who_testifies_twice_is_parsed_line_by_line_and_flagged():
    lines = ["Witness Ann says that Bo is a spy", "Witness Bo says that the door is locked",
             "Witness Ann says that Cy is a spy", "Witness Cy says that the sky is blue",
             "Witness Ann says that Bo is a spy"]
    b, m = make(lines, q="the door is locked")
    pz = parse_prompt(b)
    assert pz.witnesses == ["Ann", "Bo", "Cy"] and pz.duplicate_speakers == ["Ann"]
    assert pz.attacks == [("Ann", "Bo"), ("Ann", "Cy")]            # every line counts, no duplicates
    assert pz.statements["Ann"] == "Bo is a spy" and len(pz.testimonies) == 5
    assert "duplicate_speaker" in predict_row({"id": "x", "binary_prompt": b, "multi_label_prompt": m}).flags


def test_a_question_before_the_facts_does_not_end_them():
    lines = ["Witness Ann says that Bo is a spy", "Witness Bo says that the door is locked"]
    b = ("Final question: can we believe that the door is locked?\n\n"
         + HEADER.format(phrase="a spy") + "\n".join(lines) + "\n")
    pz = parse_prompt(b)
    assert pz.witnesses == ["Ann", "Bo"] and pz.attacks == [("Ann", "Bo")] and pz.queried == ["Bo"]


def test_query_matching_is_case_insensitive_and_keeps_every_speaker():
    lines = ["Witness Ann says that the Door is locked", "Witness Bo says that the door is locked",
             "Witness Cy says that the door is locked"]
    assert parse_prompt(make(lines, q="the door is locked")[0]).queried == ["Ann", "Bo", "Cy"]
    assert parse_prompt(make(lines[:1], q="the door is locked")[0]).queried == ["Ann"]


def test_silent_parser_hazards_are_flagged():
    cases = [
        # possessive content attack alongside a valid attack
        ["Witness Charlie says that Bob is lying",
         "Witness Bob says that Alice's testimony is false",
         "Witness Alice says that the door is locked"],
        # lowercase target alongside a valid attack
        ["Witness Charlie says that Bob is lying",
         "Witness Bob says that alice is lying",
         "Witness Alice says that the door is locked"],
        # non-standard self-attack alongside a valid attack
        ["Witness Charlie says that Bob is lying",
         "Witness Bob says that the door is locked",
         "Witness Alice says that witness Alice is lying"],
    ]
    for lines in cases:
        b, m = make(lines, q="the door is locked", phrase="lying")
        p = predict_row({"id": "x", "binary_prompt": b, "multi_label_prompt": m})
        assert "fact_mentions_witness" in p.flags, lines
    # flags remain sorted even when witness_set_differs fires
    b, _ = make(["Witness Ann says that Bo is lying", "Witness Bo says that the door is locked"], phrase="lying")
    _, m = make(["Witness Ann says that Cy is lying", "Witness Cy says that the door is locked"], phrase="lying")
    p = predict_row({"id": "x", "binary_prompt": b, "multi_label_prompt": m})
    assert "witness_set_differs" in p.flags and p.flags == sorted(p.flags)


def test_parser_official_test_variants_and_no_function_word_false_alarms():
    # Quoted speaker-last, trust lines, comma-listed rule phrases, "can it be believed that",
    # and English function-word / rule-word witnesses ("The", "Is", "One", "a", "Baron")
    body = (
        "The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless there is believable testimony that they are a faker, not believable, a Baron Munchausen. "
        "Now consider the\nfollowing facts:\n\n"
        '"the package contained cash", says witness The\n'
        '"The is not believable", says witness Is\n'
        'Witness Baron says that Naftali is a Baron Munchausen\n'
        'Witness Ice says that One is not an odd number.\n'
        'Witness a says that Is is a faker\n'
        'Witness The says they trust a\n'
    )
    b = body + '\nFinal question: can it be believed that the package contained cash?\nEnd your answer with: "Answer: yes or no".'
    m = body + '\nFinal question: which witnesses can be believed?'
    p = predict_row({"id": "t3", "binary_prompt": b, "multi_label_prompt": m})
    assert "fact_mentions_witness" not in p.flags
    assert "unparsed_lines" not in p.flags
    assert "other_is" not in p.flags
    assert "unknown_question" not in p.flags
    assert p.flags == ["duplicate_speaker"]  # only because "The" has both a fact and a trust line
    assert p.binary == "yes"                 # "a" attacks "Is" -> "Is" is OUT -> "The" is IN!
    assert set(p.multi_label) == {"The", "Baron", "Ice", "a"}


def test_no_witness_line_is_flagged():
    b, m = make(["Ann claims that Bo lied"], q="Bo lied")
    p = predict_row({"id": "x", "binary_prompt": b, "multi_label_prompt": m})
    assert "no_witnesses" in p.flags and p.multi_label == []


def test_metadata_multi_target_dedup_and_missing_query():
    from argpart.metadata import QUERY_KEYS
    m = graph_metadata(["A", "B", "C"], [("B", "A"), ("B", "C")], "A")
    assert m["shape"] == "multi_target" and m["max_out_degree"] == 2
    m = graph_metadata(["A", "B", "C"], [("B", "A"), ("B", "A")], "A")
    assert m["n_attacks"] == 1 and m["shape"] == "chain" and m["n_outside_query_component"] == 1
    m = graph_metadata(["A", "B"], [("B", "A")], None)
    assert all(k in m and m[k] is None for k in QUERY_KEYS)
