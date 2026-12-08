"""The full system: puzzle text -> attack graph -> grounded solver -> both answers.

Three modes:
    llm       LLM extractor (default, 4-field or 2-field) + grounded solver;
    parser    deterministic regex parser + solver (for verification & reference);
    rewriter  LLM rewrites each testimony into simple canonical form -> parser + solver.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field

from .engine import Engine
from .llm_extract import (
    LineResult,
    PROMPT_STYLES,
    assemble,
    build_messages,
    extract_rule_phrases,
    json_schema,
    parse_output,
    segment,
    snap_to_speakers,
)
from .pipeline import predict_row
from .query import (
    MAX_FALLBACK_CHARS,
    llm_messages,
    llm_schema,
    match_query,
    parse_llm_line,
    select_fallback_lines,
)
from .solver import answer_binary, answer_multi_label

MODES = ("llm", "parser", "rewriter")
FALLBACK_BINARY = "no"   # majority class in train (62.5%)
MAX_RULE_CHARS = 1500
MAX_TESTIMONY_CHARS = 4000


@dataclass
class SystemPrediction:
    id: str
    binary: str
    multi_label: list[str]
    route: str                                    # "llm" | "parser" | "rewriter" | "none"
    flags: list[str] = field(default_factory=list)
    graph: dict | None = None

    def to_submission(self) -> dict:
        return {"id": self.id, "binary": self.binary, "multi_label": self.multi_label}


def _row_id(row: dict, idx: int | None = None) -> str:
    if isinstance(row, dict) and "id" in row and row["id"] is not None:
        return row["id"]
    return f"<missing-id-{idx}>" if idx is not None else "<missing-id>"


def _fallback_prediction(row: dict, reason: str, idx: int | None = None) -> SystemPrediction:
    """Fallback answer if segmentation, generation, or postprocessing raises. Never raises."""
    rid = _row_id(row, idx)
    try:
        p = predict_row(row)
        return SystemPrediction(rid, p.binary, p.multi_label, "parser",
                                sorted(set(p.flags) | {"crash_fallback", reason}))
    except Exception:  # noqa: BLE001
        return SystemPrediction(rid, FALLBACK_BINARY, [], "none", ["crash_fallback", reason])


def _generate_isolated(engine: Engine, groups: list[tuple[int, list, list]]) -> tuple[dict, set]:
    """Generate for every group in one batch; if the batch raises, retry puzzle by puzzle."""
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
    except Exception:  # noqa: BLE001
        out, failed = {}, set()
        for key, ms, xs in groups:
            try:
                out[key] = gen(ms, xs)
            except Exception:  # noqa: BLE001
                failed.add(key)
        return out, failed


def _resolve_queried(question: str | None, tests: list[str], speaker_of: dict[str, str | None],
                     flags: list[str]) -> tuple[list[str], list[int] | None, list[str] | None, list[str]]:
    """Match Task 1 question against `tests`; return (queried_speakers, cand_idx, cand_lines, flags)."""
    out_flags = list(flags)
    if question is None:
        out_flags.append("no_question")
        return [], None, None, out_flags
    match = match_query(question, tests)
    if match.confident:
        matched_line = tests[match.line]
        sp = speaker_of.get(matched_line)
        return ([sp] if sp is not None else []), None, None, out_flags
    if tests:
        out_flags.append("query_uncertain")
        cand_idx, cand_lines = select_fallback_lines(question, tests, max_chars=MAX_FALLBACK_CHARS)
        return [], cand_idx, cand_lines, out_flags
    return [], None, None, out_flags


def _llm_predictions(rows: list[dict], engine: Engine, few_shot: bool = True,
                     align: bool = True, prompt_style: str = "few_shot_rules",
                     strict_rule_phrases: bool = False) -> list[SystemPrediction]:
    if prompt_style not in PROMPT_STYLES:
        raise ValueError(f"prompt_style must be one of {PROMPT_STYLES}, got {prompt_style!r}")
    out: dict[int, SystemPrediction] = {}
    schema = json_schema(prompt_style)

    # ---- stage 1: extract ONLY multi_label_prompt testimonies (avoiding binary distractors)
    plans, groups = [], []
    for idx, row in enumerate(rows):
        try:
            seg_m, seg_b = segment(row["multi_label_prompt"]), segment(row["binary_prompt"])
            lines = list(dict.fromkeys(seg_m.testimonies))
            rule = (seg_m.rule or seg_b.rule)[:MAX_RULE_CHARS]
            rule_phrases = {p.lower() for p in extract_rule_phrases(rule)}
            msgs = [build_messages(rule, None, line[:MAX_TESTIMONY_CHARS], few_shot, prompt_style)
                    for line in lines]
        except Exception:  # noqa: BLE001
            out[idx] = _fallback_prediction(row, "segment_error", idx)
            continue
        plans.append((idx, row, seg_b, rule, rule_phrases, lines))
        groups.append((idx, msgs, [schema] * len(msgs)))

    texts, failed = _generate_isolated(engine, groups)

    # Capture optional logprobs from engine if provided
    staged, fallback, missing_b_lines = [], [], []
    for idx, row, seg_b, rule, rule_phrases, lines in plans:
        if idx in failed:
            out[idx] = _fallback_prediction(row, "generate_error", idx)
            continue
        try:
            raw = [parse_output(t, None, line if align else None)
                   for t, line in zip(texts.get(idx, []), lines)]
            witnesses, results = snap_to_speakers(raw, lines)
            allowed = rule_phrases if (strict_rule_phrases and rule_phrases) else None
            attacks, flags = assemble(results, witnesses, allowed_phrases=allowed)
            speaker_of = {line: r.speaker for line, r in zip(lines, results)}

            strict_graph = None
            if prompt_style != "baseline_2field" and rule_phrases:
                s_att, _ = assemble(results, witnesses, allowed_phrases=rule_phrases)
                strict_graph = (witnesses, s_att)

            question, tests = seg_b.question, seg_b.testimonies
            queried, cand_idx, cand_lines, flags = _resolve_queried(question, tests, speaker_of, flags)

            verb_counts = dict(Counter(r.verb for r in results if r.verb).most_common(10))
            phrase_counts = dict(Counter(r.accusation_phrase for r in results if r.accusation_phrase).most_common(15))

            st = dict(
                idx=idx, row=row, seg_b=seg_b, rule=rule, witnesses=witnesses,
                attacks=attacks, strict_graph=strict_graph, flags=flags,
                speaker_of=speaker_of, queried=queried, candidates=cand_idx or [],
                cand_lines=cand_lines or [],
                extractions=[
                    {"speaker": r.speaker, "verb": r.verb, "attacks": r.attacks, "phrase": r.accusation_phrase}
                    for r in results
                ],
                extractions_summary={"verbs": verb_counts, "phrases": phrase_counts},
            )
            # If Task 1 matched a binary_prompt line not present in multi_label_prompt, extract its speaker only
            if question and cand_idx is None and not queried and tests:
                m_q = match_query(question, tests)
                if m_q.confident and tests[m_q.line] not in speaker_of:
                    st["extra_b_line"] = tests[m_q.line]
                    missing_b_lines.append((len(staged), rule, tests[m_q.line]))

            if cand_idx is not None:
                fallback.append(len(staged))
            staged.append(st)
        except Exception:  # noqa: BLE001
            out[idx] = _fallback_prediction(row, "postprocess_error", idx)

    # Extract any rare binary_prompt line absent from multi_label_prompt
    if missing_b_lines:
        extra_groups = [
            (k, [build_messages(rule, None, ln[:MAX_TESTIMONY_CHARS], few_shot, prompt_style)], [schema])
            for k, rule, ln in missing_b_lines
        ]
        texts_extra, _ = _generate_isolated(engine, extra_groups)
        for k, _, ln in missing_b_lines:
            if k in texts_extra:
                res = parse_output(texts_extra[k][0], None, ln if align else None)
                if res.speaker:
                    w_map = {w.lower(): w for w in staged[k]["witnesses"]}
                    sp = w_map.get(res.speaker.lower(), res.speaker)
                    staged[k]["speaker_of"][ln] = sp
                    staged[k]["queried"] = [sp]

    # ---- stage 2: LLM fallback for uncertain query matches
    groups2 = []
    for k in fallback:
        st = staged[k]
        cand_lines = st["cand_lines"]
        groups2.append((k, [llm_messages(st["seg_b"].question, cand_lines)], [llm_schema(len(cand_lines))]))
    texts2, failed2 = _generate_isolated(engine, groups2)
    for k in failed2:
        staged[k]["flags"] = sorted(set(staged[k]["flags"]) | {"generate_error"})
    for k, text in texts2.items():
        st = staged[k]
        tests = st["seg_b"].testimonies
        pos = parse_llm_line(text[0], len(st["candidates"]))
        if pos is not None:
            matched = tests[st["candidates"][pos]]
            if sp := st["speaker_of"].get(matched):
                st["queried"] = [sp]

    for st in staged:
        idx, row = st["idx"], st["row"]
        try:
            flags = list(st["flags"])
            if not st["queried"]:
                flags.append("query_not_found")
                binary = FALLBACK_BINARY
            else:
                answers = {answer_binary(st["witnesses"], st["attacks"], w) for w in st["queried"]}
                binary = "yes" if "yes" in answers else "no"
            graph = {
                "witnesses": st["witnesses"],
                "attacks": [list(a) for a in st["attacks"]],
                "queried": st["queried"][0] if len(st["queried"]) == 1 else (st["queried"] or None),
                "extractions_summary": st["extractions_summary"],
            }
            if st["strict_graph"] is not None:
                sw, sa = st["strict_graph"]
                strict_bin = ("yes" if any(answer_binary(sw, sa, w) == "yes" for w in st["queried"]) else "no") \
                    if st["queried"] else FALLBACK_BINARY
                graph["strict_binary"] = strict_bin
                graph["strict_multi_label"] = answer_multi_label(sw, sa)
                graph["strict_attacks"] = [list(a) for a in sa]
            out[idx] = SystemPrediction(
                id=_row_id(row, idx), binary=binary,
                multi_label=answer_multi_label(st["witnesses"], st["attacks"]),
                route="llm", flags=sorted(set(flags)), graph=graph,
            )
        except Exception:  # noqa: BLE001
            out[idx] = _fallback_prediction(row, "solver_error", idx)
    return [out[i] for i in range(len(rows))]


def predict(rows: list[dict], mode: str = "llm", engine: Engine | None = None,
            few_shot: bool = True, align: bool = True,
            prompt_style: str = "few_shot_rules",
            strict_rule_phrases: bool = False) -> list[SystemPrediction]:
    """Predictions for every row, in input order."""
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")
    if mode != "parser" and engine is None:
        raise ValueError(f"mode {mode!r} needs an engine")
    if mode == "llm":
        return _llm_predictions(rows, engine, few_shot=few_shot, align=align,
                                prompt_style=prompt_style, strict_rule_phrases=strict_rule_phrases)
    if mode == "rewriter":
        from .rewriter import predict_rewriter
        return predict_rewriter(rows, engine, few_shot=few_shot)

    preds: list[SystemPrediction] = []
    for idx, row in enumerate(rows):
        try:
            p = predict_row(row)
            preds.append(SystemPrediction(_row_id(row, idx), p.binary, p.multi_label, "parser", p.flags))
        except Exception:  # noqa: BLE001
            preds.append(_fallback_prediction(row, "parser_error", idx))
    return preds


__all__ = ["MODES", "LineResult", "SystemPrediction", "predict"]
