"""The graph-first synthetic suite (synth.py): gold by construction, checked three ways."""
import random

from argpart.audit import audit_row
from argpart.pipeline import predict_row
from argpart.solver import believed
from argpart.synth import (ATTACK_KINDS, AXES, Pools, Unit, World, base_world, closed_form, make_suite,
                           pools_from, profile_of, query_depth)

from test_stress import ROW


def _suite(n=3):
    rows = [dict(ROW, id=f"train-{i:04d}") for i in range(n)]
    return make_suite(rows, n=n)


def test_every_axis_is_audited_clean_and_has_a_twin():
    suite = _suite()
    plain = {r["id"] for r in suite["plain"]}
    assert set(AXES) <= set(suite)
    for axis, rows in suite.items():
        for r in rows:
            assert audit_row(r) == [], (axis, r["id"], audit_row(r))
            assert axis in ("plain", "huge") or r["gold"]["twin"] in plain


def test_units_carry_exactly_the_gold_graph():
    for axis, rows in _suite().items():
        for r in rows:
            g = r["gold"]
            from_units = {(sp, t) for (sp, _), tt in zip(g["utterances"], g["utt_targets"]) if sp for t in tt}
            assert from_units == {tuple(a) for a in g["attacks"]}, (axis, r["id"])
            for k, tt in zip(g["kinds"], g["utt_targets"]):
                assert (k in ATTACK_KINDS) == bool(tt), (axis, r["id"], k)


def test_base_graph_keeps_the_dev_profile_and_the_official_format():
    p = profile_of(ROW, 0)
    w = base_world(p, pools_from([ROW]), random.Random(0))
    assert len(w.names) == p.n_witnesses
    suite = _suite(1)
    base = next(r for r in suite["plain"] if r["id"] == "synth-plain-000")
    pred = predict_row(base)                      # the parser reproduces official gold 100%
    assert pred.flags == [] and pred.binary == base["binary"]
    assert {x.lower() for x in pred.multi_label} == {x.lower() for x in base["multi_label"]}


def test_closed_form_is_steging_parity_rule():
    pools = Pools(["A", "B", "C", "D", "E", "F"], ["the car is red"], ["lying"])
    # Q(0) <- 1 <- 2   and   Q <- 3 : branches of length 2 and 1 -> Q is OUT
    w = World(["A", "B", "C", "D"], [(1, 0), (2, 1), (3, 0)], [Unit("fact", 0)], "lying", "x", [0], pools)
    ins = closed_form(w)
    assert ins == {2, 3} and set(believed(range(4), w.attacks)) == ins
    # only even branches -> Q is IN
    w = World(["A", "B", "C", "D", "E"], [(1, 0), (2, 1), (3, 0), (4, 3)], [], "lying", "x", [0], pools)
    assert closed_form(w) == {0, 2, 4} == set(believed(range(5), w.attacks))
    # not the official shape (a witness attacks two others): no closed form
    w = World(["A", "B", "C"], [(1, 0), (1, 2)], [], "lying", "x", [0], pools)
    assert closed_form(w) is None


def test_suite_is_deterministic():
    a, b = _suite(2), _suite(2)
    assert a == b


def test_query_depth_handles_long_chains_and_cycles():
    chain = [[f"w{i + 1}", f"w{i}"] for i in range(3000)]
    row = {"gold": {"attacks": chain + [["w0", "w3000"]], "stmt_speakers": ["w0"], "query_witness": None}}
    assert query_depth(row) == 3000


def test_questions_axis_has_all_three_kinds():
    """Regression (Dec 3 dry run): duplicates were never generated, because the other fact
    witnesses of official puzzles all state distractors, and only plain facts were eligible.
    Always tests a lookalike-only fixture so the check does not depend on gitignored data/."""
    from collections import Counter
    from test_stress import HEAD
    # Every non-queried fact witness states a lookalike distractor (capitalized non-witness)
    lines = ["Witness Sophia says that Grayson is a spy",
             "Witness Grayson says that the account was hacked",
             "Witness Aria says that Sophia is a spy",
             "Witness Aidan says that Yara is a spy",
             "Witness Mia says that Aria is a spy",
             "Witness Leo says that Zane is a spy"]
    lookalike_row = {
        "id": "train-lookalike",
        "binary_prompt": HEAD + "\n".join(lines) + "\n\nFinal question: can we believe that the account was hacked?",
        "multi_label_prompt": HEAD + "\n".join(lines) + "\n\nFinal question: which witnesses can be believed?",
    }
    rows = [dict(lookalike_row, id=f"train-{i:04d}") for i in range(30)]
    kinds = Counter(f for r in make_suite(rows, n=30, axes=("questions",))["questions"] for f in r["gold"]["flags"])
    assert kinds["q_duplicate"] and kinds["q_witness"] and kinds["q_wording"], kinds
