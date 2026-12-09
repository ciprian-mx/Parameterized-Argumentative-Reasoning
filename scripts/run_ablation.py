"""Run all LLM extraction prompt strategies + Rewriter hypothesis across probes and 7 dev axes.

Strategies:
    baseline_2field   2-field JSON (speaker, attacks), original few-shot prompt
    few_shot          4-field JSON (speaker, verb, attacks, accusation_phrase), examples only
    rules             4-field JSON, explicit numbered rules only (0 examples)
    few_shot_rules    4-field JSON, explicit numbered rules + diverse few-shot examples
    rewriter          LLM rewrites each testimony into canonical form -> parser.py + solver

Usage:
    python scripts/run_ablation.py --model Qwen/Qwen3.5-4B --out runs/ablation/Qwen3.5-4B --cache ...
    python scripts/run_ablation.py --fake-engine --out runs/ablation/dry --n 5
"""
from __future__ import annotations

import argparse
import json
import re
import time
from collections import Counter, defaultdict
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.data import load_jsonl
from argpart.eval_suite import EVAL_AXES
from argpart.evaluate import _norm_names, evaluate, task1_scores, task2_scores
from argpart.llm_extract import (
    PROMPT_STYLES,
    build_messages,
    extract_rule_phrases,
    json_schema,
    parse_output,
)
from argpart.parser import IS_RE, QUOTED_TESTIMONY_RE, TESTIMONY_RE, TRUST_RE, normalize_ws
from argpart.rewriter import build_rewriter_messages, parse_rewriter_output, rewriter_schema
from argpart.system import predict
from argpart.verify import verify_predictions

ALL_STRATEGIES = ("baseline_2field", "few_shot", "rules", "few_shot_rules", "rewriter")


class FakeAblationEngine:
    """Deterministic local fake engine for dry runs and integration tests (no GPU)."""

    def __init__(self):
        self.vllm_version = "fake-0.0"
        self.max_tokens = 128
        self.seed = 0
        self.load_args = {}

    def generate(self, messages: list[list[dict]], schemas: list[dict]) -> list[str]:
        out = []
        for msgs, sch in zip(messages, schemas):
            content = msgs[-1]["content"]
            if "Testimony: " not in content:
                # Stage-2 fallback: pick candidate 0
                out.append(json.dumps({"line": 0}))
                continue
            line = content.split("Testimony: ", 1)[1].strip()
            props = sch.get("properties", {})

            if "rewritten" in props:
                canon = "lying"
                if "Canonical phrase: " in content:
                    canon = content.split("Canonical phrase: ", 1)[1].split("\n", 1)[0].strip()
                out.append(json.dumps({"rewritten": self._fake_rewrite(line, canon)}))
            else:
                sp, verb, tgt, phr = self._fake_extract(line)
                if "verb" in props:
                    out.append(json.dumps({"speaker": sp, "verb": verb, "attacks": tgt, "accusation_phrase": phr}))
                else:
                    out.append(json.dumps({"speaker": sp, "attacks": tgt}))
        return out

    @staticmethod
    def _fake_extract(line: str) -> tuple[str, str, str | None, str | None]:
        m_std = TESTIMONY_RE.match(line)
        m_quo = QUOTED_TESTIMONY_RE.match(line)
        m_tr = TRUST_RE.match(line)
        if m_tr:
            return m_tr.group("witness"), "says", None, None
        m = m_std or m_quo
        if m:
            sp, stmt = m.group("witness"), normalize_ws(m.group("statement"))
            if "not " in stmt.lower() or "denies" in line.lower():
                return sp, "says", None, None
            ism = IS_RE.match(stmt)
            if ism and ism.group("target").lower() not in {"the", "water", "hydrogen", "one", "ice"}:
                return sp, "says", ism.group("target"), ism.group("rest").rstrip(".")
            return sp, "says", None, None
        words = line.split()
        return (words[1] if len(words) > 1 else words[0]), "says", None, None

    def _fake_rewrite(self, line: str, canon: str) -> str:
        sp, _, tgt, _ = self._fake_extract(line)
        if tgt:
            return f"Witness {sp} says that {tgt} is {canon}"
        m = TESTIMONY_RE.match(line) or QUOTED_TESTIMONY_RE.match(line)
        if m:
            return f"Witness {m.group('witness')} says that {normalize_ws(m.group('statement'))}"
        return line


