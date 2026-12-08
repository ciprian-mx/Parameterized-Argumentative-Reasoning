"""Compare the system on the stress suite (edited official text) and on the synthetic suite
(graph first, Steging-style), axis by axis, after `run_system.py --mode all` (notebook 04).

For every axis and mode:
  * Task 1 macro-F1 (95% bootstrap interval), Task 2 strict accuracy and, for the LLM route,
    exact graphs (95% Wilson intervals), on both suites;
  * a two-part verdict reporting (a) whether each suite passes (>= --threshold on both tasks)
    and (b) whether the two suites agree (95% confidence intervals overlap on both tasks):
    both pass -> robust (with "(suites disagree)" if CIs do not overlap); both fail ->
    weakness (with "; suites disagree" if CIs do not overlap); only one passes -> borderline
    if CIs overlap, or suites disagree otherwise;
  * paired test on the synthetic suite: each varied puzzle against its plain twin (same graph,
    official template); McNemar exact test on Task 2 = the effect of the axis alone;
  * difficulty of both suites (witnesses, depth of the queried witness, P(yes)).

    python scripts/compare_suites.py --run runs/full_eval/Qwen3.5-4B
"""
import argparse
import json
import math
import random
import statistics
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.evaluate import LABELS, _norm_label, _norm_names, load_jsonl
from argpart.stress import AXES
from argpart.synth import query_depth

PROJECT = PROJECT_ROOT


def load(path: Path) -> list[dict]:
    return load_jsonl(path)     # skips blank lines, closes the file


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, mid - half), min(1.0, mid + half))


def macro_f1(gold: list[str], pred: list[str]) -> float:
    """Same as `evaluate.task1_scores` (sklearn, zero_division=0): a class with no gold and
    no predicted item scores 0; an invalid or missing answer is wrong. Re-implemented
    because the bootstrap calls it thousands of times."""
    g, p = [_norm_label(x) for x in gold], [_norm_label(x) for x in pred]
    f1s = []
    for c in LABELS:
        tp = sum(a == c and b == c for a, b in zip(g, p))
        fp = sum(a != c and b == c for a, b in zip(g, p))
        fn = sum(a == c and b != c for a, b in zip(g, p))
        f1s.append(2 * tp / (2 * tp + fp + fn) if tp + fp + fn else 0.0)
    return sum(f1s) / len(LABELS)


def bootstrap_f1(gold, pred, n_boot: int = 1000) -> tuple[float, float]:
    rng = random.Random(0)
    idx = list(range(len(gold)))
    vals = sorted(macro_f1([gold[i] for i in s], [pred[i] for i in s])
                  for s in ([rng.choice(idx) for _ in idx] for _ in range(n_boot)))
    return (vals[int(0.025 * n_boot)], vals[int(0.975 * n_boot) - 1])


