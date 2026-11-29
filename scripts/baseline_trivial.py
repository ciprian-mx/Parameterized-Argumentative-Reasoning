"""Baseline-urile triviale: Task 1 = mereu "yes"; Task 2 = toți martorii din text.

Rulare (din rădăcina repo-ului):
    python scripts/baseline_trivial.py --data data/raw/train.jsonl --out runs/baseline_trivial
"""
import argparse
import json
import re
from pathlib import Path

from argpart.evaluate import evaluate, load_jsonl

# Prima variantă de extragere a numelor; o rafinezi în parserul din A3,
# după ce vezi în date cum sunt scrise exact numele.
WITNESS_RE = re.compile(r"Witness ([A-Z][\w'\-]*) says")


def witnesses(prompt: str) -> list[str]:
    return list(dict.fromkeys(WITNESS_RE.findall(prompt)))  # unice, în ordinea apariției


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/raw/train.jsonl")
    ap.add_argument("--out", default="runs/baseline_trivial")
    args = ap.parse_args()

    rows = load_jsonl(args.data)
    preds = [{"id": r["id"], "binary": "yes", "multi_label": witnesses(r["multi_label_prompt"])}
             for r in rows]

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "predictions.jsonl", "w", encoding="utf-8") as f:
        for p in preds:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")

    empty = sum(1 for p in preds if not p["multi_label"])
    print(f"{len(preds)} predicții; {empty} puzzle-uri fără niciun martor găsit de regex")
    if "binary" in rows[0]:
        scores = evaluate(rows, preds)
        (out / "scores.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
        print(json.dumps(scores, indent=2))


if __name__ == "__main__":
    main()
