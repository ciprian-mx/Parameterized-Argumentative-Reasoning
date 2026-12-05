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