def mcnemar(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def names(xs) -> set[str] | None:
    return _norm_names(xs)     # None = missing or invalid answer


def results(run: Path, set_name: str, gold_path: Path, mode: str) -> dict | None:
    pred_path = run / set_name / mode / "predictions.jsonl"
    if not (pred_path.exists() and gold_path.exists()):
        return None
    gold = {r["id"]: r for r in load(gold_path)}
    preds = {p["id"]: p for p in load(pred_path)}
    det_path = run / set_name / mode / "details.jsonl"
    details = {d["id"]: d for d in load(det_path)} if det_path.exists() else {}
    per = {}
    for i, g in gold.items():
        p = preds.get(i, {})          # a missing prediction is wrong on both tasks
        gr = (details.get(i) or {}).get("graph")
        exact = None
        if gr is not None:
            exact = (names(gr["witnesses"]) == names(g["gold"]["witnesses"]) and
                     {(" ".join(a.split()).lower(), " ".join(t.split()).lower()) for a, t in gr["attacks"]} ==
                     {(" ".join(a.split()).lower(), " ".join(t.split()).lower()) for a, t in g["gold"]["attacks"]})
        pred_names = names(p.get("multi_label"))
        per[i] = {"t1": _norm_label(p.get("binary")) == _norm_label(g["binary"]),
                  "t2": pred_names is not None and pred_names == names(g["multi_label"]),
                  "exact": exact, "gold_bin": g["binary"], "pred_bin": p.get("binary")}
    ids = list(per)
    if not ids:
        return None
    gb, pb = [per[i]["gold_bin"] for i in ids], [per[i]["pred_bin"] for i in ids]
    k2 = sum(per[i]["t2"] for i in ids)
    ex = [per[i]["exact"] for i in ids if per[i]["exact"] is not None]
    return {"n": len(ids), "per": per, "t1": macro_f1(gb, pb), "t1_ci": bootstrap_f1(gb, pb),
            "t2": k2 / len(ids), "t2_ci": wilson(k2, len(ids)),
            "exact": (sum(ex) / len(ex)) if ex else None, "exact_ci": wilson(sum(ex), len(ex)) if ex else None}


def difficulty(path: Path) -> str:
    if not path.exists():
        return "-"
    rows = load(path)
    return (f"{statistics.median(len(r['gold']['witnesses']) for r in rows):.0f} / "
            f"{statistics.median(query_depth(r) for r in rows):.0f} / "
            f"{sum(r['binary'] == 'yes' for r in rows) / len(rows):.2f}")


def fmt(x, ci=None) -> str:
    if x is None:
        return "-"
    return f"{x:.3f}" + (f" [{ci[0]:.2f}, {ci[1]:.2f}]" if ci else "")


def verdict(a: dict | None, b: dict | None, thr: float) -> str:
    """Report pass/fail of each suite and whether the two suites agree (CI overlap on both tasks)."""
    if a is None or b is None:
        return "missing run"
    pa, pb = a["t1"] >= thr and a["t2"] >= thr, b["t1"] >= thr and b["t2"] >= thr
    def overlap(x, y):
        return x[0] <= y[1] and y[0] <= x[1]
    agree = overlap(a["t1_ci"], b["t1_ci"]) and overlap(a["t2_ci"], b["t2_ci"])
    if pa and pb:
        return "robust" if agree else "robust (suites disagree)"
    if not pa and not pb:
        return "**weakness (both suites)**" if agree else "**weakness (both suites); suites disagree**"
    who = "stress passes, synth fails" if pa else "synth passes, stress fails"
    return (f"borderline ({who}): read the failures" if agree
            else f"**suites disagree ({who}): read the failures**")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True, help="runs/full_eval/<model>")
    ap.add_argument("--stress", default=str(PROJECT / "data" / "stress"))
    ap.add_argument("--synth", default=str(PROJECT / "data" / "synth"))
    ap.add_argument("--modes", nargs="+", default=["llm", "hybrid", "parser"])
    ap.add_argument("--threshold", type=float, default=0.95)
    ap.add_argument("--out", default="", help="markdown report (default: <run>/comparison.md)")
    args = ap.parse_args()
    run, stress, synth = Path(args.run), Path(args.stress), Path(args.synth)
    out = [f"# Stress suite vs synthetic suite ({run.name})", "",
           f"Pass = Task 1 macro-F1 and Task 2 strict accuracy both >= {args.threshold}. Intervals: 95% "
           "(bootstrap for macro-F1, Wilson for accuracies). Graph exact: share of the puzzles that went through "
           "the LLM whose extracted graph equals the gold graph (in hybrid mode, only the puzzles routed to the LLM).",
           ""]
    summary: dict = {}
    for mode in args.modes:
        out += [f"## Mode: {mode}", "",
                "| axis | stress T1 | synth T1 | stress T2 | synth T2 | stress graph exact | synth graph exact "
                "| verdict |", "|---|---|---|---|---|---|---|---|"]
        for axis in AXES:
            a = results(run, axis, stress / f"{axis}.jsonl", mode)
            b = results(run, f"synth_{axis}", synth / f"{axis}.jsonl", mode)
            v = verdict(a, b, args.threshold)
            summary.setdefault(mode, {})[axis] = {
                "stress": None if a is None else {k: a[k] for k in ("n", "t1", "t2", "exact")},
                "synth": None if b is None else {k: b[k] for k in ("n", "t1", "t2", "exact")}, "verdict": v}
            out.append(f"| {axis} | {fmt(a and a['t1'], a and a['t1_ci'])} | {fmt(b and b['t1'], b and b['t1_ci'])} "
                       f"| {fmt(a and a['t2'], a and a['t2_ci'])} | {fmt(b and b['t2'], b and b['t2_ci'])} "
                       f"| {fmt(a and a['exact'])} | {fmt(b and b['exact'])} | {v} |")
        out.append("")

        # paired: varied synthetic puzzle vs its plain twin (same graph, official template)
        twins = results(run, "synth_plain", synth / "plain.jsonl", mode)
        out += [f"### Paired, {mode}: varied vs plain twin (Task 2 strict, synthetic suite)", "",
                "| axis | pairs | twin | varied | twin ok, varied wrong | twin wrong, varied ok | McNemar p |",
                "|---|---|---|---|---|---|---|"]
        for axis in AXES:
            b = results(run, f"synth_{axis}", synth / f"{axis}.jsonl", mode)
            if b is None or twins is None or axis == "huge":
                continue
            rows = {r["id"]: r for r in load(synth / f"{axis}.jsonl")}
            pairs = [(twins["per"][rows[i]["gold"]["twin"]]["t2"], b["per"][i]["t2"])
                     for i in b["per"] if rows[i]["gold"]["twin"] in twins["per"]]
            if not pairs:
                continue
            bb = sum(t and not v for t, v in pairs)
            cc = sum(v and not t for t, v in pairs)
            out.append(f"| {axis} | {len(pairs)} | {sum(t for t, _ in pairs) / len(pairs):.3f} | "
                       f"{sum(v for _, v in pairs) / len(pairs):.3f} | {bb} | {cc} | {mcnemar(bb, cc):.3g} |")
        out.append("")

    out += ["## Difficulty (median witnesses / median depth of the queried witness / P(yes))", "",
            "| axis | stress | synth |", "|---|---|---|"]
    for axis in AXES:
        out.append(f"| {axis} | {difficulty(stress / f'{axis}.jsonl')} | {difficulty(synth / f'{axis}.jsonl')} |")
    out.append(f"| plain twins | - | {difficulty(synth / 'plain.jsonl')} |")
    out.append("")
    text = "\n".join(out) + "\n"
    dest = Path(args.out) if args.out else run / "comparison.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    (dest.with_suffix(".json")).write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(text)
    print("written:", dest)


if __name__ == "__main__":
    main()
