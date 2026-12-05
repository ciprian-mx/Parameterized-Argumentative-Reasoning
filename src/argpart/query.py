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

Two more question shapes:
  * a question about a witness ("can we believe witness Bob?") is answered by whether
    that witness is believed (`witness_question`), not by matching a testimony;
  * a statement made by several witnesses is believable if ANY of them is believed
    (D15): `same_statement_lines` finds the other lines that assert the same claim.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field

# letters of any alphabet ("Nguyễn", "Ștefan"), digits, and a clitic ("bob's")
TOKEN_RE = re.compile(r"[^\W_]+(?:['\u2019][^\W\d_]+)?")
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
    if stripped == q and re.search(r"\sthat\s", q, re.IGNORECASE):   # unknown scaffolding
        stripped = re.split(r"\sthat\s", q, maxsplit=1, flags=re.IGNORECASE)[1]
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


# --------------------------------------------------------------------------- other question shapes

# Words a question about a witness may contain besides the name.
WITNESS_QUESTION_WORDS = {
    "final", "question", "can", "could", "should", "may", "must", "we", "you", "one", "i", "it", "is",
    "are", "be", "to", "the", "a", "believe", "believed", "believable", "trust", "trusted",
    "trustworthy", "credible", "reliable", "accept", "accepted", "still", "really",
    "witness", "witnesses", "source", "sources", "expert", "experts", "agent", "agents", "informant",
    "informants", "observer", "observers", "deponent", "deponents", "bystander", "bystanders",
    "testifier", "testifiers",
}


def _name_pattern(name: str) -> re.Pattern:
    return re.compile(rf"(?<![\w'\u2019-]){re.escape(name)}(?![\w-])", re.IGNORECASE)


def witness_question(question: str, witnesses: list[str]) -> str | None:
    """The witness a question asks about ("can we believe witness Bob?", "is witness
    Bob to be believed?"), or None if the question asks about a statement."""
    q = QUESTION_PREFIX.sub("", (question or "").strip()).split("?")[0]
    if re.search(r"\bthat\b", q, re.IGNORECASE):
        return None                       # "... believe that <statement>"
    for name in sorted(witnesses, key=len, reverse=True):   # "Ana Pop" before "Ana"
        pat = _name_pattern(name)
        if pat.search(q):
            rest = set(tokens(pat.sub(" ", q)))
            return name if rest <= WITNESS_QUESTION_WORDS else None
    return None


# The part of a testimony before "that" that turns it into something else than an
# assertion of the claim ("denies that", "asks whether", "doubts that", ...).
NOT_ASSERTED = re.compile(r"\b(not|no|never|den(?:y|ies|ied)|doubts?|disputes?|rejects?|false|whether|if|"
                          r"wonders?|asks?|unsure|mistake|wrong|once|used to)\b", re.IGNORECASE)


def _claim(line: str) -> tuple[str, tuple[str, ...]] | None:
    m = re.search(r"\bthat\b", line, re.IGNORECASE)
    if not m:
        return None
    return line[:m.start()], tuple(tokens(line[m.end():]))


def same_statement_lines(i: int, testimonies: list[str]) -> list[int]:
    """Line i and every other line that asserts the same claim (same words after "that",
    asserted, not denied or questioned). If line i itself only denies or questions the
    claim ("Eve denies that ..."), the lines that assert it are returned instead (the
    question asks about their statement); if no line asserts it, [i].
    In the official data the queried statement is made by one witness, so this returns [i]."""
    own = _claim(testimonies[i])
    if own is None or not own[1]:
        return [i]
    asserting = []
    for j, line in enumerate(testimonies):
        c = _claim(line) if j != i else None
        if c and c[1] == own[1] and not NOT_ASSERTED.search(c[0]) and len(tokens(c[0])) <= 8:
            asserting.append(j)
    if asserting and NOT_ASSERTED.search(own[0]):
        return asserting
    return [i] + asserting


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
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.DOTALL)
    m = re.search(r"\{.*\}", text, re.DOTALL)
    try:
        line = json.loads(m.group(0))["line"] if m else None
    except (json.JSONDecodeError, KeyError, TypeError):
        return None
    ok = isinstance(line, int) and not isinstance(line, bool) and 0 <= line < n_lines
    return line if ok else None
