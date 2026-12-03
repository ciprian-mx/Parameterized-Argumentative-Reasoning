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
