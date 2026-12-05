"""Rule-based system: parser + grounded solver.

Writes predictions in the official format, the flags of every puzzle and, when gold
answers are available, the scores.

Usage:
    python scripts/run_parser_solver.py --data data/splits/dev.jsonl --out runs/parser_solver_dev
    python scripts/run_parser_solver.py --data data/raw/sample_test.jsonl --out runs/parser_solver_sample
"""
import argparse
import json
from collections import Counter
from pathlib import Path

from argpart.evaluate import evaluate, load_jsonl
from argpart.pipeline import predict_row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    rows = load_jsonl(args.data)
    preds = [predict_row(r) for r in rows]

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "predictions.jsonl", "w", encoding="utf-8") as f:
        for p in preds:
            f.write(json.dumps(p.to_submission(), ensure_ascii=False) + "\n")
    with open(out / "flags.jsonl", "w", encoding="utf-8") as f:
        for p in preds:
            if p.flags:
                f.write(json.dumps({"id": p.id, "flags": p.flags}) + "\n")

    flag_counts = Counter(fl for p in preds for fl in p.flags)
    summary = {"data": args.data, "n": len(preds),
               "n_flagged": sum(1 for p in preds if p.flags), "flags": dict(flag_counts)}
    if rows and "binary" in rows[0]:
        summary["scores"] = evaluate(rows, [p.to_submission() for p in preds])
    (out / "scores.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
