"""The stress-gold audit must pass clean puzzles and catch each kind of gold error."""
import copy

from argpart.audit import audit_row, grounded_by_characteristic_function
from argpart.stress import make_axis

from test_stress import ROW


def test_second_solver_on_known_graphs():
    assert grounded_by_characteristic_function(["a", "b", "c"], [("b", "a"), ("c", "b")]) == {"a", "c"}
    assert grounded_by_characteristic_function(["a", "b"], [("a", "b"), ("b", "a")]) == set()
    assert grounded_by_characteristic_function(["a", "b"], [("a", "a"), ("a", "b")]) == set()
    assert grounded_by_characteristic_function(["a"], []) == {"a"}


def _coref_puzzle():
    for r in make_axis("coref", [ROW] * 10, n=10):
        if len(r["gold"]["utterances"]) >= 6:
            return r
    raise AssertionError("no coref puzzle")


def test_clean_puzzles_pass():
    for axis in ("coref", "negation", "decoys", "narrative", "noise"):
        for r in make_axis(axis, [ROW] * 5, n=5):
            assert audit_row(r) == [], (axis, r["id"])


def test_wrong_answers_are_caught():
    r = copy.deepcopy(_coref_puzzle())
    r["binary"] = "no" if r["binary"] == "yes" else "yes"
    assert "SOLVER_T1" in audit_row(r)
    r = copy.deepcopy(_coref_puzzle())
    r["multi_label"] = r["multi_label"][1:]
    assert "SOLVER_T2" in audit_row(r)


def test_attack_written_as_denial_is_caught():
    r = copy.deepcopy(make_axis("nonce", [ROW], n=1)[0])
    g = r["gold"]
    a, t = next((a, t) for a, t in g["attacks"] if a != t)
    for k, (sp, u) in enumerate(g["utterances"]):
        if sp == a and t in u:
            new = f"Witness {a} denies that {t} is a spy"
            for key in ("binary_prompt", "multi_label_prompt"):
                r[key] = r[key].replace(u, new)
            g["utterances"][k] = [sp, new]
    assert any(p.startswith("EDGE_ON_NON_ATTACK") for p in audit_row(r))


def test_pronoun_after_another_speaker_is_caught():
    r = copy.deepcopy(_coref_puzzle())
    g = r["gold"]
    order, utts = g["order_multi"], g["utterances"]
    k = next(k for k, i in enumerate(order) if utts[i][1].split()[0] in ("She", "He", "They", "The"))
    m = next(m for m in range(len(order)) if abs(m - k) > 1 and utts[order[m - 1]][0] != utts[order[k]][0])
    u, v = utts[order[k]][1], utts[order[m]][1]
    p = r["multi_label_prompt"]
    r["multi_label_prompt"] = p.replace(u, "\0").replace(v, u).replace("\0", v)
    order[k], order[m] = order[m], order[k]
    assert any(p.startswith("PRONOUN_AFTER_OTHER_SPEAKER") for p in audit_row(r))


def test_sentence_missing_or_out_of_order_is_caught():
    r = copy.deepcopy(_coref_puzzle())
    u = r["gold"]["utterances"][0][1]
    r["binary_prompt"] = r["binary_prompt"].replace(u, "")
    assert any(p.startswith("NOT_RENDERED") for p in audit_row(r))


# --------------------------------------------------------------------------- checks added Dec 4

def _replace_sentence(r, old, new):
    for key in ("binary_prompt", "multi_label_prompt"):
        r[key] = r[key].replace(old, new)
    for u in r["gold"]["utterances"]:
        if u[1] == old:
            u[1] = new


def _phrase(r):
    from argpart.audit import RULE_PHRASE
    return RULE_PHRASE.search(" ".join(r["multi_label_prompt"].split())).group(1)


def test_attack_without_the_rule_phrase_is_caught():
    # "Y is unreliable" while the rule says the invented phrase: not an attack by the rule
    r = copy.deepcopy(make_axis("nonce", [ROW], n=1)[0])
    g, p = r["gold"], _phrase(r)
    a, t = next((a, t) for a, t in g["attacks"] if a != t)
    sp, u = next((sp, u) for sp, u in g["utterances"] if sp == a and t in u and p in u)
    _replace_sentence(r, u, u.replace(p, "unreliable"))
    assert f"ATTACK_WITHOUT_RULE_PHRASE {a}->{t}" in audit_row(r)


def test_self_accusation_without_a_self_attack_is_caught():
    r = copy.deepcopy(_coref_puzzle())
    g = r["gold"]
    attackers = {a for a, _ in g["attacks"]}
    sp, u = next((sp, u) for sp, u in g["utterances"] if sp and sp not in attackers and sp in u)
    _replace_sentence(r, u, f"Witness {sp} says that {sp} is {_phrase(r)}")
    assert any(x.startswith(f"UNEXPLAINED_SELF {sp}") for x in audit_row(r))


def test_a_speaker_who_is_not_a_witness_is_caught():
    r = copy.deepcopy(_coref_puzzle())
    r["gold"]["utterances"][0][0] = "Zed"
    assert "PHANTOM_SPEAKER" in audit_row(r)


def test_a_question_about_another_statement_or_witness_is_caught():
    r = copy.deepcopy(_coref_puzzle())
    r["gold"]["stmt"] = "the moon is made of cheese"
    assert "QUESTION_NOT_ABOUT_GOLD_STATEMENT" in audit_row(r)
    r = next(x for x in make_axis("questions", [ROW] * 30, n=30) if x["gold"]["query_witness"])
    r = copy.deepcopy(r)
    g = r["gold"]
    g["query_witness"] = next(w for w in g["witnesses"] if w != g["query_witness"])
    assert "QUESTION_NOT_ABOUT_GOLD_WITNESS" in audit_row(r)


def test_uses_phrase_rejects_unrelated_words_and_bare_truth():
    from argpart.audit import uses_phrase
    assert not uses_phrase("Alice is quoted as saying that Bob is a fraud", "lying")
    assert not uses_phrase("Alice says that the truth about Bob is a fraud", "trevulous")
    assert uses_phrase("Witness Alice says that Bob is liyng", "lying")        # 1 transposition typo
    assert uses_phrase("Witness Alice says that Bob is lyng", "lying")         # 1 deletion typo
    assert uses_phrase("Witness Alice says that Bob's account is fabricated", "lying")


def test_wrong_stmt_speaker_and_missing_gold_stmt_are_caught():
    r = copy.deepcopy(_coref_puzzle())
    g = r["gold"]
    other = next(w for w in g["witnesses"] if w not in g["stmt_speakers"])
    g["stmt_speakers"] = [other]
    ext = grounded_by_characteristic_function(g["witnesses"], [tuple(a) for a in g["attacks"]])
    r["binary"] = "yes" if other in ext else "no"
    assert any(p.startswith("STMT_SPEAKER_DID_NOT_SAY_STMT") for p in audit_row(r))

    r2 = copy.deepcopy(_coref_puzzle())
    del r2["gold"]["stmt"]
    assert "MISSING_GOLD_STMT" in audit_row(r2)
