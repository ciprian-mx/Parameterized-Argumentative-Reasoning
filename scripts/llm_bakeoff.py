"""Model bake-off for the LLM extractor (A4): one model per call.

Runs the per-testimony extractor (src/argpart/llm_extract.py) with vLLM on
  1. a fixed subset of the dev set (graphs from the parser = reference), and
  2. the hand-written hard testimonies in configs/probes/hard_testimonies.jsonl,
and writes raw outputs, errors and scores. Run each model in its own process, so the
GPU memory is released between models:

    python scripts/llm_bakeoff.py --model Qwen/Qwen3.5-4B --out runs/bakeoff/Qwen3.5-4B
    python scripts/llm_bakeoff.py --model Qwen/Qwen3-4B-Instruct-2507 --out runs/bakeoff/Qwen3-4B-Instruct-2507

If data/splits/dev.jsonl is missing (e.g. on Colab, where data/ is not in git), the dev
set is rebuilt from Hugging Face (michiel/argpart) and configs/splits/dev_ids.txt.
"""
from __future__ import annotations

import argparse
import json
import time
from collections import Counter, defaultdict
from pathlib import Path

from argpart.evaluate import load_jsonl, task1_scores, task2_scores
from argpart.llm_extract import (assemble, build_messages, gold_lines, json_schema,
                                 parse_output, segment)
from argpart.parser import parse_prompt
from argpart.solver import answer_binary, answer_multi_label


def load_dev(path: str) -> list[dict]:
    p = Path(path)
    if p.exists():
        return load_jsonl(p)
    from datasets import load_dataset
    ids = set(Path("configs/splits/dev_ids.txt").read_text().split())
    rows = [dict(r) for r in load_dataset("michiel/argpart", split="train") if r["id"] in ids]
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return rows


def subset(rows: list[dict], n: int) -> list[dict]:
    rows = sorted(rows, key=lambda r: r["id"])
    if n >= len(rows):
        return rows
    step = len(rows) / n
    return [rows[int(i * step)] for i in range(n)]


def param_count(model: str):
    try:
        from huggingface_hub import get_safetensors_metadata
        return sum(get_safetensors_metadata(model).parameter_count.values())
    except Exception as e:  # noqa: BLE001
        print("could not read the parameter count:", e)
        return None


def load_llm(model: str, max_model_len: int):
    from vllm import LLM
    base = dict(model=model, dtype="auto", max_model_len=max_model_len,
                gpu_memory_utilization=0.85, enable_prefix_caching=True, seed=0)
    # Multimodal checkpoints (Qwen3.5): skip the vision encoder if this vLLM supports it.
    for extra in (dict(language_model_only=True), dict(limit_mm_per_prompt={"image": 0, "video": 0}), {}):
        try:
            return LLM(**base, **extra), extra
        except (TypeError, ValueError) as e:
            print(f"LLM({extra}) failed: {e}")
    raise RuntimeError("could not load the model")


def sampling_params(schema: dict, max_tokens: int):
    from vllm import SamplingParams
    try:  # newer vLLM
        from vllm.sampling_params import StructuredOutputsParams
        return SamplingParams(temperature=0.0, max_tokens=max_tokens,
                              structured_outputs=StructuredOutputsParams(json=schema))
    except ImportError:  # older vLLM
        from vllm.sampling_params import GuidedDecodingParams
        return SamplingParams(temperature=0.0, max_tokens=max_tokens,
                              guided_decoding=GuidedDecodingParams(json=schema))


