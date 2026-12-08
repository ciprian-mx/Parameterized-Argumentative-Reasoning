from argpart.query import (
    fallback_candidates,
    llm_schema,
    match_query,
    parse_llm_line,
    queried_statement,
    select_fallback_lines,
    tokens,
)

LINES = ["Witness Ana says that the milk is warm",
         "Witness Bob says that Ana is lying",
         "Witness Cy says that the milk is cold"]


def test_queried_statement_templates():
    assert queried_statement("Final question: can we believe that the account was hacked?") == "the account was hacked"
    assert queried_statement("Final question: can it be believed that the package contained cash?") == "the package contained cash"
    assert queried_statement("Question: should it be believed that is the milk warm?") == "is the milk warm"
    assert queried_statement("Is it true that the car is red?") == "the car is red"


def test_confident_match_survives_word_order_and_punctuation():
    m = match_query("Question: should it be believed that is the milk warm?", LINES)
    assert m.confident and m.line == 0
    m = match_query("Final question: can we believe that the milk is warm?", [line + "." for line in LINES])
    assert m.confident and m.line == 0


def test_single_token_nonce_exact_match_is_confident_while_substring_is_not():
    nonce_lines = [
        "Witness xrizku says that gohdxwst",
        "Witness gdzomh says that xrizku is wimuc",
    ]
    m = match_query("Final question: can it be believed that gohdxwst?", nonce_lines)
    assert m.confident and m.line == 0
    # Quoted single-token claim also matches confidently
    m_q = match_query("Final question: can it be believed that gohdxwst?", ['"gohdxwst", says witness xrizku'])
    assert m_q.confident and m_q.line == 0
    # Single-token accidental substring collision in a longer claim stays uncertain
    m_sub = match_query("Final question: can it be believed that warm?", LINES[:1])
    assert not m_sub.confident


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
    lines = [f"Witness W{i} says that the box {i} is open" for i in range(1000)]
    lines[537] = "Witness Ana says that the milk is warm"
    cand = fallback_candidates("Final question: is it believable that the milk was warm?", lines, k=40)
    assert len(cand) == 40 and cand[0] == 537


def test_tokens_keep_accents_and_clitics():
    assert tokens("Nguyễn says that Ștefan's car is red.") == ["nguyễn", "says", "that", "ștefan's", "car", "is", "red"]
    assert tokens("he said 'hello'") == ["he", "said", "hello"]


def test_llm_fallback_parsing_rejects_booleans_and_reads_past_thinking():
    assert parse_llm_line('{"line": true}', 3) is None
    assert parse_llm_line('<think>{"line": 0}</think>{"line": 2}', 3) == 2
    assert parse_llm_line('{"line": -1}', 3) is None and parse_llm_line('{"line": "1"}', 3) is None


def test_match_query_never_breaks_full_coverage_ties_by_line_length():
    dup_reported = ['"The milk is warm," said Al', '"The milk is warm," said Mary Ann']
    m = match_query("Final question: can we believe that the milk is warm?", dup_reported)
    assert not m.confident and m.candidates == [0, 1]


def test_select_fallback_lines_budgets_by_size_and_keeps_best():
    lines = [f"Witness W{i} says that the box {i} is open" for i in range(300)]
    lines[123] = "Witness Ana says that the milk is warm"
    idx, chosen = select_fallback_lines("is it believable that the milk was warm?", lines, max_chars=500)
    assert idx[0] == 123 and len(chosen) < len(lines)
    assert sum(len(x) for x in chosen) <= 500
    big = ["Witness Ana says that " + "warm " * 3000, "Witness Bob says that the car is red"]
    idx2, chosen2 = select_fallback_lines("is it believable that the milk was warm?", big, max_chars=200)
    assert idx2 == [0] and len(chosen2) == 1 and len(chosen2[0]) == 200
