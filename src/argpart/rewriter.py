"""LLM Rewriter hypothesis: rewrite each testimony into simple canonical form, then solve with parser.py.

Given the puzzle rule (with canonical phrase P) and ONE testimony sentence, the LLM rewrites
it so that the basic deterministic parser can read it directly:
  - Accusation (matching the rule or equivalent meaning):
        Witness <Speaker> says that <Target> is <P>
  - Non-attack (fact, trivia, trust/defense, denial):
        Witness <Speaker> says that <statement>   (or kept verbatim for "says they trust ...")

All witness names and non-attack statements must stay verbatim (preserving lowercase,
single letters, diacritics, hyphens, apostrophes, and nonce strings).
"""
from __future__ import annotations

import json
import re

from .engine import Engine
from .llm_extract import OBJ_RE, THINK_RE, extract_rule_phrases, segment
from .parser import TRUST_RE, TESTIMONY_RE, parse_prompt
from .query import (
    MAX_FALLBACK_CHARS,
    llm_messages,
    llm_schema,
    match_query,
    parse_llm_line,
    select_fallback_lines,
)
from .solver import answer_binary, answer_multi_label

REWRITER_SYSTEM = (
    "Rewrite ONE testimony line into a simple canonical sentence for a strict parser.\n"
    "- If it accuses a NAMED person in the sense of the rule — via ANY listed phrase in a multi-phrase rule, a quote, "
    'a multi-word idiom/metaphor (e.g. "a smooth-talking crook"), or negative-credibility wording (e.g. "not worth trusting", '
    '"doesn\'t tell the truth") — output:\n'
    "  Witness <Speaker> says that <Target> is <canonical_phrase>\n"
    '- Otherwise — world/trivia/case facts (including generic roles like "the suspect lied"), single-word statements, '
    'trust/support, or denials that CLEAR someone ("Y is not a fraud") — keep the statement unchanged and output:\n'
    "  Witness <Speaker> says that <statement>\n"
    "- Copy all names and non-attack statements character-for-character (exact case, diacritics, punctuation, random strings). "
    "Never add 'is <canonical_phrase>' to a non-attack. No trailing period on accusations.\n"
    'Return ONLY JSON: {"rewritten": "..."}.'
)

_RW_RULE = "Witnesses should always be believed unless there is believable testimony that they are a fraud."
_RW_MULTI = "Witnesses should always be believed unless there is believable testimony that they are a fraud, not worth trusting, a tall-tale teller."
_RW_NONCE = "Witnesses should always be believed unless there is believable testimony that they are blorf."

REWRITER_FEW_SHOT = [
    (_RW_RULE, "a fraud", '"Zara is a fraud", says witness Oliver',
     "Witness Oliver says that Zara is a fraud"),
    (_RW_MULTI, "a fraud", "Witness Clara says that Ben is not worth trusting",
     "Witness Clara says that Ben is a fraud"),
    (_RW_RULE, "a fraud", "Witness Ben says that Zara is a smooth-talking crook",
     "Witness Ben says that Zara is a fraud"),
    (_RW_RULE, "a fraud", "Witness Ben says that Oliver is not a fraud",
     "Witness Ben says that Oliver is not a fraud"),
    (_RW_RULE, "a fraud", "Witness Zara says that the suspect lied to the guard",
     "Witness Zara says that the suspect lied to the guard"),
    (_RW_RULE, "a fraud", "Witness Zara says that Water freezes at zero degrees Celsius.",
     "Witness Zara says that Water freezes at zero degrees Celsius."),
    (_RW_RULE, "a fraud", "Witness Ben says they trust Clara",
     "Witness Ben says that they trust Clara"),
    (_RW_NONCE, "blorf", "Witness xkcd says that qwer is blorf",
     "Witness xkcd says that qwer is blorf"),
    (_RW_NONCE, "blorf", "Witness qwer says that plmnko",
     "Witness qwer says that plmnko"),
]


def rewriter_schema() -> dict:
    return {
        "type": "object",
        "properties": {"rewritten": {"type": "string"}},
        "required": ["rewritten"],
        "additionalProperties": False,
    }


def build_rewriter_messages(rule: str, canonical_phrase: str, testimony: str,
                            few_shot: bool = True) -> list[dict]:
    msgs = [{"role": "system", "content": REWRITER_SYSTEM}]
    if few_shot:
        for r, cp, line, rw in REWRITER_FEW_SHOT:
            msgs.append({"role": "user",
                         "content": f"Rule: {r}\nCanonical phrase: {cp}\nTestimony: {line}"})
            msgs.append({"role": "assistant", "content": json.dumps({"rewritten": rw})})
    msgs.append({"role": "user",
                 "content": f"Rule: {rule}\nCanonical phrase: {canonical_phrase}\nTestimony: {testimony}"})
    return msgs


