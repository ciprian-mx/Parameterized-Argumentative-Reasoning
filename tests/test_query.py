from argpart.query import llm_schema, match_query, parse_llm_line, queried_statement

LINES = ["Witness Ana says that the milk is warm",
         "Witness Bob says that Ana is lying",
         "Witness Cy says that the milk is cold"]


def test_queried_statement_templates():
    assert queried_statement("Final question: can we believe that the account was hacked?") == "the account was hacked"
    assert queried_statement("Question: should it be believed that is the milk warm?") == "is the milk warm"
    assert queried_statement("Is it true that the car is red?") == "the car is red"


def test_confident_match_survives_word_order_and_punctuation():
    m = match_query("Question: should it be believed that is the milk warm?", LINES)
    assert m.confident and m.line == 0
    m = match_query("Final question: can we believe that the milk is warm?", [line + "." for line in LINES])
    assert m.confident and m.line == 0


def test_uncertain_when_no_line_contains_the_statement():
    m = match_query("Final question: can we believe that the milk had gone sour?", LINES)
    assert not m.confident


def test_uncertain_when_tied():
    m = match_query("Final question: can we believe that the milk is warm?", LINES[:1] * 2)
    assert not m.confident and m.line is None and m.candidates == [0, 1]


def test_llm_fallback_parsing():
    assert parse_llm_line('{"line": 2}', 3) == 2
    assert parse_llm_line('{"line": 7}', 3) is None
    assert parse_llm_line("garbage", 3) is None
    assert llm_schema(3)["properties"]["line"]["enum"] == [0, 1, 2]


def test_fallback_candidates_are_bounded_and_ranked():
    from argpart.query import fallback_candidates
    lines = [f"Witness W{i} says that the box {i} is open" for i in range(1000)]
    lines[537] = "Witness Ana says that the milk is warm"
    cand = fallback_candidates("Final question: is it believable that the milk was warm?", lines, k=40)
    assert len(cand) == 40 and cand[0] == 537
