"""Run the full system (llm / parser / rewriter) on one or more data sets.

Writes, for every set and mode, <out>/<set>/<mode>/:
    predictions.jsonl   official submission format (id, binary, multi_label)
    details.jsonl       route, flags and extracted graph, per puzzle
    scores.json         when the set has gold answers
    verification.json   when --verify is passed (LLM/rewriter vs reference regex parser)

`--mode all` runs both `llm` and `parser`.
"""
from __future__ import annotations

import argparse
import json
import time
from collections import Counter
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.data import load_dev, load_jsonl
from argpart.evaluate import evaluate
from argpart.llm_extract import PROMPT_STYLES
from argpart.system import MODES, predict
from argpart.verify import check_test3_consistency, verify_predictions


def write_mode(out_dir: Path, rows: list[dict], preds, meta: dict) -> dict | None:
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "predictions.jsonl", "w", encoding="utf-8") as f:
        f.writelines(json.dumps(p.to_submission(), ensure_ascii=False) + "\n" for p in preds)
    with open(out_dir / "details.jsonl", "w", encoding="utf-8") as f:
        f.writelines(json.dumps({"id": p.id, "route": p.route, "flags": p.flags, "graph": p.graph},
                               ensure_ascii=False) + "\n" for p in preds)
    if not rows or not ({"binary", "multi_label"} & set(rows[0])):
        return None
    scores = {**meta, "n": len(rows),
              "routes": dict(Counter(p.route for p in preds)),
              "flags": dict(Counter(f for p in preds for f in p.flags)),
              "scores": evaluate(rows, [p.to_submission() for p in preds])}
    (out_dir / "scores.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
    return scores


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=MODES + ("all",), default="llm")
    ap.add_argument("--model", default="Qwen/Qwen3.5-4B")
    ap.add_argument("--data", nargs="+", default=[f"dev={PROJECT_ROOT / 'data/splits/dev.jsonl'}"],
                    help="name=path pairs")
    ap.add_argument("--out", required=True)
    ap.add_argument("--n", type=int, default=0, help="first n puzzles of each set (0 = all)")
    ap.add_argument("--no-few-shot", action="store_true")
    ap.add_argument("--prompt-style", choices=PROMPT_STYLES, default="few_shot_rules")
    ap.add_argument("--strict-rule-phrases", action="store_true")
    ap.add_argument("--max-tokens", type=int, default=0,
                    help="0 = auto (64 for baseline_2field, 128 for 4-field/rewriter)")
    ap.add_argument("--max-num-seqs", type=int, default=128, help="lower it if vLLM runs out of cache blocks")
    ap.add_argument("--no-align", action="store_true", help="disable name alignment (D13)")
    ap.add_argument("--verify", action="store_true", help="verify LLM/rewriter against regex parser")
    ap.add_argument("--cache", default="", help="JSONL cache of model answers (e.g. Drive path)")
    args = ap.parse_args()

    max_tokens = args.max_tokens or (
        64 if args.mode == "llm" and args.prompt_style == "baseline_2field" else 128
    )
    engine, meta = None, {
        "mode": args.mode,
        "few_shot": not args.no_few_shot,
        "align": not args.no_align,
        "prompt_style": args.prompt_style,
        "strict_rule_phrases": args.strict_rule_phrases,
        "max_tokens": max_tokens,
    }
    if args.mode != "parser":
        from argpart.engine import CachedEngine, VLLMEngine, cache_model_id, param_count
        t0 = time.time()
        vllm_engine = VLLMEngine(args.model, max_tokens=max_tokens, max_num_seqs=args.max_num_seqs)
        engine = vllm_engine
        if args.cache:
            engine = CachedEngine(vllm_engine, args.cache,
                                  cache_model_id(args.model, vllm_engine.vllm_version,
                                                 vllm_engine.max_tokens, vllm_engine.seed),
                                  verbose=True)
        meta |= {"model": args.model, "total_params": param_count(args.model),
                 "vllm": vllm_engine.vllm_version, "cache": args.cache or None,
                 "load_args": {k: str(v) for k, v in vllm_engine.load_args.items()},
                 "load_seconds": round(time.time() - t0, 1)}

    summary = []
    for item in args.data:
        name, path = item.split("=", 1) if "=" in item else (Path(item).stem, item)
        rows = load_dev(path) if Path(path).as_posix().endswith("splits/dev.jsonl") else load_jsonl(path)
        rows = rows[: args.n] if args.n else rows
        if not rows:
            print(f"{name}: no puzzles, skipped", flush=True)
            continue
        print(f"{name}: {len(rows)} puzzles ...", flush=True)
        modes = ("llm", "parser") if args.mode == "all" else (args.mode,)
        preds = {}
        t0 = time.time()
        for mode in modes:
            preds[mode] = predict(
                rows, mode, engine=engine, few_shot=not args.no_few_shot,
                align=not args.no_align, prompt_style=args.prompt_style,
                strict_rule_phrases=args.strict_rule_phrases,
            )
        seconds = round(time.time() - t0, 1)
        for mode in modes:
            mode_dir = Path(args.out) / name / mode
            s = write_mode(mode_dir, rows, preds[mode],
                           {**meta, "mode": mode, "run_mode": args.mode, "set": name, "data": path,
                            "seconds_all_modes": seconds})
            if args.verify and mode != "parser":
                ver = verify_predictions(rows, preds[mode])
                if any(str(r.get("id", "")).startswith("part-test3-") for r in rows):
                    ver["test3_consistency"] = check_test3_consistency(rows, preds[mode])
                (mode_dir / "verification.json").write_text(json.dumps(ver, indent=2), encoding="utf-8")
            if s:
                sc = s["scores"]
                t1 = f"{sc['task1']['macro_f1']:.3f}" if "task1" in sc else "n/a"
                t2 = f"{sc['task2']['strict_accuracy']:.3f}" if "task2" in sc else "n/a"
                summary.append(f"{name:10s} {mode:8s} T1 macro-F1 {t1}  T2 strict {t2}  routes {s['routes']}")
                print(summary[-1], flush=True)
    print("\n".join(summary))


if __name__ == "__main__":
    main()
