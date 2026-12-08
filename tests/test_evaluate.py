import pytest

from argpart.evaluate import SubmissionError, evaluate, item_f1, task1_scores, task2_scores


def test_task1_perfect():
    s = task1_scores(["yes", "no", "no"], ["yes", "no", "no"])
    assert s["macro_f1"] == 1.0 and s["accuracy"] == 1.0


def test_task1_always_yes_on_imbalanced_data():
    # 8 "yes", 2 "no", the system always answers "yes":
    # accuracy 0.8, but F1(no) = 0 and F1(yes) = 2*0.8*1/1.8 ≈ 0.889 → macro ≈ 0.444
    gold = ["yes"] * 8 + ["no"] * 2
    s = task1_scores(gold, ["yes"] * 10)
    assert s["accuracy"] == pytest.approx(0.8)
    assert s["macro_f1"] == pytest.approx(0.4444, abs=1e-3)


def test_task1_invalid_counts_as_wrong():
    s = task1_scores(["yes", "no"], ["Yes ", "maybe"])
    assert s["accuracy"] == 0.5


def test_item_f1():
    assert item_f1({"Bob", "Dan"}, {"Bob", "Dan"}) == 1.0
    assert item_f1({"Bob", "Dan"}, {"Bob"}) == pytest.approx(2 / 3)
    assert item_f1({"Bob"}, {"Alice"}) == 0.0
    assert item_f1(set(), set()) == 1.0


def test_task2_strict_ignores_order():
    s = task2_scores([["Bob", "Dan"], ["Bob", "Dan"]], [["Dan", "Bob"], ["Bob"]])
    assert s["strict_accuracy"] == 0.5
    assert s["item_f1"] == pytest.approx((1 + 2 / 3) / 2)


def test_official_example_and_missing_prediction():
    gold = [
        {"id": "ex", "binary": "no", "multi_label": ["Bob", "Dan"]},
        {"id": "lipsa", "binary": "yes", "multi_label": ["Eve"]},
    ]
    pred = [{"id": "ex", "binary": "no", "multi_label": ["Dan", "Bob"]}]
    s = evaluate(gold, pred)
    assert s["missing"] == 1
    assert s["task1"]["accuracy"] == 0.5
    assert s["task2"]["strict_accuracy"] == 0.5


def test_names_case_insensitive():
    s = task2_scores([["Bob", "Dan"]], [["bob", "DAN"]])
    assert s["strict_accuracy"] == 1.0


def test_unknown_or_duplicate_ids_rejected():
    gold = [{"id": "a", "binary": "no", "multi_label": []}]
    with pytest.raises(SubmissionError):
        evaluate(gold, [{"id": "b", "binary": "no"}])
    with pytest.raises(SubmissionError):
        evaluate(gold, [{"id": "a", "binary": "no"}, {"id": "a", "binary": "yes"}])


def test_empty_list_is_valid_answer():
    s = task2_scores([[]], [[]])
    assert s["strict_accuracy"] == 1.0 and s["item_f1"] == 1.0


def test_missing_or_invalid_prediction_is_wrong_even_for_an_empty_gold_list():
    s = task2_scores([[], [], [], []], [None, "garbage", [1], []])
    assert s["strict_accuracy"] == 0.25 and s["item_f1"] == 0.25


def test_odd_ids_and_empty_inputs_do_not_crash():
    gold = [{"id": "a", "binary": "no", "multi_label": []}]
    with pytest.raises(SubmissionError):
        evaluate(gold, [{"id": ["a"], "binary": "no"}])        # unhashable id
    with pytest.raises(SubmissionError):
        evaluate(gold, [{"binary": "no"}])                     # no id
    assert task1_scores([], []) == {"macro_f1": 0.0, "accuracy": 0.0}
    assert task2_scores([], [])["strict_accuracy"] == 0.0
    # bool True must not collide with int 1
    with pytest.raises(SubmissionError):
        evaluate([{"id": 1, "binary": "no", "multi_label": []}], [{"id": True, "binary": "no"}])
    # strict_ids=False with unhashable id must not crash
    s_unh = evaluate(gold, [{"id": ["a"], "binary": "no", "multi_label": []}], strict_ids=False)
    assert s_unh["missing"] == 1
    # empty predictions still return zeroed task1 & task2 keys when gold has them
    s_empty = evaluate(gold, [])
    assert s_empty["missing"] == 1
    assert s_empty["task1"]["accuracy"] == 0.0 and s_empty["task2"]["strict_accuracy"] == 0.0