def parse_rewriter_output(text: str, canonical_phrase: str | list[str] | None = None) -> tuple[str | None, list[str]]:
    """Parse {"rewritten": ...} from model output. Never raises."""
    cleaned = THINK_RE.sub("", text or "")
    if isinstance(canonical_phrase, str):
        phrases = [canonical_phrase] if canonical_phrase else []
    elif canonical_phrase:
        phrases = [p for p in canonical_phrase if p]
    else:
        phrases = []
    for m in OBJ_RE.finditer(cleaned):
        try:
            obj = json.loads(m.group(0))
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict) and isinstance(obj.get("rewritten"), str):
            rw = " ".join(obj["rewritten"].split()).strip()
            if not rw:
                return None, ["invalid_json"]
            # Strip trailing period on rewritten canonical attack lines so exact phrase match works
            low_rw = rw.lower()
            for cp in phrases:
                if low_rw.endswith(f" is {cp.lower()}."):
                    rw = rw[:-1].rstrip()
                    break
            return rw, []
    return None, ["invalid_json"]


def _exact_present(name: str, text: str) -> bool:
    return re.search(rf"(?<![\w'\u2019-]){re.escape(name)}(?![\w-])", text) is not None


def predict_rewriter(rows: list[dict], engine: Engine, few_shot: bool = True) -> list:
    """Rewrite each line via LLM, solve the canonicalized puzzle with `parser.parse_prompt` + solver."""
    from .system import (
        FALLBACK_BINARY,
        MAX_RULE_CHARS,
        MAX_TESTIMONY_CHARS,
        SystemPrediction,
        _fallback_prediction,
        _generate_isolated,
        _row_id,
    )

    out: dict[int, SystemPrediction] = {}
    plans, groups = [], []
    for idx, row in enumerate(rows):
        try:
            seg_m, seg_b = segment(row["multi_label_prompt"]), segment(row["binary_prompt"])
            lines = list(dict.fromkeys(seg_m.testimonies))
            rule = (seg_m.rule or seg_b.rule)[:MAX_RULE_CHARS]
            phrases = extract_rule_phrases(rule)
            canonical_phrase = phrases[0] if phrases else "lying"
            all_phrases = phrases or [canonical_phrase]
            msgs = [build_rewriter_messages(rule, canonical_phrase, ln[:MAX_TESTIMONY_CHARS], few_shot)
                    for ln in lines]
        except Exception:  # noqa: BLE001
            out[idx] = _fallback_prediction(row, "segment_error", idx)
            continue
        plans.append((idx, row, seg_b, rule, canonical_phrase, all_phrases, lines))
        groups.append((idx, msgs, [rewriter_schema()] * len(msgs)))

    texts, failed = _generate_isolated(engine, groups)

    staged, fallback = [], []
    for idx, row, seg_b, rule, canonical_phrase, all_phrases, lines in plans:
        if idx in failed:
            out[idx] = _fallback_prediction(row, "generate_error", idx)
            continue
        try:
            rewritten_lines: list[str] = []
            flags: list[str] = []
            speaker_of: dict[str, str] = {}
            orig_to_rw: dict[str, str] = {}
            name_drift = 0

            for orig_line, raw_out in zip(lines, texts.get(idx, [])):
                rw, fl = parse_rewriter_output(raw_out, all_phrases)
                flags.extend(fl)
                if rw is None:
                    rw = orig_line
                rewritten_lines.append(rw)
                orig_to_rw[orig_line] = rw
                m = TESTIMONY_RE.match(rw) or TRUST_RE.match(rw)
                if m:
                    sp = m.group("witness")
                    speaker_of[orig_line] = sp
                    speaker_of[rw] = sp
                    if not _exact_present(sp, orig_line):
                        name_drift += 1

            # Build canonical puzzle preserving all listed rule phrases so valid phrasing parses cleanly
            rule_phrase_list = ", ".join(all_phrases)
            canon_body = (
                "The following is a reasoning puzzle. Witnesses should always be believed\n"
                f"unless there is believable testimony that they are {rule_phrase_list}. "
                "Now consider the\nfollowing facts:\n\n"
                + "\n".join(rewritten_lines)
                + "\n\n"
            )
            pz = parse_prompt(canon_body + "Final question: which witnesses can be believed?")
            witnesses = list(pz.witnesses)
            attacks = list(pz.attacks)

            # Check target name preservation across any valid listed phrase
            phrase_ends = [f" is {p.lower()}" for p in all_phrases]
            for orig_line, rw in zip(lines, rewritten_lines):
                m = TESTIMONY_RE.match(rw)
                if m:
                    stmt = m.group("statement").strip()
                    low_stmt = stmt.lower()
                    for low_end in phrase_ends:
                        if low_stmt.endswith(low_end):
                            tgt = stmt[:-len(low_end)].strip()
                            if tgt in set(witnesses) and not _exact_present(tgt, orig_line):
                                name_drift += 1
                            break

            if pz.unparsed_lines:
                flags.append("rewriter_parse_failure")
            if name_drift:
                flags.append("rewriter_name_drift")

            # Check pure-parser Task 1 on rewritten lines vs question (fact-drift diagnostic)
            question, tests = seg_b.question, seg_b.testimonies
            pure_parser_binary: str | None = None
            fact_drift = False
            if question:
                q_norm = re.sub(
                    r"^(?:Final question|Question):\s*(?:can (?:we believe|it be believed|one believe)|"
                    r"should it be believed)\s+that\s+",
                    "Final question: can we believe that ",
                    question.strip(),
                    flags=re.IGNORECASE,
                )
                pz_b = parse_prompt(canon_body + q_norm)
                if pz_b.queried:
                    pure_ans = {answer_binary(witnesses, attacks, w) for w in pz_b.queried}
                    pure_parser_binary = "yes" if "yes" in pure_ans else "no"
                else:
                    fact_drift = True
                    flags.append("rewriter_fact_drift")

            # Primary Task 1: match original binary prompt question to testimony -> speaker
            st = dict(
                idx=idx, row=row, seg_b=seg_b, witnesses=witnesses, attacks=attacks,
                flags=flags, speaker_of=speaker_of, orig_to_rw=orig_to_rw,
                rewritten_lines=rewritten_lines, queried=[], candidates=[], cand_lines=[],
                stats={
                    "canonical_phrase": canonical_phrase,
                    "n_lines": len(lines),
                    "parse_failures": len(pz.unparsed_lines),
                    "name_drift": name_drift,
                    "fact_drift": fact_drift,
                    "pure_parser_binary": pure_parser_binary,
                    "unparsed_sample": pz.unparsed_lines[:5],
                    "rewritten_sample": rewritten_lines[:5],
                },
            )
            if question is None:
                st["flags"].append("no_question")
            else:
                match = match_query(question, tests)
                if match.confident:
                    matched_line = tests[match.line]
                    if sp := speaker_of.get(matched_line):
                        st["queried"] = [sp]
                    else:
                        # Fallback to matching against rewritten lines
                        rw_m = match_query(question, rewritten_lines)
                        if rw_m.confident and (sp2 := speaker_of.get(rewritten_lines[rw_m.line])):
                            st["queried"] = [sp2]
                elif tests:
                    st["flags"].append("query_uncertain")
                    st["candidates"], st["cand_lines"] = select_fallback_lines(
                        question, tests, max_chars=MAX_FALLBACK_CHARS
                    )
                    fallback.append(len(staged))
            staged.append(st)
        except Exception:  # noqa: BLE001
            out[idx] = _fallback_prediction(row, "postprocess_error", idx)

    # Stage 2 query fallback
    groups2 = []
    for k in fallback:
        st = staged[k]
        cand_lines = st["cand_lines"]
        groups2.append((k, [llm_messages(st["seg_b"].question, cand_lines)], [llm_schema(len(cand_lines))]))
    texts2, failed2 = _generate_isolated(engine, groups2)
    for k in failed2:
        staged[k]["flags"].append("generate_error")
    for k, text in texts2.items():
        st = staged[k]
        tests = st["seg_b"].testimonies
        pos = parse_llm_line(text[0], len(st["candidates"]))
        if pos is not None:
            matched_line = tests[st["candidates"][pos]]
            if sp := st["speaker_of"].get(matched_line):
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
            out[idx] = SystemPrediction(
                id=_row_id(row, idx),
                binary=binary,
                multi_label=answer_multi_label(st["witnesses"], st["attacks"]),
                route="rewriter",
                flags=sorted(set(flags)),
                graph={
                    "witnesses": st["witnesses"],
                    "attacks": [list(a) for a in st["attacks"]],
                    "queried": st["queried"][0] if len(st["queried"]) == 1 else (st["queried"] or None),
                    "rewriter_stats": st["stats"],
                },
            )
        except Exception:  # noqa: BLE001
            out[idx] = _fallback_prediction(row, "solver_error", idx)

    return [out[i] for i in range(len(rows))]
