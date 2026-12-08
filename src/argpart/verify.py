"""Regex verification & label-free Test 3 consistency diagnostics.

Compares LLM (or LLM-Rewriter) predictions against the deterministic reference parser,
and checks Test 3 internal self-consistency across its shared base graphs (B1, B2, B3, B5).
"""
from __future__ import annotations

from collections import defaultdict

from .evaluate import _norm_label, _norm_names
from .parser import parse_prompt
from .pipeline import predict_row


def _norm_edge(e) -> tuple[str, str]:
    return (" ".join(str(e[0]).split()).lower(), " ".join(str(e[1]).split()).lower())


def verify_predictions(rows: list[dict], preds: list,
                       extra_attack_phrases: set[str] | None = None,
                       max_disagreements: int = 50) -> dict:
    """Verify `preds` against the deterministic regex reference parser (`parser.py`)."""
    if len(rows) != len(preds):
        raise ValueError(f"{len(rows)} rows vs {len(preds)} predictions")

    n = len(rows)
    if n == 0:
        return {"n": 0}

    t1_agree = 0
    t2_agree = 0
    graph_compared = 0
    graph_exact = 0
    tp = n_pred = n_ref = 0
    parser_flagged = 0
    disagreements = []

    for r, p in zip(rows, preds):
        ref_p = predict_row(r, extra_attack_phrases=extra_attack_phrases)
        if ref_p.flags:
            parser_flagged += 1
        ref_pz = parse_prompt(r["multi_label_prompt"], extra_attack_phrases=extra_attack_phrases)

        t1_ok = _norm_label(p.binary) == _norm_label(ref_p.binary)
        p_t2 = _norm_names(p.multi_label)
        r_t2 = _norm_names(ref_p.multi_label)
        t2_ok = p_t2 is not None and p_t2 == r_t2
        t1_agree += int(t1_ok)
        t2_agree += int(t2_ok)

        ref_w = {" ".join(w.split()).lower() for w in ref_pz.witnesses}
        ref_e = {_norm_edge(e) for e in ref_pz.attacks}

        missing_w: list[str] = []
        extra_w: list[str] = []
        missed_e: list[list[str]] = []
        extra_e: list[list[str]] = []

        if p.graph and "witnesses" in p.graph and "attacks" in p.graph:
            graph_compared += 1
            pred_w = {" ".join(w.split()).lower() for w in p.graph["witnesses"]}
            pred_e = {_norm_edge(e) for e in p.graph["attacks"]}
            tp += len(pred_e & ref_e)
            n_pred += len(pred_e)
            n_ref += len(ref_e)
            if pred_w == ref_w and pred_e == ref_e:
                graph_exact += 1
            else:
                missing_w = sorted(ref_w - pred_w)
                extra_w = sorted(pred_w - ref_w)
                missed_e = [list(e) for e in sorted(ref_e - pred_e)]
                extra_e = [list(e) for e in sorted(pred_e - ref_e)]

        if not (t1_ok and t2_ok) or missing_w or extra_w or missed_e or extra_e:
            if len(disagreements) < max_disagreements:
                disagreements.append({
                    "id": r.get("id"),
                    "t1_match": t1_ok,
                    "t2_match": t2_ok,
                    "pred_binary": p.binary,
                    "ref_binary": ref_p.binary,
                    "missing_witnesses": missing_w[:10],
                    "extra_witnesses": extra_w[:10],
                    "missed_edges": missed_e[:15],
                    "extra_edges": extra_e[:15],
                    "llm_flags": list(p.flags),
                    "parser_flags": list(ref_p.flags),
                })

    prec = tp / n_pred if n_pred else 1.0
    rec = tp / n_ref if n_ref else 1.0
    edge_f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0

    return {
        "n": n,
        "task1_agreement": t1_agree / n,
        "task2_exact_agreement": t2_agree / n,
        "graph_exact_agreement": (graph_exact / graph_compared) if graph_compared else None,
        "edge_precision": prec if graph_compared else None,
        "edge_recall": rec if graph_compared else None,
        "edge_f1": edge_f1 if graph_compared else None,
        "parser_flagged_count": parser_flagged,
        "disagreement_count": len(disagreements),
        "disagreements": disagreements,
    }


