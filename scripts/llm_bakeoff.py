"""Evaluate the per-testimony LLM extractor (A4) with vLLM. The model is loaded once.

For every data set it writes <out>/<set>/{raw.jsonl, errors.jsonl, scores.json}
(or directly <out>/ when there is a single set). On the official data the reference
graph comes from the parser (100% correct on the training distribution); on the OOD
sets (data/ood/*.jsonl) it is stored in `gold`. The hand-written hard testimonies
(configs/probes/) are scored with the first set.

    # bake-off: 30 dev puzzles + probes, one model per process
    python scripts/llm_bakeoff.py --model Qwen/Qwen3.5-4B --out runs/bakeoff/Qwen3.5-4B
    # full evaluation: several sets, one model load
    python scripts/llm_bakeoff.py --model Qwen/Qwen3.5-4B --n-dev 1000 --out runs/llm/Qwen3.5-4B \\
        --data dev=data/splits/dev.jsonl steging=data/ood/steging.jsonl ...
"""
from __future__ import annotations

import argparse
import json
import time
from collections import Counter, defaultdict
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.data import load_dev, load_jsonl
from argpart.engine import VLLMEngine, param_count
from argpart.evaluate import task1_scores, task2_scores
from argpart.llm_extract import assemble, build_messages, gold_lines, json_schema, parse_output, segment
from argpart.parser import parse_prompt
from argpart.solver import answer_binary, answer_multi_label
from argpart.system import MAX_LISTED_WITNESSES


def subset(rows: list[dict], n: int) -> list[dict]:
    rows = sorted(rows, key=lambda r: r["id"])
    if n >= len(rows):
        return rows
    step = len(rows) / n
    return [rows[int(i * step)] for i in range(n)]


def prf(tp: int, n_pred: int, n_gold: int) -> dict:
    p = tp / n_pred if n_pred else 1.0
    r = tp / n_gold if n_gold else 1.0
    return {"precision": p, "recall": r, "f1": 2 * p * r / (p + r) if p + r else 0.0}


def build_requests(puzzles: list[dict], probes: list[dict], few_shot: bool) -> list[dict]:
    reqs = []
    for row in puzzles:
        prompt = row["multi_label_prompt"]
        if "gold" in row:   # OOD sets: exact graph stored with the puzzle
            witnesses = row["gold"]["witnesses"]
            gold = [tuple(x) for x in row["gold"]["lines_multi"]]
        else:               # official data: the parser graph is the reference
            witnesses, gold = gold_lines(prompt)
        seg = segment(prompt)
        if len(seg.testimonies) != len(gold):
            raise ValueError(f"{row['id']}: segmented {len(seg.testimonies)} testimonies != {len(gold)} gold lines")
        listed = witnesses if len(witnesses) <= MAX_LISTED_WITNESSES else None
        for i, (line, g) in enumerate(zip(seg.testimonies, gold)):
            reqs.append(dict(kind="dev", key=(row["id"], i), witnesses=witnesses, testimony=line,
                             messages=build_messages(seg.rule, listed, line, few_shot), gold=g))
    for p in probes:
        reqs.append(dict(kind="probe", key=p["id"], witnesses=p["witnesses"], testimony=p["testimony"],
                         messages=build_messages(p["rule"], p["witnesses"], p["testimony"], few_shot),
                         gold=(p["speaker"], p["attacks"]), category=p["category"]))
    return reqs