def prf(tp: int, n_pred: int, n_gold: int) -> dict:
    p = tp / n_pred if n_pred else 1.0
    r = tp / n_gold if n_gold else 1.0
    return {"precision": p, "recall": r, "f1": 2 * p * r / (p + r) if p + r else 0.0}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--data", default="data/splits/dev.jsonl")
    ap.add_argument("--n-dev", type=int, default=30)
    ap.add_argument("--probes", default="configs/probes/hard_testimonies.jsonl")
    ap.add_argument("--max-model-len", type=int, default=4096)
    ap.add_argument("--max-tokens", type=int, default=64)
    ap.add_argument("--no-few-shot", action="store_true")
    args = ap.parse_args()
    few_shot = not args.no_few_shot

    # ---- requests
    reqs = []  # dicts: kind, key, witnesses, messages, gold
    puzzles = subset(load_dev(args.data), args.n_dev)
    for row in puzzles:
        prompt = row["multi_label_prompt"]
        witnesses, gold = gold_lines(prompt)
        seg = segment(prompt)
        for i, (line, g) in enumerate(zip(seg.testimonies, gold)):
            reqs.append(dict(kind="dev", key=(row["id"], i), witnesses=witnesses, testimony=line,
                             messages=build_messages(seg.rule, witnesses, line, few_shot), gold=g))
    probes = load_jsonl(args.probes)
    for p in probes:
        reqs.append(dict(kind="probe", key=p["id"], witnesses=p["witnesses"], testimony=p["testimony"],
                         messages=build_messages(p["rule"], p["witnesses"], p["testimony"], few_shot),
                         gold=(p["speaker"], p["attacks"]), category=p["category"]))
    print(f"{len(puzzles)} dev puzzles, {sum(r['kind'] == 'dev' for r in reqs)} dev testimonies, "
          f"{len(probes)} probes")

    # ---- model
    t0 = time.time()
    llm, load_args = load_llm(args.model, args.max_model_len)
    t_load = time.time() - t0
    sps = [sampling_params(json_schema(r["witnesses"]), args.max_tokens) for r in reqs]
    t0 = time.time()
    outs = llm.chat([r["messages"] for r in reqs], sampling_params=sps, use_tqdm=True,
                    chat_template_kwargs={"enable_thinking": False})
    t_gen = time.time() - t0

    # ---- scoring
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_f = open(out_dir / "raw.jsonl", "w", encoding="utf-8")
    err_f = open(out_dir / "errors.jsonl", "w", encoding="utf-8")
    by_puzzle = defaultdict(list)
    probe_ok, probe_cat = [], defaultdict(list)
    line_ok, flags = [], Counter()
    for r, o in zip(reqs, outs):
        text = o.outputs[0].text
        res = parse_output(text, r["witnesses"])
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
    raw_f.close()
    err_f.close()

    tp = n_pred = n_gold = perfect = 0
    pred_bin, pred_multi, gold_bin, gold_multi = [], [], [], []
    for row in puzzles:
        prompt = row["multi_label_prompt"]
        gpz = parse_prompt(prompt)
        attacks, _ = assemble(by_puzzle[row["id"]], gpz.witnesses)
        gold_edges, pred_edges = set(gpz.attacks), set(attacks)
        tp += len(gold_edges & pred_edges)
        n_pred += len(pred_edges)
        n_gold += len(gold_edges)
        perfect += gold_edges == pred_edges
        pred_multi.append(answer_multi_label(gpz.witnesses, attacks))
        q = parse_prompt(row["binary_prompt"]).queried  # query mapping: parser (same in all models)
        pred_bin.append(answer_binary(gpz.witnesses, attacks, q[0]) if q else "no")
        gold_bin.append(row["binary"])
        gold_multi.append(row["multi_label"])

    n_lines = len(line_ok)
    scores = {
        "model": args.model,
        "total_params": param_count(args.model),
        "load_args": {k: str(v) for k, v in load_args.items()},
        "few_shot": few_shot,
        "probes": {"accuracy": sum(probe_ok) / len(probe_ok),
                   "by_category": {c: f"{sum(v)}/{len(v)}" for c, v in sorted(probe_cat.items())}},
        "dev": {"puzzles": len(puzzles), "testimonies": n_lines,
                "testimony_accuracy": sum(line_ok) / n_lines,
                "edges": prf(tp, n_pred, n_gold),
                "perfect_graphs": perfect / len(puzzles),
                "task1": task1_scores(gold_bin, pred_bin),
                "task2": task2_scores(gold_multi, pred_multi)},
        "flags": dict(flags),
        "seconds": {"load": round(t_load, 1), "generate": round(t_gen, 1),
                    "per_testimony_ms": round(1000 * t_gen / len(reqs), 2)},
    }
    (out_dir / "scores.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
    print(json.dumps(scores, indent=2))


if __name__ == "__main__":
    main()
