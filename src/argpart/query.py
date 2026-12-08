"""Task 1: find the testimony that the final question asks about.

The question repeats a statement made by one witness ("can we believe that the
account was hacked?" or "can it be believed that the package contained cash?").
Matching survives template changes, question word order, trailing punctuation,
new names, and single-token nonce statements ("can it be believed that gohdxwst?").

Method: bag-of-words containment. Let S be the tokens of the queried statement and
L the tokens of a testimony line; the primary score is |S ∩ L| / |S| (is the whole
statement in the line?), the tie-breaker |S ∩ L| / |L| (how little else is in the
line?). A unique line with primary score 1.0 (when |S| >= 2, or when |S| == 1 and
the line's asserted claim equals S verbatim) is a confident match; anything else is
reported as uncertain, so the caller can fall back to the LLM (`llm_messages`).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field

# letters of any alphabet ("Nguyễn", "Ștefan"), digits, and a clitic ("bob's")
TOKEN_RE = re.compile(r"[^\W_]+(?:['\u2019][^\W\d_]+)?")
QUESTION_PREFIX = re.compile(r"^\s*(?:final\s+question|question)\s*:\s*", re.IGNORECASE)
# Scaffolding before the statement: "can we believe that", "can it be believed that", ...
SCAFFOLD = re.compile(
    r"^(?:can|could|should|may|do|does)\s+(?:we|it|one|you)\s+(?:be\s+)?"
    r"(?:believe[d]?|trust(?:ed)?|accept(?:ed)?)\s+(?:that\s+)?", re.IGNORECASE)
_QUOTED_RE = re.compile(r'^"(.+?)",\s*says\b', re.IGNORECASE)
_THAT_RE = re.compile(r"\bthat\b", re.IGNORECASE)


def tokens(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def queried_statement(question: str) -> str:
    """Strip the question scaffolding: 'Final question: can we believe that X?' -> 'X'."""
    q = QUESTION_PREFIX.sub("", question.strip())
    q = q.split("?")[0]
    stripped = SCAFFOLD.sub("", q)
    if stripped == q and re.search(r"\sthat\s", q, re.IGNORECASE):   # unknown scaffolding
        stripped = re.split(r"\sthat\s", q, maxsplit=1, flags=re.IGNORECASE)[1]
    return stripped.strip(" .")


def _line_claim(line: str) -> str | None:
    """Extract the embedded statement from a canonical or quoted testimony line."""
    s = line.strip()
    if m := _QUOTED_RE.match(s):
        return m.group(1)
    if m := _THAT_RE.search(s):
        return s[m.end():].strip()
    return None


@dataclass
class QueryMatch:
    line: int | None                 # index into the testimonies, None if not found
    score: float                     # primary score of the best line
    confident: bool
    candidates: list[int] = field(default_factory=list)   # lines tied at the best score


def match_query(question: str, testimonies: list[str]) -> QueryMatch:
    s_list = tokens(queried_statement(question))
    s = set(s_list)
    if not s or not testimonies:
        return QueryMatch(None, 0.0, False)
    scored = []
    for i, line in enumerate(testimonies):
        lt = set(tokens(line))
        inter = len(s & lt)
        scored.append((inter / len(s), inter / max(len(lt), 1), i))
    full = [i for p, _, i in scored if p == 1.0]
    best = max(scored)
    if len(full) > 1:
        # Never break a p == 1.0 tie by line length for confidence.
        return QueryMatch(None, 1.0, False, full)
    tied = [i for p, r, i in scored if (p, r) == best[:2]]
    confident = False
    if len(full) == 1:
        if len(s) >= 2:
            confident = True
        else:
            claim = _line_claim(testimonies[full[0]])
            confident = claim is not None and tokens(claim) == s_list
    return QueryMatch(full[0] if confident else (best[2] if len(tied) == 1 else None),
                      best[0], confident, tied)


# --------------------------------------------------------------------------- LLM fallback

FALLBACK_SYSTEM = (
    "A reasoning puzzle lists numbered testimonies and ends with a question about one "
    "statement. Return the number of the testimony whose statement the question asks "
    "about. Answer only with JSON."
)


FALLBACK_K = 40            # default for fixed-count callers / tests
MAX_FALLBACK_CHARS = 10000  # size budget for Stage 2 (~2.5k tokens, safely inside 4,096)


def fallback_candidates(question: str, testimonies: list[str], k: int | None = FALLBACK_K) -> list[int]:
    """Indices of the most similar testimonies to the question, best first (top `k`, or all if k is None)."""
    s = set(tokens(queried_statement(question)))
    scored = []
    for i, line in enumerate(testimonies):
        lt = set(tokens(line))
        inter = len(s & lt)
        scored.append((-(inter / max(len(s), 1)), -(inter / max(len(lt), 1)), i))
    ranked = [i for _, _, i in sorted(scored)]
    return ranked if k is None else ranked[:k]


def select_fallback_lines(question: str, testimonies: list[str],
                          max_chars: int = MAX_FALLBACK_CHARS) -> tuple[list[int], list[str]]:
    """Select testimonies best-first until `max_chars` is reached (limiting by size, not count).

    Always keeps at least the best candidate, truncating it if it exceeds `max_chars` on its own.
    """
    ranked = fallback_candidates(question, testimonies, k=None)
    if not ranked:
        return [], []
    chosen_idx, chosen_lines, used = [], [], 0
    for i in ranked:
        line = testimonies[i]
        if not chosen_lines:
            snippet = line[:max_chars]
            chosen_idx.append(i)
            chosen_lines.append(snippet)
            used += len(snippet)
            continue
        cost = len(line) + len(f"{len(chosen_lines)}. \n")
        if used + cost > max_chars:
            break
        chosen_idx.append(i)
        chosen_lines.append(line)
        used += cost
    return chosen_idx, chosen_lines


def llm_messages(question: str, testimonies: list[str]) -> list[dict]:
    """`testimonies`: the candidate lines, numbered 0..n-1 in the prompt."""
    lines = "\n".join(f"{i}. {t}" for i, t in enumerate(testimonies))
    return [{"role": "system", "content": FALLBACK_SYSTEM},
            {"role": "user", "content": f"Testimonies:\n{lines}\n\nQuestion: {question}"}]


def llm_schema(n_lines: int) -> dict:
    """An explicit enum of line numbers (better supported by grammar backends than
    minimum/maximum)."""
    return {"type": "object",
            "properties": {"line": {"enum": list(range(max(n_lines, 1)))}},
            "required": ["line"], "additionalProperties": False}


def parse_llm_line(text: str, n_lines: int) -> int | None:
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.DOTALL)
    m = re.search(r"\{[^{}]*\}", text)
    try:
        line = json.loads(m.group(0))["line"] if m else None
    except (json.JSONDecodeError, KeyError, TypeError):
        return None
    ok = isinstance(line, int) and not isinstance(line, bool) and 0 <= line < n_lines
    return line if ok else None