def score_set(name: str, path: str, puzzles: list[dict], reqs: list[dict], outs: list[str], out_dir: Path,
              seconds: float, meta: dict) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    by_puzzle = defaultdict(list)
    probe_ok, probe_cat = [], defaultdict(list)
    line_ok, flags = [], Counter()
    with open(out_dir / "raw.jsonl", "w", encoding="utf-8") as raw_f, \
         open(out_dir / "errors.jsonl", "w", encoding="utf-8") as err_f:
        for r, o in zip(reqs, outs):
            text = o
            res = parse_output(text, r["witnesses"], None if meta.get("align") is False else r["testimony"])
            flags.update(res.flags)
            pred = (res.speaker, res.attacks)
            ok = pred == tuple(r["gold"])
            rec = {"kind": r["kind"], "key": r["key"], "testimony": r["testimony"], "output": text,
                   "pred": pred, "gold": r["gold"], "ok": ok, "flags": res.flags}
            raw_f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if not ok:
                err_f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if r["kind"] == "probe":
                probe_ok.append(ok)
                probe_cat[r["category"]].append(ok)
            else:
                line_ok.append(ok)
                by_puzzle[r["key"][0]].append(res)

    tp = n_pred = n_gold = perfect = 0
    pred_bin, pred_multi, gold_bin, gold_multi = [], [], [], []
    for row in puzzles:
        if "gold" in row:
            g_witnesses = row["gold"]["witnesses"]
            g_attacks = [tuple(a) for a in row["gold"]["attacks"]]
            queried = row["gold"]["queried"]
        else:
            gpz = parse_prompt(row["multi_label_prompt"])
            g_witnesses, g_attacks = gpz.witnesses, gpz.attacks
            q = parse_prompt(row["binary_prompt"]).queried  # query mapping: parser
            queried = q[0] if q else None
        attacks, _ = assemble(by_puzzle[row["id"]], g_witnesses)
        gold_edges, pred_edges = set(g_attacks), set(attacks)
        tp += len(gold_edges & pred_edges)
        n_pred += len(pred_edges)
        n_gold += len(gold_edges)
        perfect += gold_edges == pred_edges
        pred_multi.append(answer_multi_label(g_witnesses, attacks))
        pred_bin.append(answer_binary(g_witnesses, attacks, queried) if queried else "no")
        gold_bin.append(row["binary"])
        gold_multi.append(row["multi_label"])

    n_lines = len(line_ok)
    scores = {
        **meta,
        "set": name,
        "data": path,
        "probes": None if not probe_ok else {
            "accuracy": sum(probe_ok) / len(probe_ok),
            "by_category": {c: f"{sum(v)}/{len(v)}" for c, v in sorted(probe_cat.items())}},
        "dev": {"puzzles": len(puzzles), "testimonies": n_lines,
                "testimony_accuracy": sum(line_ok) / n_lines if n_lines else 0.0,
                "edges": prf(tp, n_pred, n_gold),
                "perfect_graphs": perfect / len(puzzles) if puzzles else 0.0,
                "task1": task1_scores(gold_bin, pred_bin),
                "task2": task2_scores(gold_multi, pred_multi)},
        "flags": dict(flags),
        "seconds": {"generate": round(seconds, 1),
                    "per_testimony_ms": round(1000 * seconds / max(len(reqs), 1), 2)},
    }
    (out_dir / "scores.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
    return scores


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--data", nargs="+", default=[str(PROJECT_ROOT / "data" / "splits" / "dev.jsonl")],
                    help="paths, or name=path pairs; several sets -> one subfolder per set")
    ap.add_argument("--n-dev", type=int, default=30, help="puzzles per set (evenly spaced by id)")
    ap.add_argument("--probes", default=str(PROJECT_ROOT / "configs" / "probes" / "hard_testimonies.jsonl"))
    ap.add_argument("--max-model-len", type=int, default=4096)
    ap.add_argument("--max-tokens", type=int, default=64)
    ap.add_argument("--no-few-shot", action="store_true")
    ap.add_argument("--max-num-seqs", type=int, default=128, help="lower it if vLLM runs out of cache blocks")
    ap.add_argument("--no-probes", action="store_true")
    ap.add_argument("--no-align", action="store_true", help="disable name alignment (reproduces the Nov 30 runs)")
    args = ap.parse_args()
    few_shot = not args.no_few_shot

    sets = []
    for item in args.data:
        name, path = item.split("=", 1) if "=" in item else (Path(item).stem, item)
        sets.append((name, path))
    single = len(sets) == 1

    t0 = time.time()
    engine = VLLMEngine(args.model, max_model_len=args.max_model_len, max_tokens=args.max_tokens,
                        max_num_seqs=args.max_num_seqs)
    meta = {"model": args.model, "total_params": param_count(args.model),
            "vllm": engine.vllm_version,
            "load_args": {k: str(v) for k, v in engine.load_args.items()}, "few_shot": few_shot,
            "align": not args.no_align,
            "load_seconds": round(time.time() - t0, 1)}

    summary = []
    for k, (name, path) in enumerate(sets):
        rows = load_dev(path) if Path(path).as_posix().endswith("splits/dev.jsonl") else load_jsonl(path)
        puzzles = subset(rows, args.n_dev)
        probes = [] if (args.no_probes or k > 0) else load_jsonl(args.probes)
        reqs = build_requests(puzzles, probes, few_shot)
        print(f"[{name}] {len(puzzles)} puzzles, {len(reqs)} requests")
        t0 = time.time()
        outs = engine.generate([r["messages"] for r in reqs], [json_schema() for r in reqs])
        out_dir = Path(args.out) if single else Path(args.out) / name
        s = score_set(name, path, puzzles, reqs, outs, out_dir, time.time() - t0, meta)
        d = s["dev"]
        summary.append(f"{name:10s} perfect graphs {d['perfect_graphs']:.3f}  edge F1 {d['edges']['f1']:.4f}  "
                       f"T1 F1 {d['task1']['macro_f1']:.3f}  T2 strict {d['task2']['strict_accuracy']:.3f}")
        print(summary[-1])
    print("\n".join(summary))


if __name__ == "__main__":
    main()
