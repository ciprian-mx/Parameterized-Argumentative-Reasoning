"""The full system: puzzle text -> attack graph -> grounded solver -> both answers.

Three modes:
    parser   rule-based parser only (exact on the training distribution);
    llm      LLM extractor for every puzzle;
    hybrid   parser when it raises no flag, LLM extractor otherwise.

LLM route, per puzzle:
  1. split both prompts into testimonies (`segment`); they hold the same testimonies
     in a different order, so every distinct line is extracted once;
  2. one call per line -> (speaker, accused), names aligned to their spelling in the line;
  3. witnesses = the `witnesses` field when the data provides it, otherwise the
     speakers; an accused person who is not a witness is no attack;
  4. Task 2 = believed witnesses (grounded solver);
  5. Task 1 = find the testimony the question asks about (`query.match_query`, LLM
     fallback when the match is not certain) and answer whether its speaker is
     believed.
All LLM calls of one stage are batched across puzzles.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .engine import Engine
from .llm_extract import (
    LineResult,
    assemble,
    build_messages,
    json_schema,
    parse_output,
    segment,
    snap_to_speakers,
)
from .pipeline import predict_row
from .query import fallback_candidates, llm_messages, llm_schema, match_query, parse_llm_line
from .solver import answer_binary, answer_multi_label

MODES = ("parser", "llm", "hybrid")
FALLBACK_BINARY = "no"   # majority class in train (62.5%)


@dataclass
class SystemPrediction:
    id: str
    binary: str
    multi_label: list[str]
    route: str                                    # "parser" | "llm"
    flags: list[str] = field(default_factory=list)
    graph: dict | None = None                     # LLM route: witnesses + attacks (for analysis)

    def to_submission(self) -> dict:
        return {"id": self.id, "binary": self.binary, "multi_label": self.multi_label}


def _fallback_prediction(row: dict, reason: str) -> SystemPrediction:
    """Answer for a puzzle whose processing raised: the parser's answer if it works,
    otherwise "no" and an empty list. Never raises."""
    try:
        p = predict_row(row)
        return SystemPrediction(row["id"], p.binary, p.multi_label, "parser",
                                sorted(set(p.flags) | {"crash_fallback", reason}))
    except Exception:  # noqa: BLE001 - last resort, must not fail
        return SystemPrediction(row["id"], FALLBACK_BINARY, [], "none", ["crash_fallback", reason])


def _llm_predictions(rows: list[dict], engine: Engine, few_shot: bool = True,
                     align: bool = True) -> list[SystemPrediction]:
    out: dict[str, SystemPrediction] = {}
    # ---- stage 1: one extraction per distinct testimony line
    plans, reqs = [], []
    for row in rows:
        try:
            seg_m, seg_b = segment(row["multi_label_prompt"]), segment(row["binary_prompt"])
            known = row.get("witnesses") or None
            lines = list(dict.fromkeys(seg_m.testimonies + seg_b.testimonies))
            batch = [(build_messages(seg_m.rule, known, line, few_shot), json_schema(known or []))
                     for line in lines]
        except Exception:  # noqa: BLE001 - one bad puzzle must not stop the set
            out[row["id"]] = _fallback_prediction(row, "segment_error")
            continue
        plans.append((row, seg_b, known, lines, len(reqs)))
        reqs.extend(batch)
    texts = engine.generate([m for m, _ in reqs], [s for _, s in reqs])

    # ---- graphs, Task 2, and the query match
    staged, fallback = [], []
    for row, seg_b, known, lines, start in plans:
        try:
            raw = [parse_output(t, known, line if align else None)
                   for t, line in zip(texts[start:start + len(lines)], lines)]
            if known:
                witnesses, results = list(known), raw
            else:
                witnesses, results = snap_to_speakers(raw, lines)
            attacks, flags = assemble(results, witnesses)
            speaker_of = {line: r.speaker for line, r in zip(lines, results)}
            match = match_query(seg_b.question or "", seg_b.testimonies)
            queried = speaker_of.get(seg_b.testimonies[match.line]) if match.confident else None
            st = dict(row=row, seg_b=seg_b, witnesses=witnesses, attacks=attacks,
                      flags=flags, speaker_of=speaker_of, queried=queried, candidates=[])
            if not match.confident and seg_b.testimonies:
                st["flags"] = sorted(set(flags) | {"query_uncertain"})
                st["candidates"] = fallback_candidates(seg_b.question or "", seg_b.testimonies)
                fallback.append(len(staged))
            staged.append(st)
        except Exception:  # noqa: BLE001
            out[row["id"]] = _fallback_prediction(row, "postprocess_error")

    # ---- stage 2: LLM fallback for uncertain query matches (top candidates only)
    if fallback:
        msgs, schemas = [], []
        for k in fallback:
            st = staged[k]
            cand_lines = [st["seg_b"].testimonies[i] for i in st["candidates"]]
            msgs.append(llm_messages(st["seg_b"].question or "", cand_lines))
            schemas.append(llm_schema(len(cand_lines)))
        for k, text in zip(fallback, engine.generate(msgs, schemas)):
            st = staged[k]
            pos = parse_llm_line(text, len(st["candidates"]))
            if pos is not None:
                st["queried"] = st["speaker_of"].get(st["seg_b"].testimonies[st["candidates"][pos]])

    for st in staged:
        row = st["row"]
        try:
            flags = list(st["flags"])
            if st["queried"] is None:
                flags.append("query_not_found")
                binary = FALLBACK_BINARY
            else:
                binary = answer_binary(st["witnesses"], st["attacks"], st["queried"])
            out[row["id"]] = SystemPrediction(
                id=row["id"], binary=binary,
                multi_label=answer_multi_label(st["witnesses"], st["attacks"]),
                route="llm", flags=sorted(set(flags)),
                graph={"witnesses": st["witnesses"], "attacks": [list(a) for a in st["attacks"]],
                       "queried": st["queried"]})
        except Exception:  # noqa: BLE001
            out[row["id"]] = _fallback_prediction(row, "solver_error")
    return [out[r["id"]] for r in rows]


def predict(rows: list[dict], mode: str, engine: Engine | None = None,
            few_shot: bool = True, align: bool = True) -> list[SystemPrediction]:
    """Predictions for every row, in input order.

    `align`: snap misspelled names to the spelling in the testimony (D13).
    """
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")
    if mode != "parser" and engine is None:
        raise ValueError(f"mode {mode!r} needs an engine")
    preds: dict[str, SystemPrediction] = {}
    parser_flags: dict[str, list[str]] = {}
    to_llm = []
    for row in rows:
        if mode == "llm":
            to_llm.append(row)
            continue
        try:
            p = predict_row(row)
        except Exception:  # noqa: BLE001 - malformed puzzle: let the LLM route try it
            if mode == "parser":
                preds[row["id"]] = _fallback_prediction(row, "parser_error")
                continue
            parser_flags[row["id"]] = ["parser_error"]
            to_llm.append(row)
            continue
        if mode == "parser" or not p.flags:
            preds[row["id"]] = SystemPrediction(row["id"], p.binary, p.multi_label, "parser", p.flags)
        else:
            parser_flags[row["id"]] = p.flags   # why the parser handed this puzzle over
            to_llm.append(row)
    for p in _llm_predictions(to_llm, engine, few_shot, align) if to_llm else []:
        p.flags = sorted(set(p.flags) | {f"parser:{f}" for f in parser_flags.get(p.id, [])})
        preds[p.id] = p
    return [preds[r["id"]] for r in rows]


def combine_hybrid(parser_preds: list[SystemPrediction],
                   llm_preds: list[SystemPrediction]) -> list[SystemPrediction]:
    """Hybrid answers from a parser run and an LLM run over the same rows.

    Same decision as `predict(rows, "hybrid")` (parser when it raises no flag), but
    computed offline, so one LLM pass gives the scores of all three modes.
    """
    out = []
    for p, q in zip(parser_preds, llm_preds):
        assert p.id == q.id
        if not p.flags:
            out.append(p)
        else:
            out.append(SystemPrediction(q.id, q.binary, q.multi_label, "llm",
                                        sorted(set(q.flags) | {f"parser:{f}" for f in p.flags}), q.graph))
    return out


__all__ = ["MODES", "LineResult", "SystemPrediction", "combine_hybrid", "predict"]
