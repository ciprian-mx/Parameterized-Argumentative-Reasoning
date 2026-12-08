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
    full = [i for p, _, i in scored if p == 1.0]
    best = max(scored)
    if len(full) > 1:
        # Multiple testimonies contain every query token (e.g. duplicate statements with
        # different name lengths, or a short witness-name query hitting both speaker and
        # attacker): never break a p == 1.0 tie by line length for confidence.
        return QueryMatch(None, 1.0, False, full)
    tied = [i for p, r, i in scored if (p, r) == best[:2]]
    confident = len(full) == 1 and len(s) >= 2
    return QueryMatch(full[0] if confident else (best[2] if len(tied) == 1 else None),
                      best[0], confident, tied)


# --------------------------------------------------------------------------- other question shapes

# Words a question about a witness may contain besides the name.
WITNESS_QUESTION_WORDS = {
    "final", "question", "can", "could", "should", "may", "must", "do", "does", "will", "would",
    "we", "you", "one", "i", "it", "is", "are", "be", "to", "the", "a", "what", "says", "said",
    "believe", "believed", "believable", "trust", "trusted", "trustworthy", "credible", "reliable",
    "accept", "accepted", "still", "really", "testimony", "statement", "claim", "word", "words",
    "truth", "truthful", "honest",
    "witness", "witnesses", "source", "sources", "expert", "experts", "agent", "agents", "informant",
    "informants", "observer", "observers", "deponent", "deponents", "bystander", "bystanders",
    "testifier", "testifiers",
}

_ROLE_BEFORE_RE = re.compile(
    r"\b(?:witness|source|expert|agent|informant|observer|deponent|bystander|testifier)\s+$",
    re.IGNORECASE,
)


def _name_pattern(name: str) -> re.Pattern:
    # Allow possessive "'s" after a name, but do not match "O" inside "O'Neil" or "D" inside "D'Angelo".
    return re.compile(rf"(?<![\w'\u2019-]){re.escape(name)}(?![\w-])(?!['\u2019](?!s(?![\w-])))", re.IGNORECASE)


def witness_question(question: str, witnesses: list[str]) -> str | None:
    """The witness a question asks about ("can we believe witness Bob?", "is witness
    Bob to be believed?", "can we believe Bob's testimony?"), or None if the question
    asks about a statement."""
    q = QUESTION_PREFIX.sub("", (question or "").strip()).split("?")[0]
    if re.search(r"\bthat\b", q, re.IGNORECASE):
        return None                       # "... believe that <statement>"
    hits: list[tuple[int, bool, bool, int, int, str]] = []
    for name in sorted(witnesses, key=len, reverse=True):   # "Ana Pop" before "Ana"
        pat = _name_pattern(name)
        is_word = int(name.lower() in WITNESS_QUESTION_WORDS)
        for m in pat.finditer(q):
            after = re.sub(r"^['\u2019]s(?![\w-])", "", q[m.end():], flags=re.IGNORECASE)
            rest = set(tokens(q[:m.start()] + " " + after))
            if rest <= WITNESS_QUESTION_WORDS:
                preceded_by_role = _ROLE_BEFORE_RE.search(q[:m.start()]) is not None
                mid_cap = m.start() > 0 and m.group(0)[:1].isupper()
                # Prefer non-scaffold names over scaffold word-names ("Bob" over "Trust"),
                # then role-preceded ("witness May"), then mid-sentence capitalized proper nouns,
                # then longest name (or rightmost occurrence for scaffold words like "Can"/"May").
                pos_or_len = -len(name) if not is_word else -m.start()
                hits.append((is_word, not preceded_by_role, not mid_cap, pos_or_len, -len(name), name))
    return min(hits)[5] if hits else None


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
