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
