"""Scripts under scripts/ that compute numbers we report: checked against the library."""
import importlib.util
import json
import random
import sys
from pathlib import Path

import pytest

from test_stress import ROW

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def load_script(name: str):
    spec = importlib.util.spec_from_file_location(f"script_{name}", SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_compare_suites_macro_f1_matches_the_official_scorer():
    pytest.importorskip("sklearn")
    cs = load_script("compare_suites")
    from argpart.evaluate import task1_scores
    rng = random.Random(0)
    for _ in range(300):
        n = rng.randint(1, 12)
        gold = [rng.choice(["yes", "no"]) for _ in range(n)]          # often a single class
        pred = [rng.choice(["yes", "no", "no", "maybe", None, "YES "]) for _ in range(n)]
        assert cs.macro_f1(gold, pred) == pytest.approx(task1_scores(gold, pred)["macro_f1"]), (gold, pred)


def test_analyze_data_runs_on_an_unlabeled_shifted_set(tmp_path, monkeypatch):
    pytest.importorskip("pandas")
    pytest.importorskip("sklearn")          # the script imports the official scorer
    from argpart.stress import make_axis
    rows = make_axis("layout", [ROW] * 8, n=8) + make_axis("questions", [ROW] * 4, n=4)
    data = tmp_path / "test.jsonl"
    with open(data, "w", encoding="utf-8") as f:
        for r in rows:          # the test file has no answers and no gold
            f.write(json.dumps({k: r[k] for k in ("id", "binary_prompt", "multi_label_prompt")}) + "\n")
    out = tmp_path / "analysis"
    monkeypatch.setattr(sys, "argv", ["analyze_data.py", "--data", str(data), "--out", str(out)])
    load_script("analyze_data").main()
    report = (out / "report.md").read_text(encoding="utf-8")
    assert f"Puzzles: **{len(rows)}**" in report and "Parser + solver vs gold" not in report


def test_compare_suites_verdict_reports_pass_fail_and_ci_agreement():
    cs = load_script("compare_suites")
    # Both pass, overlapping CIs -> robust
    a = {"t1": 0.99, "t1_ci": (0.96, 1.00), "t2": 0.98, "t2_ci": (0.94, 1.00)}
    b = {"t1": 0.98, "t1_ci": (0.95, 1.00), "t2": 0.97, "t2_ci": (0.92, 0.99)}
    assert cs.verdict(a, b, 0.95) == "robust"
    # Both fail, non-overlapping CIs (like cycles 0.02 vs 0.26) -> weakness AND suites disagree
    c1 = {"t1": 0.89, "t1_ci": (0.83, 0.95), "t2": 0.02, "t2_ci": (0.01, 0.07)}
    c2 = {"t1": 0.82, "t1_ci": (0.73, 0.90), "t2": 0.26, "t2_ci": (0.18, 0.35)}
    v = cs.verdict(c1, c2, 0.95)
    assert "weakness (both suites)" in v and "suites disagree" in v
    # One passes, one fails, non-overlapping -> suites disagree + names which passed
    hi = {"t1": 0.98, "t1_ci": (0.95, 1.00), "t2": 0.98, "t2_ci": (0.93, 0.99)}
    lo = {"t1": 0.65, "t1_ci": (0.55, 0.75), "t2": 0.42, "t2_ci": (0.33, 0.52)}
    v2 = cs.verdict(hi, lo, 0.95)
    assert "suites disagree" in v2 and "stress passes, synth fails" in v2


def test_mutation_test_audit_fails_when_any_mutation_never_applies(tmp_path, monkeypatch):
    from argpart.stress import make_axis
    rows = make_axis("nonce", [ROW] * 5, n=5)       # no self-attacks or pronouns -> applied == 0
    (tmp_path / "nonce.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["mutation_test_audit.py", "--dir", str(tmp_path)])
    with pytest.raises(SystemExit) as exc:
        load_script("mutation_test_audit").main()
    assert exc.value.code == 1


def test_run_system_parser_mode_and_multi_label_only_scoring(tmp_path, monkeypatch):
    pytest.importorskip("sklearn")
    data = tmp_path / "mini.jsonl"
    row_no = dict(ROW, id="r-no", binary="no", multi_label=["Aidan", "Leo", "Mia", "Sophia"])
    row_yes = dict(
        ROW, id="r-yes",
        binary_prompt=ROW["binary_prompt"].replace("the account was hacked", "the car is red"),
        binary="yes", multi_label=["Aidan", "Leo", "Mia", "Sophia"],
    )
    data.write_text(json.dumps(row_no) + "\n" + json.dumps(row_yes) + "\n", encoding="utf-8")
    out = tmp_path / "out"
    monkeypatch.setattr(sys, "argv", ["run_system.py", "--mode", "parser",
                                      "--data", f"mini={data}", "--out", str(out)])
    load_script("run_system").main()
    sc = json.loads((out / "mini" / "parser" / "scores.json").read_text(encoding="utf-8"))
    assert sc["mode"] == "parser" and sc["scores"]["task1"]["macro_f1"] == 1.0
    assert sc["scores"]["task2"]["strict_accuracy"] == 1.0
    # multi_label-only gold file (no "binary" key) still scores Task 2 cleanly
    data_t2 = tmp_path / "t2only.jsonl"
    data_t2.write_text(json.dumps({k: row_no[k] for k in ("id", "binary_prompt", "multi_label_prompt", "multi_label")}) + "\n",
                       encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["run_system.py", "--mode", "parser",
                                      "--data", f"t2={data_t2}", "--out", str(out)])
    load_script("run_system").main()
    sc2 = json.loads((out / "t2" / "parser" / "scores.json").read_text(encoding="utf-8"))
    assert "task1" not in sc2["scores"] and sc2["scores"]["task2"]["strict_accuracy"] == 1.0


def test_run_ablation_dry_run_with_fake_engine(tmp_path, monkeypatch):
    pytest.importorskip("sklearn")
    from argpart.eval_suite import make_axis
    suite_dir = tmp_path / "eval_suite"
    suite_dir.mkdir()
    dev_mini = [dict(ROW, id=f"dev-{i:03d}") for i in range(4)]
    for ax in ("dev_clean", "quoted", "multiphrase"):
        rows = make_axis(ax, dev_mini, n=3)
        (suite_dir / f"{ax}.jsonl").write_text(
            "\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8"
        )
    out = tmp_path / "ablation_out"
    monkeypatch.setattr(sys, "argv", [
        "run_ablation.py", "--fake-engine",
        "--data-dir", str(suite_dir),
        "--axes", "dev_clean", "quoted", "multiphrase",
        "--strategies", "baseline_2field", "few_shot_rules", "rewriter",
        "--out", str(out),
    ])
    load_script("run_ablation").main()
    sm = json.loads((out / "summary.json").read_text(encoding="utf-8"))
    assert set(sm["results"]) == {"baseline_2field", "few_shot_rules", "rewriter"}
    assert (out / "summary.md").exists()
    assert sm["results"]["rewriter"]["dev_clean"]["task2"]["strict_accuracy"] == 1.0
