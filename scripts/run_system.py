"""Run the full system (parser / llm / hybrid) on one or more data sets.

Writes, for every set and mode, <out>/<set>/<mode>/:
    predictions.jsonl   official submission format (id, binary, multi_label)
    details.jsonl       route, flags and (LLM route) the extracted graph, per puzzle
    scores.json         when the set has gold answers
`--mode all` runs the LLM once over every puzzle and derives the hybrid answers from
it and the parser, so the three modes cost a single LLM pass.

    # end-to-end evaluation on dev + OOD sets (Colab, GPU)
    python scripts/run_system.py --mode all --model Qwen/Qwen3.5-4B --out runs/system/Qwen3.5-4B \
        --data dev=data/splits/dev.jsonl steging=data/ood/steging.jsonl ...
    # parser only, no GPU
    python scripts/run_system.py --mode parser --out runs/system/parser --data dev=data/splits/dev.jsonl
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
from argpart.system import MODES, combine_hybrid, predict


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
    ap.add_argument("--mode", choices=MODES + ("all",), default="hybrid")
    ap.add_argument("--model", default="Qwen/Qwen3.5-4B")
    ap.add_argument("--data", nargs="+", default=[f"dev={PROJECT_ROOT / 'data/splits/dev.jsonl'}"],
                    help="name=path pairs")
    ap.add_argument("--out", required=True)
    ap.add_argument("--n", type=int, default=0, help="first n puzzles of each set (0 = all)")
    ap.add_argument("--no-few-shot", action="store_true")
    ap.add_argument("--max-num-seqs", type=int, default=128, help="lower it if vLLM runs out of cache blocks")
    ap.add_argument("--no-align", action="store_true", help="disable name alignment (D13)")
    ap.add_argument("--cache", default="", help="JSONL cache of model answers (on Colab: a Google Drive path), "
                                                  "so an interrupted run resumes")
    args = ap.parse_args()

    engine, meta = None, {"mode": args.mode, "few_shot": not args.no_few_shot, "align": not args.no_align}
    if args.mode != "parser":
        from argpart.engine import CachedEngine, VLLMEngine, cache_model_id, param_count
        t0 = time.time()
        vllm_engine = VLLMEngine(args.model, max_num_seqs=args.max_num_seqs)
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
        modes = ("parser", "llm", "hybrid") if args.mode == "all" else (args.mode,)
        preds = {}
        t0 = time.time()
        if "parser" in modes or ("hybrid" in modes and "llm" in modes):
            preds["parser"] = predict(rows, "parser")
        if "llm" in modes:
            preds["llm"] = predict(rows, "llm", engine, few_shot=not args.no_few_shot, align=not args.no_align)
        if "hybrid" in modes:
            preds["hybrid"] = (combine_hybrid(preds["parser"], preds["llm"]) if "llm" in preds
                               else predict(rows, "hybrid", engine, few_shot=not args.no_few_shot,
                                            align=not args.no_align))
        seconds = round(time.time() - t0, 1)
        for mode in modes:
            s = write_mode(Path(args.out) / name / mode, rows, preds[mode],
                           {**meta, "mode": mode, "run_mode": args.mode, "set": name, "data": path,
                            "seconds_all_modes": seconds})
            if s:
                sc = s["scores"]
                t1 = f"{sc['task1']['macro_f1']:.3f}" if "task1" in sc else "n/a"
                t2 = f"{sc['task2']['strict_accuracy']:.3f}" if "task2" in sc else "n/a"
                summary.append(f"{name:10s} {mode:7s} T1 macro-F1 {t1}  T2 strict {t2}  routes {s['routes']}")
                print(summary[-1], flush=True)
    print("\n".join(summary))


if __name__ == "__main__":
    main()
