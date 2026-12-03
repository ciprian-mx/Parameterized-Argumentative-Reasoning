"""Audit the gold answers of the stress suite, independently of the code that made them.

Three checks on every puzzle, plus a human-readable review file:

1. Second solver. The grounded extension recomputed as the least fixed point of the
   characteristic function F(S) = {a | every attacker of a is attacked by S}, iterated
   from the empty set (Dung 1995) — a different algorithm from `solver.py` (labelling
   until a fixed point). Gold Task 2 and Task 1 answers must match it.
2. Text vs graph. Every gold attack (a, t) needs a sentence spoken by a that names t
   (a self-attack: a's name twice). Every sentence that names another witness without
   being a gold attack must be a known non-attack form (denial, question, conditional,
   retracted belief); anything else is reported as UNEXPLAINED. Every witness speaks.
   Every speaker is named in its own sentence (or the sentence starts with a pronoun).
3. Rendering. Every sentence occurs in both prompts.

    python scripts/audit_stress.py                 # all files in data/stress/
    python scripts/audit_stress.py --review data/stress/REVIEW.md   # + 2 smallest puzzles per axis
"""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

from argpart import PROJECT_ROOT

NON_ATTACK = re.compile(r"denies that|not true that|false that|rejects the claim|asks whether|\bif\b|"
                        r"used to think|wonders whether|would be surprised", re.I)
PRONOUN_START = re.compile(r"^(she|he|they|the same witness) also", re.I)


def grounded_by_characteristic_function(args: list[str], attacks: list[tuple[str, str]]) -> set[str]:
    attackers = {a: set() for a in args}
    for x, y in attacks:
        attackers[y].add(x)
    s: set[str] = set()
    while True:
        attacked_by_s = {y for x, y in attacks if x in s}
        nxt = {a for a in args if attackers[a] <= attacked_by_s}
        if nxt == s:
            return s
        s = nxt


def mentions(name: str, text: str) -> int:
    return len(re.findall(rf"(?<![\w-]){re.escape(name.lower())}(?![\w-])", text.lower()))


def name_counter(names: list[str]):
    """Counts of every witness name in a sentence, with one regex (longest names first)."""
    pat = re.compile(r"(?<![\w-])(" + "|".join(sorted((re.escape(n.lower()) for n in names), key=len, reverse=True))
                     + r")(?![\w-])")
    canon = {n.lower(): n for n in names}
    return lambda text: Counter(canon[m] for m in pat.findall(text.lower()))


def audit_row(r: dict) -> list[str]:
    g = r["gold"]
    w, att = g["witnesses"], [tuple(a) for a in g["attacks"]]
    utts = g["utterances"]
    problems = []
    # 1. second solver
    ext = grounded_by_characteristic_function(w, att)
    if {x.lower() for x in ext} != {x.lower() for x in r["multi_label"]}:
        problems.append("SOLVER_T2")
    if g["query_witness"]:
        b = "yes" if g["query_witness"] in ext else "no"
    else:
        b = "yes" if any(s in ext for s in g["stmt_speakers"]) else "no"
    if b != r["binary"]:
        problems.append("SOLVER_T1")
    # 2. text vs graph
    count = name_counter(w)
    named = [(sp, u, count(u)) for sp, u in utts]
    edges = set(att)
    for a, t in att:
        if not any(sp == a and c[t] >= (2 if a == t else 1) for sp, u, c in named):
            problems.append(f"EDGE_WITHOUT_TEXT {a}->{t}")
    for sp, u, c in named:
        if sp is None:
            if c:
                problems.append("NOISE_NAMES_A_WITNESS")
            continue
        if not c[sp] and not PRONOUN_START.match(u):
            problems.append(f"SPEAKER_NOT_IN_SENTENCE {sp}")
        for x in c:
            if x != sp and (sp, x) not in edges and not NON_ATTACK.search(" ".join(u.split())):
                problems.append(f"UNEXPLAINED {sp} mentions {x}: {u[:80]}")
    if set(w) - {sp for sp, _ in utts}:
        problems.append("SILENT_WITNESS")
    # 3. rendering
    flat = {k: " ".join(r[k].split()).lower() for k in ("binary_prompt", "multi_label_prompt")}
    for _, u in utts:
        for key in ("binary_prompt", "multi_label_prompt"):
            if " ".join(u.split()).lower() not in flat[key]:
                problems.append(f"NOT_RENDERED in {key}: {u[:60]}")
                break
    return problems


def review(rows_by_axis: dict, path: Path) -> None:
    out = ["# Stress suite: puzzles to check by hand", "",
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
            seen = set()
            for i, (s, u) in enumerate(g["utterances"], 1):
                if s is None:
                    lab = "not a testimony"
                else:
                    ts = [t for t in targets.get(s, []) if mentions(t, u) and t != s] + \
                         ([s] if (s, s) in {tuple(a) for a in g["attacks"]} and mentions(s, u) >= 2 else [])
                    lab = "attacks " + ", ".join(ts) if ts and s not in seen | {None} or ts else "no attack"
                    seen.add(s)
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
        review(by_axis, Path(args.review))
        print("review file:", args.review)


if __name__ == "__main__":
    main()
