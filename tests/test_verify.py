"""Tests for `argpart.verify` (regex verification and Test 3 cross-block consistency)."""
from argpart.system import SystemPrediction
from argpart.verify import check_test3_consistency, verify_predictions

HEAD = ("The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless there is believable testimony that they are lying. Now consider the\nfollowing facts:\n\n")


def _row(rid: str, lines: list[str], q: str = "the door is locked"):
    body = HEAD + "\n".join(lines) + "\n\n"
    return {
        "id": rid,
        "binary_prompt": body + f"Final question: can we believe that {q}?",
        "multi_label_prompt": body + "Final question: which witnesses can be believed?",
    }


def test_verify_predictions_agreement_and_disagreement_report():
    r1 = _row("p1", ["Witness Ana says that the door is locked", "Witness Bob says that Ana is lying"])
    p_good = SystemPrediction(
        "p1", "no", ["Bob"], "llm", [],
        graph={"witnesses": ["Ana", "Bob"], "attacks": [["Bob", "Ana"]]},
    )
    rep_ok = verify_predictions([r1], [p_good])
    assert rep_ok["task1_agreement"] == 1.0 and rep_ok["task2_exact_agreement"] == 1.0
    assert rep_ok["graph_exact_agreement"] == 1.0 and rep_ok["disagreement_count"] == 0

    p_bad = SystemPrediction(
        "p1", "yes", ["Ana", "Bob"], "llm", [],
        graph={"witnesses": ["Ana", "Bob"], "attacks": []},
    )
    rep_bad = verify_predictions([r1], [p_bad])
    assert rep_bad["task1_agreement"] == 0.0 and rep_bad["disagreement_count"] == 1
    assert rep_bad["disagreements"][0]["missed_edges"] == [["bob", "ana"]]


def test_check_test3_consistency_detects_cross_block_drift():
    r1 = _row("part-test3-0001", ["Witness Ana says that the door is locked"])
    r3 = _row("part-test3-0401", ["Witness Ana says that the door is locked"])
    r5 = _row("part-test3-0801", ["Witness Ana says that the door is locked", "Witness Ana says they trust Bob"])
    p1 = SystemPrediction("part-test3-0001", "yes", ["Ana"], "llm", graph={"witnesses": ["Ana"], "attacks": []})
    p3 = SystemPrediction("part-test3-0401", "yes", ["Ana"], "llm", graph={"witnesses": ["Ana"], "attacks": []})
    # Deliberately introduce a disagreement in B5:
    p5 = SystemPrediction("part-test3-0801", "no", [], "llm", graph={"witnesses": ["Ana"], "attacks": [["Ana", "Ana"]]})
    res = check_test3_consistency([r1, r3, r5], [p1, p3, p5])
    assert res["B1_vs_B3"]["t2_agreement"] == 1.0
    assert res["B1_vs_B5"]["t2_agreement"] == 0.0
    assert res["B1_B3_B5_shared"] == 1 and res["B1_B3_B5_all_agree"] == 0.0