def _norm_edge(e) -> tuple[str, str]:
    return (" ".join(str(e[0]).split()).lower(), " ".join(str(e[1]).split()).lower())


def evaluate_probes(strategy: str, probes: list[dict], engine) -> dict:
    """Evaluate one strategy on all hard probes (speaker, attacks, verb, phrase)."""
    if not probes:
        return {}
    t0 = time.time()
    if strategy == "rewriter":
        msgs = [
            build_rewriter_messages(
                p["rule"],
                (extract_rule_phrases(p["rule"]) or ["lying"])[0],
                p["testimony"],
                few_shot=True,
            )
            for p in probes
        ]
        outs = engine.generate(msgs, [rewriter_schema()] * len(probes))
        sp_ok = att_ok = verb_ok = phr_ok = both_ok = 0
        failures = []
        for p, raw in zip(probes, outs):
            rule_phrases = extract_rule_phrases(p["rule"]) or ["lying"]
            valid_phrases = {x.lower() for x in rule_phrases}
            rw, fl = parse_rewriter_output(raw, rule_phrases)
            pred_sp = pred_att = None
            if rw:
                m = TESTIMONY_RE.match(rw)
                if m:
                    pred_sp = m.group("witness")
                    ism = IS_RE.match(m.group("statement").strip())
                    if ism and ism.group("rest").strip().lower() in valid_phrases:
                        pred_att = ism.group("target")
            s_match = (pred_sp or "").lower() == (p["speaker"] or "").lower()
            a_match = (pred_att or "").lower() == (p["attacks"] or "").lower()
            sp_ok += int(s_match)
            att_ok += int(a_match)
            both_ok += int(s_match and a_match)
            if not (s_match and a_match):
                failures.append({"id": p["id"], "category": p["category"], "testimony": p["testimony"],
                                 "rewritten": rw, "pred": [pred_sp, pred_att],
                                 "gold": [p["speaker"], p["attacks"]], "flags": fl})
        n = len(probes)
        return {
            "n": n,
            "accuracy": both_ok / n,
            "speaker_acc": sp_ok / n,
            "attacks_acc": att_ok / n,
            "verb_acc": None,
            "phrase_acc": None,
            "ms_per_line": round(1000 * (time.time() - t0) / n, 2),
            "failures": failures,
        }

    msgs = [build_messages(p["rule"], None, p["testimony"], few_shot=(strategy != "rules"), prompt_style=strategy)
            for p in probes]
    outs = engine.generate(msgs, [json_schema(strategy)] * len(probes))
    sp_ok = att_ok = verb_ok = phr_ok = both_ok = 0
    by_cat = defaultdict(list)
    failures = []
    for p, raw in zip(probes, outs):
        res = parse_output(raw, None, p["testimony"])
        s_match = (res.speaker or "").lower() == (p["speaker"] or "").lower()
        a_match = (res.attacks or "").lower() == (p["attacks"] or "").lower()
        v_match = (res.verb or "").lower() == (p.get("verb") or "").lower()
        ph_match = (res.accusation_phrase or "").lower() == (p.get("accusation_phrase") or "").lower()
        sp_ok += int(s_match)
        att_ok += int(a_match)
        verb_ok += int(v_match)
        phr_ok += int(ph_match)
        ok = s_match and a_match
        both_ok += int(ok)
        by_cat[p["category"]].append(ok)
        if not ok:
            failures.append({
                "id": p["id"], "category": p["category"], "testimony": p["testimony"],
                "pred": [res.speaker, res.verb, res.attacks, res.accusation_phrase],
                "gold": [p["speaker"], p.get("verb"), p["attacks"], p.get("accusation_phrase")],
                "flags": res.flags,
            })
    n = len(probes)
    is_4f = strategy != "baseline_2field"
    return {
        "n": n,
        "accuracy": both_ok / n,
        "speaker_acc": sp_ok / n,
        "attacks_acc": att_ok / n,
        "verb_acc": (verb_ok / n) if is_4f else None,
        "phrase_acc": (phr_ok / n) if is_4f else None,
        "by_category": {c: f"{sum(v)}/{len(v)}" for c, v in sorted(by_cat.items())},
        "ms_per_line": round(1000 * (time.time() - t0) / n, 2),
        "failures": failures,
    }


