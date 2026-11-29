"""Metricile PART.

Task 1 (binary):      macro-F1 pe "yes"/"no" (metrica principală) + acuratețe.
Task 2 (multi-label): strict accuracy (mulțimea prezisă == mulțimea gold; metrica principală)
                      + F1 mediu pe itemi.

Rulare:
    python -m argpart.evaluate --gold data/raw/train.jsonl --pred runs/<run>/predictions.jsonl
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from sklearn.metrics import accuracy_score, f1_score

LABELS = ["yes", "no"]


def load_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def _norm_label(x) -> str:
    """Normalizează un răspuns binar; orice altceva decât yes/no devine 'invalid' (deci greșit)."""
    if not isinstance(x, str):
        return "invalid"
    x = x.strip().lower()
    return x if x in LABELS else "invalid"


def _norm_names(xs) -> set[str]:
    if not isinstance(xs, (list, tuple)):
        return set()
    return {str(x).strip() for x in xs}


def task1_scores(gold: list[str], pred: list) -> dict:
    g = [_norm_label(x) for x in gold]
    p = [_norm_label(x) for x in pred]
    return {
        "macro_f1": f1_score(g, p, labels=LABELS, average="macro", zero_division=0),
        "accuracy": accuracy_score(g, p),
    }


def item_f1(gold: set[str], pred: set[str]) -> float:
    if not gold and not pred:
        return 1.0
    tp = len(gold & pred)
    if tp == 0:
        return 0.0
    precision, recall = tp / len(pred), tp / len(gold)
    return 2 * precision * recall / (precision + recall)


def task2_scores(gold: list[list[str]], pred: list) -> dict:
    gs = [_norm_names(x) for x in gold]
    ps = [_norm_names(x) for x in pred]
    n = len(gs)
    return {
        "strict_accuracy": sum(g == p for g, p in zip(gs, ps)) / n,
        "item_f1": sum(item_f1(g, p) for g, p in zip(gs, ps)) / n,
    }


def evaluate(gold_rows: list[dict], pred_rows: list[dict]) -> dict:
    """Aliniază după `id`. Un item fără predicție contează ca greșit."""
    preds = {r["id"]: r for r in pred_rows}
    missing = [r["id"] for r in gold_rows if r["id"] not in preds]
    out = {"n": len(gold_rows), "missing": len(missing)}
    if any("binary" in r for r in pred_rows):
        out["task1"] = task1_scores(
            [r["binary"] for r in gold_rows],
            [preds.get(r["id"], {}).get("binary") for r in gold_rows],
        )
    if any("multi_label" in r for r in pred_rows):
        out["task2"] = task2_scores(
            [r["multi_label"] for r in gold_rows],
            [preds.get(r["id"], {}).get("multi_label") for r in gold_rows],
        )
    return out


def main():
    ap = argparse.ArgumentParser(description="Evaluare PART")
    ap.add_argument("--gold", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--out", help="opțional: scrie scorurile în acest fișier JSON")
    args = ap.parse_args()
    scores = evaluate(load_jsonl(args.gold), load_jsonl(args.pred))
    print(json.dumps(scores, indent=2))
    if args.out:
        Path(args.out).write_text(json.dumps(scores, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
