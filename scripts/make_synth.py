"""Build the graph-first synthetic suite (Roadmap A4c, `src/argpart/synth.py`). Deterministic (seed 29).

    python scripts/make_synth.py                  # -> data/synth/<axis>.jsonl + data/synth/plain.jsonl

Puzzle k of every axis copies the shape of dev puzzle k (the same dev puzzle stress puzzle k
is built from), so the two suites can be compared axis by axis. Each file is checked: every
witness occurs in the prompts, the gold answers equal the solver on the gold graph, and
every varied puzzle has its plain twin.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.data import load_dev
from argpart.solver import answer_multi_label
from argpart.synth import SEED, make_suite


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(PROJECT_ROOT / "data" / "synth"))
    ap.add_argument("--n", type=int, default=100)
    ap.add_argument("--seed", type=int, default=SEED)
    args = ap.parse_args()
    suite = make_suite(load_dev(), n=args.n, seed=args.seed)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    plain_ids = {r["id"] for r in suite["plain"]}
    for axis, rows in suite.items():
        for r in rows:
            g = r["gold"]
            text = (r["binary_prompt"] + r["multi_label_prompt"]).lower()
            if not all(w.lower() in text for w in g["witnesses"]):
                raise ValueError(f"{r['id']}: missing witness in prompt text")
            if r["multi_label"] != answer_multi_label(g["witnesses"], [tuple(a) for a in g["attacks"]]):
                raise ValueError(f"{r['id']}: multi_label disagrees with solver")
            if r["binary"] not in ("yes", "no"):
                raise ValueError(f"{r['id']}: invalid binary answer {r['binary']!r}")
            if axis not in ("plain", "huge") and g["twin"] not in plain_ids:
                raise ValueError(f"{r['id']}: missing plain twin {g['twin']!r}")
        with open(out / f"{axis}.jsonl", "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        n_w = [len(r["gold"]["witnesses"]) for r in rows]
        yes = sum(r["binary"] == "yes" for r in rows) / len(rows)
        cf = sum(r["gold"]["closed_form"] is not None for r in rows)
        kinds = Counter(x for r in rows for x in r["gold"]["flags"] + [r["gold"]["layout"]])
        print(f"{axis:11s} {len(rows):4d} puzzles, witnesses {min(n_w)}-{max(n_w)}, P(yes)={yes:.2f}, "
              f"closed form {cf}  {dict(kinds.most_common(8))}")


if __name__ == "__main__":
    main()
