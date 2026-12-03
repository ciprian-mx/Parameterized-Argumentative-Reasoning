"""Validate one or more submission files against the test inputs.

    python scripts/validate_submission.py --test data/raw/test.jsonl submissions/team_1.jsonl ...

Exit code 1 if any file has an error (the official evaluation would reject it).
"""
import argparse
import sys

from argpart.data import load_jsonl
from argpart.submission import validate


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", required=True, help="the test inputs (JSONL with id + prompts)")
    ap.add_argument("files", nargs="+")
    args = ap.parse_args()
    rows = load_jsonl(args.test)
    bad = False
    for f in args.files:
        rep = validate(f, rows)
        print(f"{'OK ' if rep.ok else 'BAD'} {f}: {len(rep.errors)} errors, {len(rep.warnings)} warnings")
        for e in rep.errors[:20]:
            print("   error:", e)
        for w in rep.warnings[:10]:
            print("   warning:", w)
        bad |= not rep.ok
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
