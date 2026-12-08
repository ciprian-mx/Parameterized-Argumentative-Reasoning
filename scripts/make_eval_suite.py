"""Build the 7-axis dev-derived validation suite (data/eval_suite/<axis>.jsonl).

    python scripts/make_eval_suite.py                 # 50 puzzles per axis (350 total)
    python scripts/make_eval_suite.py --n 10          # fast pilot
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.data import load_dev
from argpart.eval_suite import EVAL_AXES, SEED, make_axis


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dev", default=str(PROJECT_ROOT / "data" / "splits" / "dev.jsonl"))
    ap.add_argument("--out", default=str(PROJECT_ROOT / "data" / "eval_suite"))
    ap.add_argument("--axes", nargs="*", default=list(EVAL_AXES))
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--seed", type=int, default=SEED)
    args = ap.parse_args()

    dev = load_dev(args.dev)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for axis in args.axes:
        rows = make_axis(axis, dev, n=args.n, seed=args.seed)
        with open(out / f"{axis}.jsonl", "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        n_w = [len(r["gold"]["witnesses"]) for r in rows]
        n_l = [len(r["gold"]["lines_multi"]) for r in rows]
        yes = sum(r["binary"] == "yes" for r in rows) / max(1, len(rows))
        print(f"{axis:17s} {len(rows):3d} puzzles | witnesses {min(n_w):3d}-{max(n_w):3d} | "
              f"lines {min(n_l):3d}-{max(n_l):3d} | P(yes)={yes:.2f}")


if __name__ == "__main__":
    main()
