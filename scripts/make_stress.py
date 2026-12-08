"""Build the stress suite (Roadmap A4b, stage 1) from the dev split. Deterministic (seed 17).

    python scripts/make_stress.py                 # all axes -> data/stress/<axis>.jsonl
    python scripts/make_stress.py --axes nonce coref

Each file is checked: every witness occurs in the prompts, the gold answers equal the
solver on the gold graph, and the binary answer is "yes" or "no".
"""
import argparse
import json
from collections import Counter
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.data import load_dev
from argpart.solver import answer_multi_label
from argpart.stress import AXES, make_axis


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(PROJECT_ROOT / "data" / "stress"))
    ap.add_argument("--axes", nargs="*", default=list(AXES))
    ap.add_argument("--n", type=int, default=100)
    args = ap.parse_args()
    dev = load_dev()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for axis in args.axes:
        rows = make_axis(axis, dev, n=args.n)
        for r in rows:
            g = r["gold"]
            text = (r["binary_prompt"] + r["multi_label_prompt"]).lower()
            if not all(w.lower() in text for w in g["witnesses"]):
                raise ValueError(f"{r['id']}: missing witness in prompt text")
            if r["multi_label"] != answer_multi_label(g["witnesses"], [tuple(a) for a in g["attacks"]]):
                raise ValueError(f"{r['id']}: multi_label disagrees with solver")
            if r["binary"] not in ("yes", "no"):
                raise ValueError(f"{r['id']}: invalid binary answer {r['binary']!r}")
        with open(out / f"{axis}.jsonl", "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        n_w = [len(r["gold"]["witnesses"]) for r in rows]
        yes = sum(r["binary"] == "yes" for r in rows) / len(rows)
        kinds = Counter(x for r in rows for x in r["gold"]["flags"] + [r["gold"]["layout"]])
        print(f"{axis:11s} {len(rows):3d} puzzles, witnesses {min(n_w)}-{max(n_w)}, P(yes)={yes:.2f}  {dict(kinds)}")


if __name__ == "__main__":
    main()
