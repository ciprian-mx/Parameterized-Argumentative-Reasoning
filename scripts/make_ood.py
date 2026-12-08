"""Build the fixed OOD dev sets (A5) from the dev split. Deterministic (seed 13).

    python scripts/make_ood.py                  # all axes -> data/ood/<axis>.jsonl
    python scripts/make_ood.py --axes steging names

Every file is checked: the gold lines must align with the testimonies found by
`segment`, and the gold answers must equal the solver on the gold graph.
"""
import argparse
import json
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.data import load_dev
from argpart.llm_extract import segment
from argpart.ood import AXES, make_axis


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dev", default=str(PROJECT_ROOT / "data" / "splits" / "dev.jsonl"))
    ap.add_argument("--out", default=str(PROJECT_ROOT / "data" / "ood"))
    ap.add_argument("--axes", nargs="*", default=list(AXES))
    ap.add_argument("--n", type=int, default=200)
    args = ap.parse_args()

    dev = load_dev(args.dev)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for axis in args.axes:
        rows = make_axis(axis, dev, n=args.n)
        for r in rows:
            for key, gl in (("binary_prompt", "lines_binary"), ("multi_label_prompt", "lines_multi")):
                n_seg = len(segment(r[key]).testimonies)
                if n_seg != len(r["gold"][gl]):
                    raise ValueError(f"{r['id']} {key}: segmented {n_seg} != gold {len(r['gold'][gl])}")
        with open(out / f"{axis}.jsonl", "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        n_w = [len(r["gold"]["witnesses"]) for r in rows]
        yes = sum(r["binary"] == "yes" for r in rows) / len(rows)
        print(f"{axis:9s} {len(rows)} puzzles, witnesses {min(n_w)}-{max(n_w)}, P(yes)={yes:.2f}")


if __name__ == "__main__":
    main()
