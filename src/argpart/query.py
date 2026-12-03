"""Task 1: find the testimony that the final question asks about.

The question repeats a statement made by one witness ("can we believe that the
account was hacked?"). Matching must survive template changes: other question
scaffolding ("Question: should it be believed that ..."), question word order
("is the milk warm?" vs "the milk is warm"), trailing punctuation, and new names.

Method: bag-of-words containment. Let S be the tokens of the queried statement and
L the tokens of a testimony line; the primary score is |S ∩ L| / |S| (is the whole
statement in the line?), the tie-breaker |S ∩ L| / |L| (how little else is in the
line?). A unique line with primary score 1.0 is a confident match; anything else is
reported as uncertain, so the caller can fall back to the LLM (`llm_messages`).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field

TOKEN_RE = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")
QUESTION_PREFIX = re.compile(r"^\s*(?:final\s+question|question)\s*:\s*", re.IGNORECASE)
# Scaffolding before the statement: "can we believe that", "should it be believed that", ...
SCAFFOLD = re.compile(
    r"^(?:can|could|should|may|do|does)\s+(?:we|it|one|you)\s+(?:be\s+)?"
    r"(?:believe[d]?|trust(?:ed)?|accept(?:ed)?)\s+(?:that\s+)?", re.IGNORECASE)


def tokens(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def queried_statement(question: str) -> str:
    """Strip the question scaffolding: 'Final question: can we believe that X?' -> 'X'."""
    q = QUESTION_PREFIX.sub("", question.strip())
    q = q.split("?")[0]
    stripped = SCAFFOLD.sub("", q)
    if stripped == q and " that " in q:   # unknown scaffolding: keep what follows "that"
        stripped = q.split(" that ", 1)[1]
    return stripped.strip(" .")


@dataclass
class QueryMatch:
    line: int | None                 # index into the testimonies, None if not found
    score: float                     # primary score of the best line
    confident: bool
    candidates: list[int] = field(default_factory=list)   # lines tied at the best score


def match_query(question: str, testimonies: list[str]) -> QueryMatch:
    s = set(tokens(queried_statement(question)))
    if not s or not testimonies:
        return QueryMatch(None, 0.0, False)
    scored = []
    for i, line in enumerate(testimonies):
        lt = set(tokens(line))
        inter = len(s & lt)
        scored.append((inter / len(s), inter / max(len(lt), 1), i))
    best = max(scored)
    tied = [i for p, r, i in scored if (p, r) == best[:2]]
    confident = best[0] == 1.0 and len(tied) == 1
    return QueryMatch(best[2] if len(tied) == 1 else None, best[0], confident, tied)


# --------------------------------------------------------------------------- LLM fallback

FALLBACK_SYSTEM = (
    "A reasoning puzzle lists numbered testimonies and ends with a question about one "
    "statement. Return the number of the testimony whose statement the question asks "
    "about. Answer only with JSON."
)


FALLBACK_K = 40   # candidates shown to the LLM: keeps the prompt short on huge puzzles


def fallback_candidates(question: str, testimonies: list[str], k: int = FALLBACK_K) -> list[int]:
    """Indices of the k testimonies most similar to the question, best first."""
    s = set(tokens(queried_statement(question)))
    scored = []
    for i, line in enumerate(testimonies):
        lt = set(tokens(line))
        inter = len(s & lt)
        scored.append((-(inter / max(len(s), 1)), -(inter / max(len(lt), 1)), i))
    return [i for _, _, i in sorted(scored)[:k]]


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
    m = re.search(r"\{.*\}", text or "", re.DOTALL)
    try:
        line = json.loads(m.group(0))["line"] if m else None
    except (json.JSONDecodeError, KeyError, TypeError):
        return None
    return line if isinstance(line, int) and 0 <= line < n_lines else None