def score_axis(strategy: str, axis: str, rows: list[dict], preds, seconds: float) -> tuple[dict, list[dict]]:
    sc = evaluate(rows, [p.to_submission() for p in preds])
    tp = n_pred = n_gold = perfect = 0
    total_lines = sum(len(r["gold"]["lines_multi"]) for r in rows) if rows and "gold" in rows[0] else len(rows)

    rw_parse_fails = rw_name_drift = rw_fact_drift = 0
    pure_bins, gold_bins = [], []
    strict_preds_b, strict_preds_m, strict_gold_b, strict_gold_m = [], [], [], []
    strict_perfect = 0
    has_strict = bool(rows and "gold" in rows[0] and "strict_attacks" in rows[0]["gold"])
    errors = []

    for r, p in zip(rows, preds):
        g = r["gold"]
        g_w = {" ".join(w.split()).lower() for w in g["witnesses"]}
        g_e = {_norm_edge(e) for e in g["attacks"]}
        p_w = {" ".join(w.split()).lower() for w in (p.graph or {}).get("witnesses", [])}
        p_e = {_norm_edge(e) for e in (p.graph or {}).get("attacks", [])}
        tp += len(g_e & p_e)
        n_pred += len(p_e)
        n_gold += len(g_e)
        is_perf = (g_w == p_w and g_e == p_e)
        perfect += int(is_perf)

        t1_ok = p.binary.lower() == r["binary"].lower()
        t2_ok = _norm_names(p.multi_label) == _norm_names(r["multi_label"])
        if not (t1_ok and t2_ok and is_perf):
            errors.append({
                "id": r["id"], "t1_ok": t1_ok, "t2_ok": t2_ok, "graph_ok": is_perf,
                "pred_binary": p.binary, "gold_binary": r["binary"],
                "missing_witnesses": sorted(g_w - p_w)[:10],
                "extra_witnesses": sorted(p_w - g_w)[:10],
                "missed_edges": [list(e) for e in sorted(g_e - p_e)][:10],
                "extra_edges": [list(e) for e in sorted(p_e - g_e)][:10],
                "flags": p.flags,
                "rewriter_stats": (p.graph or {}).get("rewriter_stats"),
            })

        if has_strict and p.graph and "strict_binary" in p.graph:
            strict_preds_b.append(p.graph["strict_binary"])
            strict_preds_m.append(p.graph["strict_multi_label"])
            strict_gold_b.append(g["strict_binary"])
            strict_gold_m.append(g["strict_multi_label"])
            s_ge = {_norm_edge(e) for e in g["strict_attacks"]}
            s_pe = {_norm_edge(e) for e in p.graph["strict_attacks"]}
            strict_perfect += int(g_w == p_w and s_ge == s_pe)

        if rs := (p.graph or {}).get("rewriter_stats"):
            rw_parse_fails += int(rs.get("parse_failures", 0))
            rw_name_drift += int(rs.get("name_drift", 0))
            rw_fact_drift += int(rs.get("fact_drift", False))
            pure_bins.append(rs.get("pure_parser_binary") or "no")
            gold_bins.append(r["binary"])

    prec = tp / n_pred if n_pred else 1.0
    rec = tp / n_gold if n_gold else 1.0
    edge_f1 = 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0
    ver = verify_predictions(rows, preds, max_disagreements=25)

    rec_out = {
        "strategy": strategy,
        "axis": axis,
        "n": len(rows),
        "lines": total_lines,
        "task1": sc["task1"],
        "task2": sc["task2"],
        "perfect_graphs": perfect / max(1, len(rows)),
        "edge_precision": prec,
        "edge_recall": rec,
        "edge_f1": edge_f1,
        "ms_per_line": round(1000 * seconds / max(1, total_lines), 2),
        "seconds": round(seconds, 1),
        "flags": dict(Counter(f for p in preds for f in p.flags)),
        "regex_verification": {k: v for k, v in ver.items() if k != "disagreements"},
    }
    if strict_preds_b:
        rec_out["strict_listed"] = {
            "task1": task1_scores(strict_gold_b, strict_preds_b),
            "task2": task2_scores(strict_gold_m, strict_preds_m),
            "perfect_graphs": strict_perfect / len(rows),
        }
    if strategy == "rewriter":
        rec_out["rewriter"] = {
            "parse_failures": rw_parse_fails,
            "name_drift": rw_name_drift,
            "fact_drift_puzzles": rw_fact_drift,
            "pure_parser_task1": task1_scores(gold_bins, pure_bins) if gold_bins else None,
        }
    return rec_out, errors