def check_test3_consistency(rows: list[dict], preds: list) -> dict:
    """Label-free consistency audit across Test 3 Blocks B1, B2, B3, B5.

    Puzzles at offset i in blocks B1 (0001..0200), B2 (0201..0400), B3 (0401..0600),
    and B5 (0801..1000) share the exact same underlying 200 base graphs.
    """
    by_block: dict[str, dict[int, object]] = defaultdict(dict)
    for r, p in zip(rows, preds):
        rid = str(r.get("id", ""))
        if not rid.startswith("part-test3-"):
            continue
        try:
            num = int(rid.rsplit("-", 1)[1])
        except ValueError:
            continue
        if 1 <= num <= 200:
            by_block["B1"][num - 1] = p
        elif 201 <= num <= 400:
            by_block["B2"][num - 201] = p
        elif 401 <= num <= 600:
            by_block["B3"][num - 401] = p
        elif 801 <= num <= 1000:
            by_block["B5"][num - 801] = p

    def pair_stats(b_a: str, b_b: str) -> dict | None:
        offsets = sorted(set(by_block.get(b_a, {})) & set(by_block.get(b_b, {})))
        if not offsets:
            return None
        t1_eq = t2_eq = g_eq = 0
        mismatches = []
        for k in offsets:
            pa, pb = by_block[b_a][k], by_block[b_b][k]
            ok1 = _norm_label(pa.binary) == _norm_label(pb.binary)
            ok2 = _norm_names(pa.multi_label) == _norm_names(pb.multi_label)
            t1_eq += int(ok1)
            t2_eq += int(ok2)
            ok_g = None
            if pa.graph and pb.graph:
                wa = {" ".join(w.split()).lower() for w in pa.graph["witnesses"]}
                wb = {" ".join(w.split()).lower() for w in pb.graph["witnesses"]}
                ea = {_norm_edge(e) for e in pa.graph["attacks"]}
                eb = {_norm_edge(e) for e in pb.graph["attacks"]}
                ok_g = wa == wb and ea == eb
                g_eq += int(ok_g)
            if not (ok1 and ok2 and (ok_g in (True, None))) and len(mismatches) < 25:
                mismatches.append({"offset": k, "id_a": pa.id, "id_b": pb.id,
                                   "t1_match": ok1, "t2_match": ok2, "graph_match": ok_g})
        n_off = len(offsets)
        return {
            "pairs": n_off,
            "t1_agreement": t1_eq / n_off,
            "t2_agreement": t2_eq / n_off,
            "graph_agreement": (g_eq / n_off) if all(
                by_block[b_a][k].graph and by_block[b_b][k].graph for k in offsets
            ) else None,
            "mismatches": mismatches,
        }

    shared_135 = sorted(set(by_block.get("B1", {})) & set(by_block.get("B3", {})) & set(by_block.get("B5", {})))
    all_agree_135 = 0
    for k in shared_135:
        p1, p3, p5 = by_block["B1"][k], by_block["B3"][k], by_block["B5"][k]
        if (_norm_label(p1.binary) == _norm_label(p3.binary) == _norm_label(p5.binary)
                and _norm_names(p1.multi_label) == _norm_names(p3.multi_label) == _norm_names(p5.multi_label)):
            all_agree_135 += 1

    return {
        "B1_vs_B3": pair_stats("B1", "B3"),
        "B1_vs_B5": pair_stats("B1", "B5"),
        "B3_vs_B5": pair_stats("B3", "B5"),
        "B1_vs_B2": pair_stats("B1", "B2"),
        "B1_B3_B5_shared": len(shared_135),
        "B1_B3_B5_all_agree": (all_agree_135 / len(shared_135)) if shared_135 else None,
    }
