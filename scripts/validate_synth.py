"""Checks of the synthetic suite that do not need a GPU (run after make_synth.py and the audit).

1. Calibration: on the 100 untouched base graphs (`synth-plain-NNN`, official template) the
   parser + solver, which reproduce 100% of the official gold, must score 100% on both tasks
   with no flag. Otherwise our template is not the official one, and nothing else counts.
2. Twins: every varied puzzle has its plain twin, and both have the same graph (Task 2 gold
   equal up to the renaming).
3. Determinism: a fresh rebuild gives byte-identical files.
4. Difficulty next to the stress suite, axis by axis: witnesses, depth of the queried
   witness, P(yes). Printed, not asserted (the two suites build graphs differently).

    python scripts/validate_synth.py              # ends with "SYNTH VALID" or an AssertionError
"""
import argparse
import json
import re
import statistics
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.data import load_dev, load_jsonl
from argpart.pipeline import predict_row
from argpart.synth import SEED, make_suite, query_depth


def load(path: Path) -> list[dict]:
    return load_jsonl(path)


def describe(rows: list[dict]) -> str:
    if not rows:
        return "-"
    w = statistics.median(len(r["gold"]["witnesses"]) for r in rows)
    dp = statistics.median(query_depth(r) for r in rows)
    yes = sum(r["binary"] == "yes" for r in rows) / len(rows)
    return f"wit {w:5.0f}  depth {dp:4.0f}  P(yes) {yes:.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--synth", default=str(PROJECT_ROOT / "data" / "synth"))
    ap.add_argument("--stress", default=str(PROJECT_ROOT / "data" / "stress"))
    ap.add_argument("--n", type=int, default=100)
    args = ap.parse_args()
    synth = {f.stem: load(f) for f in sorted(Path(args.synth).glob("*.jsonl"))}
    plain = {r["id"]: r for r in synth["plain"]}

    # 1. calibration
    base = [r for r in synth["plain"] if re.fullmatch(r"synth-plain-\d{3}", r["id"])]
    ok1 = ok2 = flagged = 0
    for r in base:
        p = predict_row(r)
        ok1 += p.binary == r["binary"]
        ok2 += {x.lower() for x in p.multi_label} == {x.lower() for x in r["multi_label"]}
        flagged += bool(p.flags)
    print(f"1. calibration on {len(base)} base graphs: parser T1 {ok1}/{len(base)}, T2 {ok2}/{len(base)}, "
          f"flagged {flagged}")
    if not (ok1 == ok2 == len(base) and flagged == 0):
        raise ValueError("the plain template differs from the official one")

    # 2. twins
    n_pairs = same_t2 = same_t1 = 0
    for axis, rows in synth.items():
        if axis in ("plain", "huge"):
            continue
        for r in rows:
            t = plain[r["gold"]["twin"]]
            n_pairs += 1
            to_base = dict(zip((x.lower() for x in r["gold"]["witnesses"]), r["gold"]["base_names"]))
            mine = {to_base[x.lower()].lower() for x in r["multi_label"]}
            same_t2 += mine == {x.lower() for x in t["multi_label"]}
            same_t1 += r["binary"] == t["binary"]
    print(f"2. twins: {n_pairs} pairs, same Task 2 gold {same_t2}, same Task 1 gold {same_t1} "
          f"(Task 1 may differ only where the question asks about a witness)")
    if same_t2 != n_pairs:
        raise ValueError("a twin does not have the same graph")

    # 3. determinism
    fresh = make_suite(load_dev(), n=args.n, seed=SEED)
    for name, rows in fresh.items():
        if json.loads(json.dumps(rows, ensure_ascii=False)) != synth[name]:
            raise ValueError(f"{name}: a fresh rebuild differs from data/synth")
    print(f"3. determinism: a fresh rebuild equals the {len(fresh)} files on disk")

    # 4. difficulty next to the stress suite
    print("4. difficulty (median witnesses, median depth of the queried witness, P(yes))")
    for axis in synth:
        if axis == "plain":
            continue
        sp = Path(args.stress) / f"{axis}.jsonl"
        stress = load(sp) if sp.exists() else []
        print(f"   {axis:12s} stress: {describe(stress)}   |   synth: {describe(synth[axis])}")
    print(f"   {'plain':12s} {'':45s}   |   synth: {describe(synth['plain'])}")
    print("SYNTH VALID")


if __name__ == "__main__":
    main()
