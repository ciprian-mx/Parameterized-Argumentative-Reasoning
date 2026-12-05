"""Audit the gold answers of the stress suite, independently of the code that made them.

Three checks on every puzzle, plus a human-readable review file:

1. Second solver. The grounded extension recomputed as the least fixed point of the
   characteristic function F(S) = {a | every attacker of a is attacked by S}, iterated
   from the empty set (Dung 1995) — a different algorithm from `solver.py` (labelling
   until a fixed point). Gold Task 2 and Task 1 answers must match it.
2. Text vs graph. Every gold attack (a, t) needs a sentence spoken by a that names t
   (a self-attack: a's name twice) and uses the rule's attack phrase (or a typo of it,
   or says that t lied). Every sentence that names another witness, or its own speaker
   twice, without being a gold attack must be a known non-attack form (denial, question,
   conditional, retracted belief); anything else is reported as UNEXPLAINED. Every
   witness speaks, every speaker is a witness, and is named in its own sentence (or the
   sentence starts with a pronoun). The question asks about the gold statement (witness).
3. Rendering. Both prompts show every sentence in the recorded display order, and a
   pronoun sentence ("He also says that ...") comes right after a sentence by the same
   speaker (otherwise a reader would give the attack to someone else).
Exit code 1 if any puzzle has a problem.

    python scripts/audit_stress.py                 # all files in data/stress/
    python scripts/audit_stress.py --review data/stress/REVIEW.md   # + 2 smallest puzzles per axis
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from argpart import PROJECT_ROOT

from argpart.audit import NON_ATTACK, audit_row, grounded_by_characteristic_function, mentions


def review(rows_by_axis: dict, path: Path, suite: str = "Stress suite") -> None:
    out = [f"# {suite}: puzzles to check by hand", "",
           "The 2 smallest puzzles of every axis. Each sentence carries its gold label;",
           "IN = believed by the grounded solver. Read the sentence, decide yourself, compare.", ""]
    for axis, rows in rows_by_axis.items():
        for r in sorted(rows, key=lambda x: len(x["gold"]["utterances"]))[:2]:
            g = r["gold"]
            ext = grounded_by_characteristic_function(g["witnesses"], [tuple(a) for a in g["attacks"]])
            targets = {}
            for a, t in g["attacks"]:
                targets.setdefault(a, []).append(t)
            out.append(f"## {axis} · `{r['id']}` (layout: {g['layout']}; {', '.join(g['flags']) or '-'})")
            out.append("")
            out.append("| # | Sentence | Speaker | Gold label |")
            out.append("|---|---|---|---|")
            for i, (s, u) in enumerate(g["utterances"], 1):
                if s is None:
                    lab = "not a testimony"
                elif NON_ATTACK.search(" ".join(u.split())):
                    lab = "no attack (denial / question / retracted)"
                else:
                    ts = [t for t in targets.get(s, []) if mentions(t, u) and t != s] + \
                         ([s] if (s, s) in {tuple(a) for a in g["attacks"]} and mentions(s, u) >= 2 else [])
                    lab = "attacks " + ", ".join(ts) if ts else "no attack"
                out.append(f"| {i} | {u.replace('|', '/')} | {s or '—'} | {lab} |")
            q = r["binary_prompt"].split("\n")
            question = next((x for x in q if "question" in x.lower() and "?" in x), q[-1])
            who = g["query_witness"] or ", ".join(g["stmt_speakers"])
            out.append("")
            out.append(f"- **IN (Task 2 gold):** {', '.join(sorted(ext)) or '(nobody)'}")
            out.append(f"- **Task 1:** {question.strip()} → about **{who}** → gold **{r['binary']}**")
            out.append("")
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(PROJECT_ROOT / "data" / "stress"))
    ap.add_argument("--review", default="")
    args = ap.parse_args()
    by_axis, total = {}, Counter()
    for f in sorted(Path(args.dir).glob("*.jsonl")):
        rows = [json.loads(line) for line in open(f, encoding="utf-8")]
        by_axis[f.stem] = rows
        kinds, examples = Counter(), []
        for r in rows:
            for p in audit_row(r):
                kinds[p.split(" ")[0]] += 1
                if len(examples) < 2:
                    examples.append(f"{r['id']}: {p}")
        total.update(kinds)
        print(f"{f.stem:12s} {len(rows):4d} puzzles  {'OK' if not kinds else dict(kinds)}")
        for e in examples:
            print("     ", e)
    print("TOTAL problems:", dict(total) or 0)
    if args.review:
        review(by_axis, Path(args.review), "Synthetic suite" if Path(args.dir).name == "synth" else "Stress suite")
        print("review file:", args.review)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
