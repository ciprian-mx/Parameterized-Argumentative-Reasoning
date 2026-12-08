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


def test_tokens_keep_accents_and_clitics():
    from argpart.query import tokens
    assert tokens("Nguyễn says that Ștefan's car is red.") == ["nguyễn", "says", "that", "ștefan's", "car", "is",
                                                              "red"]
    assert tokens("he said 'hello'") == ["he", "said", "hello"]


def test_llm_fallback_parsing_rejects_booleans_and_reads_past_thinking():
    assert parse_llm_line('{"line": true}', 3) is None            # True == 1 in Python
    assert parse_llm_line('<think>{"line": 0}</think>{"line": 2}', 3) == 2
    assert parse_llm_line('{"line": -1}', 3) is None and parse_llm_line('{"line": "1"}', 3) is None


def test_witness_question():
    from argpart.query import witness_question
    w = ["Ana", "Ana Pop", "Bob"]
    assert witness_question("Final question: can we believe witness Ana Pop?", w) == "Ana Pop"
    assert witness_question("is source Bob credible?", w) == "Bob"
    assert witness_question("Final question: can we believe that Bob is lying?", w) is None
    assert witness_question("can we believe the report by Bob?", w) is None
    assert witness_question("can we believe witness Zed?", w) is None
    assert witness_question(None, w) is None


def test_same_statement_lines():
    from argpart.query import same_statement_lines
    lines = ["Witness Bob says that the milk is warm",
             "Witness Dan says that the milk is warm.",
             "Witness Eve denies that the milk is warm",
             "Witness Fay says that the milk is cold",
             "According to the long and winding report of witness Gus, everyone knows that the milk is warm",
             "Hal: the milk is warm"]
    assert same_statement_lines(0, lines) == [0, 1]
    assert same_statement_lines(2, lines) == [0, 1]          # a denial: the claim is Bob's and Dan's
    assert same_statement_lines(3, lines) == [3]
    assert same_statement_lines(5, lines) == [5]             # no "that": the line alone
    assert same_statement_lines(0, lines[:1] + ["Witness Eve denies that the milk is warm"]) == [0]
    assert same_statement_lines(1, ["Witness Eve denies that the milk is warm",
                                    "Witness Ivy doubts that the milk is warm"]) == [1]


def test_witness_question_handles_word_names_possessives_and_do():
    from argpart.query import witness_question
    assert witness_question("Final question: should we trust Bob?", ["Trust", "Bob"]) == "Bob"
    assert witness_question("Final question: can we believe witness Bob?", ["Can", "Bob"]) == "Bob"
    assert witness_question("Final question: may we believe witness Ana?", ["May", "Ana"]) == "Ana"
    assert witness_question("Final question: is Bob reliable?", ["Reliable", "Bob"]) == "Bob"
    assert witness_question("Can we believe witness May?", ["Can", "May"]) == "May"
    assert witness_question("Should we trust witness May?", ["Trust", "May"]) == "May"
    assert witness_question("Final question: do we believe witness Bob?", ["Alice", "Bob"]) == "Bob"
    assert witness_question("Final question: can we believe Bob's testimony?", ["Alice", "Bob"]) == "Bob"
    assert witness_question("Final question: should we believe what Bob says?", ["Alice", "Bob"]) == "Bob"


def test_match_query_never_breaks_full_coverage_ties_by_line_length():
    # Different-length duplicate lines without "that" must NOT be confident on the shorter one alone
    dup_reported = ['"The milk is warm," said Al', '"The milk is warm," said Mary Ann']
    m = match_query("Final question: can we believe that the milk is warm?", dup_reported)
    assert not m.confident and m.candidates == [0, 1]
    # Short witness-name query hitting both speaker's long fact and attacker's short line
    att_lines = ["Witness Bob says that the backup generator failed to start yesterday morning",
                 "Witness Alice says that Bob is lying"]
    m2 = match_query("Final question: do we believe witness Bob?", att_lines)
    assert not m2.confident and m2.candidates == [0, 1]


def test_select_fallback_lines_budgets_by_size_and_keeps_best():
    from argpart.query import select_fallback_lines
    lines = [f"Witness W{i} says that the box {i} is open" for i in range(300)]
    lines[123] = "Witness Ana says that the milk is warm"
    idx, chosen = select_fallback_lines("is it believable that the milk was warm?", lines, max_chars=500)
    assert idx[0] == 123 and len(chosen) < len(lines)
    assert sum(len(x) for x in chosen) <= 500
    # A single best candidate longer than max_chars is still kept, truncated to max_chars
    big = ["Witness Ana says that " + "warm " * 3000, "Witness Bob says that the car is red"]
    idx2, chosen2 = select_fallback_lines("is it believable that the milk was warm?", big, max_chars=200)
    assert idx2 == [0] and len(chosen2) == 1 and len(chosen2[0]) == 200
