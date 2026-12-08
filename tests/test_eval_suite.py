"""Tests for the 7-axis dev-derived validation suite (`argpart.eval_suite`)."""
from argpart.audit import grounded_by_characteristic_function
from argpart.eval_suite import EVAL_AXES, make_all
from test_stress import ROW


def test_eval_suite_all_7_axes_deterministic_and_solver_checked():
    dev = [dict(ROW, id=f"dev-{i:03d}") for i in range(6)]
    s1 = make_all(dev, n=4, seed=42)
    s2 = make_all(dev, n=4, seed=42)
    assert s1 == s2
    assert tuple(s1) == EVAL_AXES

    for ax, rows in s1.items():
        assert len(rows) == 4, ax
        for r in rows:
            g = r["gold"]
            ext = grounded_by_characteristic_function(g["witnesses"], [tuple(a) for a in g["attacks"]])
            assert {x.lower() for x in ext} == {x.lower() for x in r["multi_label"]}
            exp_bin = "yes" if g["queried"].lower() in {x.lower() for x in ext} else "no"
            assert exp_bin == r["binary"]

    # multiphrase includes both semantic and strict_listed gold
    mp0 = s1["multiphrase"][0]["gold"]
    assert "strict_attacks" in mp0 and "strict_binary" in mp0 and "strict_multi_label" in mp0
    # quoted includes '"...", says witness'
    assert any(', says witness ' in r["multi_label_prompt"] for r in s1["quoted"])
    # trust includes 'says they trust'
    assert any(' says they trust ' in r["multi_label_prompt"] for r in s1["trust"])
    # hard_names_scale hits 100+ witnesses with lowercase/word names
    assert all(len(r["gold"]["witnesses"]) >= 80 for r in s1["hard_names_scale"])
