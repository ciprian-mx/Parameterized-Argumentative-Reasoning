"""The full system: puzzle text -> attack graph -> grounded solver -> both answers.

Three modes:
    parser   rule-based parser only (exact on the training distribution);
    llm      LLM extractor for every puzzle;
    hybrid   parser when it raises no flag (informational flags such as duplicate_speaker
             aside, `pipeline.INFO_FLAGS`), LLM extractor otherwise.

LLM route, per puzzle:
  1. split both prompts into testimonies (`segment`); they hold the same testimonies
     in a different order, so every distinct line is extracted once;
  2. one call per line -> (speaker, accused), names aligned to their spelling in the line;
  3. witnesses = the `witnesses` field when the data provides it, otherwise the
     speakers; an accused person who is not a witness is no attack;
  4. Task 2 = believed witnesses (grounded solver);
  5. Task 1: a question about a witness ("can we believe witness Bob?") asks whether
     that witness is believed; otherwise find the testimony the question repeats
     (`query.match_query`, LLM fallback when the match is not certain), add the other
     lines that assert the same claim, and answer "yes" if ANY of their speakers is
     believed (D15). No question found -> "no" (majority class), without an LLM call.
All LLM calls of one stage are batched across puzzles. If a batch fails (e.g. a prompt
longer than the model allows), it is retried puzzle by puzzle, and only the puzzles
that still fail get the fallback answer: one bad puzzle never stops the run.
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
from .pipeline import needs_llm, predict_row
from .query import (
    MAX_FALLBACK_CHARS,
    llm_messages,
    llm_schema,
    match_query,
    parse_llm_line,
    same_statement_lines,
    select_fallback_lines,
    witness_question,
)
from .solver import answer_binary, answer_multi_label

MODES = ("parser", "llm", "hybrid")
FALLBACK_BINARY = "no"   # majority class in train (62.5%)
# Prompt-size guards (the model reads at most 4,096 tokens). Official lines are far shorter.
MAX_LISTED_WITNESSES = 60      # a longer witness list is used to snap names, not shown to the model
MAX_RULE_CHARS = 1500
MAX_TESTIMONY_CHARS = 4000


@dataclass
class SystemPrediction:
    id: str
    binary: str
    multi_label: list[str]
    route: str                                    # "parser" | "llm" | "none"
    flags: list[str] = field(default_factory=list)
    graph: dict | None = None                     # LLM route: witnesses + attacks (for analysis)

    def to_submission(self) -> dict:
        return {"id": self.id, "binary": self.binary, "multi_label": self.multi_label}


def _row_id(row: dict, idx: int | None = None) -> str:
    if isinstance(row, dict) and "id" in row and row["id"] is not None:
        return row["id"]
    return f"<missing-id-{idx}>" if idx is not None else "<missing-id>"


def _fallback_prediction(row: dict, reason: str, idx: int | None = None) -> SystemPrediction:
    """Answer for a puzzle whose processing raised: the parser's answer if it works,
    otherwise "no" and an empty list. Never raises."""
    rid = _row_id(row, idx)
    try:
        p = predict_row(row)
        return SystemPrediction(rid, p.binary, p.multi_label, "parser",
                                sorted(set(p.flags) | {"crash_fallback", reason}))
    except Exception:  # noqa: BLE001 - last resort, must not fail
        return SystemPrediction(rid, FALLBACK_BINARY, [], "none", ["crash_fallback", reason])


def _generate_isolated(engine: Engine, groups: list[tuple[int, list, list]]) -> tuple[dict, set]:
    """Generate for every group (one group = one puzzle's chats) in one batch; if the
    batch raises, retry group by group. Returns ({key: texts}, keys that failed)."""
    groups = [g for g in groups if g[1]]
    if not groups:
        return {}, set()

    def gen(ms, xs):
        texts = engine.generate(ms, xs)
        if len(texts) != len(ms):
            raise RuntimeError(f"{len(texts)} answers for {len(ms)} chats")
        return texts

    try:
        texts = gen([m for _, ms, _ in groups for m in ms], [x for _, _, xs in groups for x in xs])
        out, k = {}, 0
        for key, ms, _ in groups:
            out[key] = texts[k:k + len(ms)]
            k += len(ms)
        return out, set()
    except Exception:  # noqa: BLE001 - isolate the puzzle(s) that make the batch fail
        out, failed = {}, set()
        for key, ms, xs in groups:
            try:
                out[key] = gen(ms, xs)
            except Exception:  # noqa: BLE001
                failed.add(key)
        return out, failed


def _llm_predictions(rows: list[dict], engine: Engine, few_shot: bool = True,
                     align: bool = True) -> list[SystemPrediction]:
    out: dict[int, SystemPrediction] = {}
    # ---- stage 1: one extraction per distinct testimony line
    plans, groups = [], []
    for idx, row in enumerate(rows):
        try:
            seg_m, seg_b = segment(row["multi_label_prompt"]), segment(row["binary_prompt"])
            raw_known = row.get("witnesses")
            known = (list(dict.fromkeys(x for x in raw_known if isinstance(x, str)))
                     if isinstance(raw_known, list) and raw_known else None) or None
            listed = known if known and len(known) <= MAX_LISTED_WITNESSES else None
            lines = list(dict.fromkeys(seg_m.testimonies + seg_b.testimonies))
            rule = (seg_m.rule or seg_b.rule)[:MAX_RULE_CHARS]
            msgs = [build_messages(rule, listed, line[:MAX_TESTIMONY_CHARS], few_shot) for line in lines]
        except Exception:  # noqa: BLE001 - one bad puzzle must not stop the set
            out[idx] = _fallback_prediction(row, "segment_error", idx)
            continue
        plans.append((idx, row, seg_b, known, lines))
        groups.append((idx, msgs, [json_schema()] * len(msgs)))
    texts, failed = _generate_isolated(engine, groups)

    # ---- graphs, Task 2, and the query match
    staged, fallback = [], []
    for idx, row, seg_b, known, lines in plans:
        if idx in failed:
            out[idx] = _fallback_prediction(row, "generate_error", idx)
            continue
        try:
            raw = [parse_output(t, known, line if align else None)
                   for t, line in zip(texts.get(idx, []), lines)]
            if known:
                witnesses, results = list(known), raw
            else:
                witnesses, results = snap_to_speakers(raw, lines)
            attacks, flags = assemble(results, witnesses)
            speaker_of = {line: r.speaker for line, r in zip(lines, results)}
            st = dict(idx=idx, row=row, seg_b=seg_b, witnesses=witnesses, attacks=attacks, flags=flags,
                      speaker_of=speaker_of, queried=[], candidates=[], cand_lines=[])
            question, tests = seg_b.question, seg_b.testimonies
            if question is None:
                st["flags"] = sorted(set(flags) | {"no_question"})
            elif (wq := witness_question(question, witnesses)) is not None:
                st["queried"] = [wq]
                st["flags"] = sorted(set(flags) | {"witness_question"})
            else:
                match = match_query(question, tests)
                if match.confident:
                    st["queried"] = _speakers(same_statement_lines(match.line, tests), tests, speaker_of)
                elif tests:
                    st["flags"] = sorted(set(flags) | {"query_uncertain"})
                    st["candidates"], st["cand_lines"] = select_fallback_lines(
                        question, tests, max_chars=MAX_FALLBACK_CHARS
                    )
                    fallback.append(len(staged))
            staged.append(st)
        except Exception:  # noqa: BLE001
            out[idx] = _fallback_prediction(row, "postprocess_error", idx)

    # ---- stage 2: LLM fallback for uncertain query matches (size-budgeted candidates)
    groups2 = []
    for k in fallback:
        st = staged[k]
        cand_lines = st["cand_lines"]
        groups2.append((k, [llm_messages(st["seg_b"].question, cand_lines)], [llm_schema(len(cand_lines))]))
    texts2, failed2 = _generate_isolated(engine, groups2)
    for k in failed2:                                   # a failed fallback = query not found
        staged[k]["flags"] = sorted(set(staged[k]["flags"]) | {"generate_error"})
    for k, text in texts2.items():
        st = staged[k]
        tests = st["seg_b"].testimonies
        pos = parse_llm_line(text[0], len(st["candidates"]))
        if pos is not None:
            st["queried"] = _speakers(same_statement_lines(st["candidates"][pos], tests), tests,
                                      st["speaker_of"])

    for st in staged:
        idx, row = st["idx"], st["row"]
        try:
            flags = list(st["flags"])
            if not st["queried"]:
                flags.append("query_not_found")
                binary = FALLBACK_BINARY
            else:
                if len(st["queried"]) > 1:
                    flags.append("several_speakers")
                answers = {answer_binary(st["witnesses"], st["attacks"], w) for w in st["queried"]}
                binary = "yes" if "yes" in answers else "no"
            out[idx] = SystemPrediction(
                id=_row_id(row, idx), binary=binary,
                multi_label=answer_multi_label(st["witnesses"], st["attacks"]),
                route="llm", flags=sorted(set(flags)),
                graph={"witnesses": st["witnesses"], "attacks": [list(a) for a in st["attacks"]],
                       "queried": st["queried"][0] if len(st["queried"]) == 1 else (st["queried"] or None)})
        except Exception:  # noqa: BLE001
            out[idx] = _fallback_prediction(row, "solver_error", idx)
    return [out[i] for i in range(len(rows))]


def _speakers(idx: list[int], testimonies: list[str], speaker_of: dict) -> list[str]:
    """Distinct speakers of the given testimony lines (lines without a speaker skipped)."""
    return list(dict.fromkeys(s for i in idx if (s := speaker_of.get(testimonies[i])) is not None))


def predict(rows: list[dict], mode: str, engine: Engine | None = None,
            few_shot: bool = True, align: bool = True) -> list[SystemPrediction]:
    """Predictions for every row, in input order.

    `align`: snap misspelled names to the spelling in the testimony (D13).
    """
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")
    if mode != "parser" and engine is None:
        raise ValueError(f"mode {mode!r} needs an engine")
    preds: dict[int, SystemPrediction] = {}
    parser_flags: dict[int, list[str]] = {}
    to_llm_idx: list[int] = []
    for idx, row in enumerate(rows):
        if mode == "llm":
            to_llm_idx.append(idx)
            continue
        try:
            p = predict_row(row)
        except Exception:  # noqa: BLE001 - malformed puzzle: let the LLM route try it
            if mode == "parser":
                preds[idx] = _fallback_prediction(row, "parser_error", idx)
                continue
            parser_flags[idx] = ["parser_error"]
            to_llm_idx.append(idx)
            continue
        if mode == "parser" or not needs_llm(p.flags):
            preds[idx] = SystemPrediction(_row_id(row, idx), p.binary, p.multi_label, "parser", p.flags)
        else:
            parser_flags[idx] = p.flags   # why the parser handed this puzzle over
            to_llm_idx.append(idx)
    if to_llm_idx:
        llm_out = _llm_predictions([rows[i] for i in to_llm_idx], engine, few_shot, align)
        for idx, p in zip(to_llm_idx, llm_out):
            p.flags = sorted(set(p.flags) | {f"parser:{f}" for f in parser_flags.get(idx, [])})
            preds[idx] = p
    return [preds[i] for i in range(len(rows))]


def combine_hybrid(parser_preds: list[SystemPrediction],
                   llm_preds: list[SystemPrediction]) -> list[SystemPrediction]:
    """Hybrid answers from a parser run and an LLM run over the same rows.

    Same decision and same output as `predict(rows, "hybrid")` (parser unless a flag says
    its parse may be wrong), but computed offline, so one LLM pass gives the scores of all three modes.
    """
    if len(parser_preds) != len(llm_preds):
        raise ValueError(f"{len(parser_preds)} parser predictions but {len(llm_preds)} LLM predictions")
    out = []
    for p, q in zip(parser_preds, llm_preds):
        if p.id != q.id:
            raise ValueError(f"rows out of order: {p.id!r} vs {q.id!r}")
        if not needs_llm(p.flags):
            out.append(p)
        else:
            # in parser mode a crashing parser is reported as crash_fallback + parser_error;
            # online, the hybrid only records parser_error before handing over
            handed = {f"parser:{f}" for f in p.flags if f != "crash_fallback"}
            out.append(SystemPrediction(q.id, q.binary, q.multi_label, q.route,
                                        sorted(set(q.flags) | handed), q.graph))
    return out


__all__ = ["MODES", "LineResult", "SystemPrediction", "combine_hybrid", "predict"]