def format_markdown(summary: dict) -> str:
    lines = ["# LLM Prompt & Rewriter Ablation Summary", ""]
    if summary.get("probes"):
        lines += ["## Hard Probes", "",
                  "| Strategy | Acc | Speaker | Attacks | Verb | Phrase | ms/line |",
                  "|---|---:|---:|---:|---:|---:|---:|"]
        for s, pr in summary["probes"].items():
            v = f"{pr['verb_acc']:.3f}" if pr.get("verb_acc") is not None else "-"
            ph = f"{pr['phrase_acc']:.3f}" if pr.get("phrase_acc") is not None else "-"
            lines.append(f"| {s} | {pr['accuracy']:.3f} | {pr['speaker_acc']:.3f} | "
                         f"{pr['attacks_acc']:.3f} | {v} | {ph} | {pr['ms_per_line']:.1f} |")
        lines.append("")

    lines += ["## Validation Suite (7 Test-Relevant Dev Axes)", "",
              "| Strategy | Axis | T1 macro-F1 | T2 strict | Perfect graphs | Edge F1 | Regex T2 agree | ms/line |",
              "|---|---|---:|---:|---:|---:|---:|---:|"]
    for s, axes in summary["results"].items():
        for ax, r in axes.items():
            agree = r["regex_verification"]["task2_exact_agreement"]
            lines.append(
                f"| {s} | {ax} | {r['task1']['macro_f1']:.3f} | {r['task2']['strict_accuracy']:.3f} | "
                f"{r['perfect_graphs']:.3f} | {r['edge_f1']:.4f} | {agree:.3f} | {r['ms_per_line']:.1f} |"
            )
    lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="Qwen/Qwen3.5-4B")
    ap.add_argument("--data-dir", default=str(PROJECT_ROOT / "data" / "eval_suite"))
    ap.add_argument("--axes", nargs="*", default=list(EVAL_AXES))
    ap.add_argument("--probes", default=str(PROJECT_ROOT / "configs" / "probes" / "hard_testimonies.jsonl"))
    ap.add_argument("--strategies", nargs="+", choices=ALL_STRATEGIES, default=list(ALL_STRATEGIES))
    ap.add_argument("--out", required=True)
    ap.add_argument("--cache", default="")
    ap.add_argument("--n", type=int, default=0)
    ap.add_argument("--max-tokens", type=int, default=128)
    ap.add_argument("--max-num-seqs", type=int, default=128)
    ap.add_argument("--max-model-len", type=int, default=4096)
    ap.add_argument("--no-probes", action="store_true")
    ap.add_argument("--fake-engine", action="store_true")
    args = ap.parse_args()

    out_root = Path(args.out)
    out_root.mkdir(parents=True, exist_ok=True)
    data_dir = Path(args.data_dir)

    if args.fake_engine:
        engine = FakeAblationEngine()
        meta = {"model": "fake", "vllm": engine.vllm_version, "max_tokens": args.max_tokens}
    else:
        from argpart.engine import CachedEngine, VLLMEngine, cache_model_id, param_count
        vllm_engine = VLLMEngine(
            args.model, max_model_len=args.max_model_len,
            max_tokens=args.max_tokens, max_num_seqs=args.max_num_seqs,
        )
        engine = vllm_engine
        if args.cache:
            engine = CachedEngine(
                vllm_engine, args.cache,
                cache_model_id(args.model, vllm_engine.vllm_version, vllm_engine.max_tokens, vllm_engine.seed),
                verbose=True,
            )
        meta = {"model": args.model, "total_params": param_count(args.model),
                "vllm": vllm_engine.vllm_version, "max_tokens": args.max_tokens}

    probes = [] if args.no_probes else load_jsonl(args.probes)
    summary: dict = {"meta": meta, "probes": {}, "results": {}}

    for strat in args.strategies:
        print(f"\n=== STRATEGY: {strat} ===", flush=True)
        if probes:
            pr = evaluate_probes(strat, probes, engine)
            summary["probes"][strat] = pr
            print(f"  probes: acc={pr['accuracy']:.3f} sp={pr['speaker_acc']:.3f} att={pr['attacks_acc']:.3f}",
                  flush=True)

        summary["results"][strat] = {}
        for ax in args.axes:
            p_path = data_dir / f"{ax}.jsonl"
            if not p_path.exists():
                raise FileNotFoundError(f"Missing eval suite axis: {p_path} (run scripts/make_eval_suite.py first)")
            rows = load_jsonl(p_path)
            if args.n:
                rows = rows[:args.n]
            t0 = time.time()
            if strat == "rewriter":
                preds = predict(rows, mode="rewriter", engine=engine, few_shot=True)
            else:
                preds = predict(rows, mode="llm", engine=engine, few_shot=(strat != "rules"),
                                align=True, prompt_style=strat)
            elapsed = time.time() - t0
            sc, errs = score_axis(strat, ax, rows, preds, elapsed)
            summary["results"][strat][ax] = sc

            ax_dir = out_root / strat / ax
            ax_dir.mkdir(parents=True, exist_ok=True)
            with open(ax_dir / "predictions.jsonl", "w", encoding="utf-8") as f:
                f.writelines(json.dumps(p.to_submission(), ensure_ascii=False) + "\n" for p in preds)
            with open(ax_dir / "details.jsonl", "w", encoding="utf-8") as f:
                f.writelines(json.dumps({"id": p.id, "route": p.route, "flags": p.flags, "graph": p.graph},
                                        ensure_ascii=False) + "\n" for p in preds)
            with open(ax_dir / "errors.jsonl", "w", encoding="utf-8") as f:
                f.writelines(json.dumps(e, ensure_ascii=False) + "\n" for e in errs)
            (ax_dir / "scores.json").write_text(json.dumps(sc, indent=2), encoding="utf-8")
            print(f"  {ax:17s} T1={sc['task1']['macro_f1']:.3f}  T2={sc['task2']['strict_accuracy']:.3f}  "
                  f"perf={sc['perfect_graphs']:.3f}  edgeF1={sc['edge_f1']:.4f}", flush=True)

    (out_root / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    md = format_markdown(summary)
    (out_root / "summary.md").write_text(md, encoding="utf-8")
    print("\n" + md)


if __name__ == "__main__":
    main()
