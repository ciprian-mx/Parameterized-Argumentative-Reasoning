"""PART metrics (as described on argpart.github.io).

Task 1 (binary):      macro-F1 over "yes"/"no" (primary) + accuracy.
Task 2 (multi-label): strict accuracy (predicted set == gold set; primary)
                      + F1 averaged over items.

Usage:
    python -m argpart.evaluate --gold data/raw/train.jsonl --pred runs/<run>/predictions.jsonl
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from sklearn.metrics import accuracy_score, f1_score

LABELS = ["yes", "no"]


def load_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def _norm_label(x) -> str:
    """Normalize a binary answer; anything other than yes/no becomes 'invalid' (counted as wrong)."""
    if not isinstance(x, str):
        return "invalid"
    x = x.strip().lower()
    return x if x in LABELS else "invalid"


def _norm_names(xs) -> set[str] | None:
    """Names are compared case-insensitively (official rule: capitalization does not matter).
    Anything but a list of strings (a missing item, "garbage", 123) is invalid: None."""
    if not isinstance(xs, (list, tuple)) or not all(isinstance(x, str) for x in xs):
        return None
    return {" ".join(x.split()).lower() for x in xs}


def task1_scores(gold: list[str], pred: list) -> dict:
    if not gold:
        return {"macro_f1": 0.0, "accuracy": 0.0}
    g = [_norm_label(x) for x in gold]
    p = [_norm_label(x) for x in pred]
    return {
        "macro_f1": float(f1_score(g, p, labels=LABELS, average="macro", zero_division=0)),
        "accuracy": float(accuracy_score(g, p)),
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
    """A missing or invalid prediction is wrong, even when the gold list is empty."""
    gs = [_norm_names(x) or set() for x in gold]
    ps = [_norm_names(x) for x in pred]
    n = len(gs)
    if n == 0:
        return {"strict_accuracy": 0.0, "item_f1": 0.0}
    return {
        "strict_accuracy": sum(p is not None and g == p for g, p in zip(gs, ps)) / n,
        "item_f1": sum(item_f1(g, p) if p is not None else 0.0 for g, p in zip(gs, ps)) / n,
    }


class SubmissionError(ValueError):
    pass


def _safe_id(raw):
    """Hashable id representation; rejects booleans (True == 1 in Python) and unhashables."""
    if isinstance(raw, str) or (isinstance(raw, int) and not isinstance(raw, bool)):
        return raw
    return repr(raw)


def check_ids(gold_rows: list[dict], pred_rows: list[dict]) -> None:
    """Official rule: a file with unknown or duplicate ids is rejected."""
    ids = [_safe_id(r.get("id")) for r in pred_rows]
    counts = Counter(ids)
    dup = {i for i, c in counts.items() if c > 1}
    unknown = set(counts) - {_safe_id(r["id"]) for r in gold_rows}
    if dup or unknown:
        raise SubmissionError(f"duplicate ids: {sorted(dup, key=str)[:5]}; "
                              f"unknown ids: {sorted(unknown, key=str)[:5]}")


def evaluate(gold_rows: list[dict], pred_rows: list[dict], strict_ids: bool = True) -> dict:
    """Aligned by `id`. A missing item or an invalid answer counts as wrong; unknown or
    duplicate ids raise SubmissionError (as in the official evaluation)."""
    if strict_ids:
        check_ids(gold_rows, pred_rows)
    preds = {_safe_id(r.get("id")): r for r in pred_rows}
    missing = [r["id"] for r in gold_rows if _safe_id(r["id"]) not in preds]
    out = {"n": len(gold_rows), "missing": len(missing)}
    has_gold_t1 = any("binary" in r for r in gold_rows)
    has_gold_t2 = any("multi_label" in r for r in gold_rows)
    score_t1 = has_gold_t1 and (any("binary" in r for r in pred_rows) or not pred_rows)
    score_t2 = has_gold_t2 and (any("multi_label" in r for r in pred_rows) or not pred_rows)
    if score_t1:
        out["task1"] = task1_scores(
            [r["binary"] for r in gold_rows],
            [preds.get(_safe_id(r["id"]), {}).get("binary") for r in gold_rows],
        )
    if score_t2:
        out["task2"] = task2_scores(
            [r["multi_label"] for r in gold_rows],
            [preds.get(_safe_id(r["id"]), {}).get("multi_label") for r in gold_rows],
        )
    return out


def main():
    ap = argparse.ArgumentParser(description="PART evaluation")
    ap.add_argument("--gold", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--out", help="optional: write the scores to this JSON file")
    args = ap.parse_args()
    scores = evaluate(load_jsonl(args.gold), load_jsonl(args.pred))
    print(json.dumps(scores, indent=2))
    if args.out:
        Path(args.out).write_text(json.dumps(scores, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
