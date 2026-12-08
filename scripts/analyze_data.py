"""Exploratory analysis of the PART data.

Outputs (in --out):
    report.md          summary of everything below
    puzzles.csv        one row per puzzle: parsing results, graph metadata, gold answers, solver check
    attack_phrases.csv attack phrases declared in the rules and used in testimonies
    facts.csv          non-attack statements (distractors and queried facts)
    mismatches.jsonl   puzzles where parser + solver disagree with the gold answers

Usage:
    python scripts/analyze_data.py --data data/raw/train.jsonl --out runs/data_analysis
    python scripts/analyze_data.py --data data/raw/sample_test.jsonl --out runs/data_analysis_sample
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

import pandas as pd

from argpart import PROJECT_ROOT
from argpart.evaluate import load_jsonl
from argpart.metadata import graph_metadata
from argpart.parser import normalize_ws, parse_prompt
from argpart.solver import answer_binary, answer_multi_label


def first_line_templates(prompt: str) -> tuple[str, str]:
    flat = normalize_ws(prompt)
    head = flat.split("Now consider")[0]
    tail = flat.split("Final question")[-1] if "Final question" in flat else ""
    return head, "Final question" + tail


def analyze_row(r: dict) -> tuple[dict, dict, dict]:
    pb = parse_prompt(r["binary_prompt"])
    pm = parse_prompt(r["multi_label_prompt"])
    queried = pb.queried[0] if len(pb.queried) == 1 else None
    meta = graph_metadata(pb.witnesses, pb.attacks, queried)

    pred_bin = answer_binary(pb.witnesses, pb.attacks, queried) if queried else None
    pred_multi = answer_multi_label(pm.witnesses, pm.attacks)
    has_gold = "binary" in r

    order_b = pb.witnesses
    order_m = pm.witnesses
    attacker_after_target = sum(order_b.index(a) > order_b.index(t) for a, t in pb.attacks)

    row = {
        "id": r["id"],
        "attack_phrase": pb.attack_phrase,
        "phrase_same_in_both_prompts": pb.attack_phrase == pm.attack_phrase,
        "n_unparsed_lines": len(pb.unparsed_lines) + len(pm.unparsed_lines),
        "n_other_is": len(pb.other_is),
        "n_facts": len(pb.facts),
        "n_queried_matches": len(pb.queried),
        "queried_is_attacker": bool(queried) and any(a == queried for a, _ in pb.attacks),
        "same_witness_set": set(order_b) == set(order_m),
        "same_order": order_b == order_m,
        "frac_attacker_after_target": attacker_after_target / len(pb.attacks) if pb.attacks else None,
        "len_binary_chars": len(r["binary_prompt"]),
        "len_multi_chars": len(r["multi_label_prompt"]),
        **meta,
    }
    if has_gold:
        gold_set = set(r["multi_label"])
        row.update({
            "gold_binary": r["binary"],
            "gold_n_believed": len(gold_set),
            "frac_believed": len(gold_set) / max(1, len(pm.witnesses)),
            "gold_names_not_in_prompt": len(gold_set - set(pm.witnesses)),
            "solver_binary": pred_bin,
            "solver_binary_ok": pred_bin == r["binary"],
            "solver_multi_ok": set(pred_multi) == gold_set,
        })
    extras = {
        "phrases_rule": [pb.attack_phrase],
        "phrases_used": [rest for _, _, rest in pb.other_is],
        "facts": [(w, s, w == queried) for w, s in pb.facts.items()],
        "templates": first_line_templates(r["binary_prompt"]) + first_line_templates(r["multi_label_prompt"]),
        "names": pb.witnesses,
    }
    mismatch = None
    if has_gold and not (row["solver_binary_ok"] and row["solver_multi_ok"]):
        mismatch = {"id": r["id"], "gold_binary": r["binary"], "solver_binary": pred_bin,
                    "gold_multi": sorted(gold_set), "solver_multi": sorted(pred_multi),
                    "queried": pb.queried, "attacks": pb.attacks, "other_is": pb.other_is,
                    "unparsed": pb.unparsed_lines, "binary_prompt": r["binary_prompt"]}
    return row, extras, mismatch


def md_counts(series: pd.Series, top: int = 20) -> str:
    vc = series.value_counts(dropna=False).head(top)
    return "\n".join(f"| {k} | {v} |" for k, v in vc.items())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(PROJECT_ROOT / "data" / "raw" / "train.jsonl"))
    ap.add_argument("--out", default=str(PROJECT_ROOT / "runs" / "data_analysis"))
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    rows = load_jsonl(args.data)
    records, mismatches = [], []
    rule_phr, used_phr, names = Counter(), Counter(), Counter()
    head_t, tail_t = Counter(), Counter()
    fact_rows = []
    for r in rows:
        row, ex, mm = analyze_row(r)
        records.append(row)
        if mm:
            mismatches.append(mm)
        rule_phr.update(p for p in ex["phrases_rule"] if p)
        used_phr.update(ex["phrases_used"])
        names.update(ex["names"])
        hb, tb, hm, tm = ex["templates"]
        head_t.update([hb, hm])
        tail_t.update([re.sub(r"can we believe that .+?\?", "can we believe that <S>?", tb), tm])
        fact_rows += [{"id": r["id"], "witness": w, "statement": s, "is_queried": q} for w, s, q in ex["facts"]]

    df = pd.DataFrame(records)
    df.to_csv(out / "puzzles.csv", index=False)
    pd.DataFrame(fact_rows).to_csv(out / "facts.csv", index=False)
    pd.DataFrame(
        [{"phrase": p, "source": "rule", "count": c} for p, c in rule_phr.most_common()]
        + [{"phrase": p, "source": "testimony_other", "count": c} for p, c in used_phr.most_common()]
    ).to_csv(out / "attack_phrases.csv", index=False)
    with open(out / "mismatches.jsonl", "w", encoding="utf-8") as f:
        for m in mismatches:
            f.write(json.dumps(m, ensure_ascii=False) + "\n")

    facts_df = pd.DataFrame(fact_rows)
    gold = "gold_binary" in df
    num_cols = ["n_witnesses", "n_attacks", "n_facts", "n_isolated", "max_in_degree",
                "max_out_degree", "max_depth", "query_depth", "query_in_degree",
                "query_component_size", "n_outside_query_component",
                "len_binary_chars", "len_multi_chars"] + (["gold_n_believed", "frac_believed"] if gold else [])
    # shifted test sets: the parser may find no question (query_* = None) -> still a report
    num_cols = [c for c in num_cols if c in df]
    df[num_cols] = df[num_cols].apply(pd.to_numeric, errors="coerce")

    lines = [f"# Data analysis: `{args.data}`", "", f"Puzzles: **{len(df)}**", ""]
    lines += ["## Parsing", "",
              f"- puzzles with unparsed lines: {(df.n_unparsed_lines > 0).sum()}",
              f"- puzzles where the rule phrase was not found: {df.attack_phrase.isna().sum()}",
              f"- same attack phrase in binary and multi-label prompt: {df.phrase_same_in_both_prompts.mean():.3f}",
              f"- testimonies '<Witness> is ...' with a phrase different from the rule: {int(df.n_other_is.sum())}",
              f"- queried statement matched by exactly one witness: {(df.n_queried_matches == 1).mean():.3f}",
              f"- queried witness is itself an attacker: {df.queried_is_attacker.mean():.3f}",
              f"- same witness set in both prompts: {df.same_witness_set.mean():.3f}",
              f"- same testimony order in both prompts: {df.same_order.mean():.3f}",
              f"- mean fraction of attacks listed after their target: {df.frac_attacker_after_target.mean():.3f}",
              ""]
    if gold:
        lines += ["## Parser + solver vs gold", "",
                  f"- Task 1 agreement: {df.solver_binary_ok.mean():.4f}",
                  f"- Task 2 agreement (exact set): {df.solver_multi_ok.mean():.4f}",
                  f"- gold names missing from the prompt: {int(df.gold_names_not_in_prompt.sum())}",
                  f"- mismatches written to `mismatches.jsonl`: {len(mismatches)}", "",
                  "## Labels", "", "| binary | count |", "|---|---|", md_counts(df.gold_binary), "",
                  "### P(yes) by query depth", "", "| depth | P(yes) | n |", "|---|---|---|"]
        for d, g in df.groupby("query_depth"):
            lines.append(f"| {d} | {(g.gold_binary == 'yes').mean():.3f} | {len(g)} |")
        lines += ["", "### P(yes) by shape", "", "| shape | P(yes) | n |", "|---|---|---|"]
        for s, g in df.groupby("shape"):
            lines.append(f"| {s} | {(g.gold_binary == 'yes').mean():.3f} | {len(g)} |")
        lines.append("")
    lines += ["## Graph statistics", "", "```\n" + df[num_cols].describe().round(2).T.to_string() + "\n```", "",
              "### Shape of the queried component", "", "| shape | count |", "|---|---|", md_counts(df["shape"]), "",
              "### Query depth", "", "| depth | count |", "|---|---|", md_counts(df.query_depth.sort_values(), 40), "",
              f"- graphs with a cycle: {int(df.has_cycle.sum())}",
              f"- max out-degree observed: {int(df.max_out_degree.max()) if df.max_out_degree.notna().any() else 0}",
              f"- puzzles where the parser found the queried witness: {int(df.query_depth.notna().sum())}", "",
              "## Attack phrases", "",
              f"- distinct phrases declared in rules: **{len(rule_phr)}**", "",
              "| phrase | puzzles |", "|---|---|"]
    lines += [f"| {p} | {c} |" for p, c in rule_phr.most_common()]
    if used_phr:
        lines += ["", "Other '<Witness> is ...' phrases found in testimonies:", "", "| phrase | count |", "|---|---|"]
        lines += [f"| {p} | {c} |" for p, c in used_phr.most_common(40)]
    lines += ["", "## Facts (non-attack statements)", "",
              f"- distinct fact statements: {facts_df.statement.nunique() if len(facts_df) else 0}",
              f"- facts per puzzle (mean): {df.n_facts.mean():.2f}",
              f"- queried facts: {int(facts_df.is_queried.sum()) if len(facts_df) else 0}", "",
              "Most frequent facts:", "", "| statement | count |", "|---|---|"]
    if len(facts_df):
        lines += [f"| {s} | {c} |" for s, c in facts_df.statement.value_counts().head(25).items()]
    lines += ["", "## Names", "",
              f"- distinct witness names: {len(names)}",
              f"- names containing non-letters: {sorted(n for n in names if not n.isalpha())[:30]}", "",
              "## Prompt templates", "", "Rule / header variants (attack phrase masked):", ""]
    masked = Counter()
    for t, c in head_t.items():
        masked[re.sub(r"that (they|he|she|it) (are|is) .+?$", r"that \1 \2 <PHRASE>", t)] += c
    lines += [f"- ({c}) `{t}`" for t, c in masked.most_common(10)]
    lines += ["", "Question / ending variants:", ""]
    lines += [f"- ({c}) `{t[:200]}`" for t, c in tail_t.most_common(10)]

    (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:40]))
    print(f"\n... full report: {out / 'report.md'}")


if __name__ == "__main__":
    main()
