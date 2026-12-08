"""Fixed train/dev split, stratified by graph shape and query-depth bucket.

The dev ids are written to configs/splits/ (tracked by git), so the split stays
identical on every machine; the JSONL files go to data/splits/ (not tracked).

Usage:
    python scripts/make_splits.py                       # 300 dev puzzles, seed 13
    python scripts/make_splits.py --check               # recreate the files from the saved ids
"""
import argparse
import json
import random
from collections import defaultdict
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.evaluate import load_jsonl
from argpart.metadata import graph_metadata
from argpart.parser import parse_prompt

DEPTH_BUCKETS = [(1, 4), (5, 9), (10, 19), (20, 29), (30, 99)]


def stratum(row: dict) -> str:
    pz = parse_prompt(row["binary_prompt"])
    meta = graph_metadata(pz.witnesses, pz.attacks, pz.queried[0] if pz.queried else None)
    depth = meta.get("query_depth") or 0
    bucket = next((f"{lo}-{hi}" for lo, hi in DEPTH_BUCKETS if lo <= depth <= hi), "100+") if depth else "0"
    return f"{meta.get('shape') or 'unknown'}|{bucket}|{row['binary']}"


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(PROJECT_ROOT / "data" / "raw" / "train.jsonl"))
    ap.add_argument("--dev-size", type=int, default=300)
    ap.add_argument("--seed", type=int, default=13)
    ap.add_argument("--ids-dir", default=str(PROJECT_ROOT / "configs" / "splits"))
    ap.add_argument("--out-dir", default=str(PROJECT_ROOT / "data" / "splits"))
    ap.add_argument("--check", action="store_true", help="rebuild the files from the saved dev ids")
    args = ap.parse_args()

    rows = load_jsonl(args.data)
    ids_file = Path(args.ids_dir) / "dev_ids.txt"

    if args.check:
        dev_ids = set(ids_file.read_text(encoding="utf-8").split())
    else:
        if ids_file.exists():
            raise SystemExit(f"{ids_file} already exists; the split is fixed. Use --check to rebuild the files.")
        groups = defaultdict(list)
        for r in rows:
            groups[stratum(r)].append(r["id"])
        rng = random.Random(args.seed)
        frac = args.dev_size / len(rows)
        dev_ids = set()
        for key in sorted(groups):
            ids = sorted(groups[key])
            rng.shuffle(ids)
            dev_ids.update(ids[:round(len(ids) * frac)])
        ids_file.parent.mkdir(parents=True, exist_ok=True)
        ids_file.write_text("\n".join(sorted(dev_ids)) + "\n", encoding="utf-8")

    dev = [r for r in rows if r["id"] in dev_ids]
    train = [r for r in rows if r["id"] not in dev_ids]
    write_jsonl(Path(args.out_dir) / "dev.jsonl", dev)
    write_jsonl(Path(args.out_dir) / "train.jsonl", train)

    yes = lambda rs: sum(r["binary"] == "yes" for r in rs) / len(rs)
    print(f"train: {len(train)} (P(yes)={yes(train):.3f})  dev: {len(dev)} (P(yes)={yes(dev):.3f})")
    print(f"dev ids: {ids_file}")


if __name__ == "__main__":
    main()
