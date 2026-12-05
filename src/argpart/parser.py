"""Rule-based parser for PART prompts (v0, built on the training distribution).

Observed prompt layout (train):
    The following is a reasoning puzzle. Witnesses should always be believed
    unless there is believable testimony that they are <ATTACK PHRASE>. Now consider the
    following facts:

    Witness <Name> says that <statement>
    ...

    Final question: can we believe that <statement>?        (binary prompt)
    Final question: which witnesses can be believed?         (multi-label prompt)

A testimony "<Target> is <ATTACK PHRASE>" whose target is a witness is an attack;
every other testimony is a fact. The attack phrase is declared once in the rule.

In train every witness testifies exactly once. A witness who testifies more than once
is parsed line by line (every attack counts) and reported in `duplicate_speakers`; the
pipeline records it as an informational flag (the parse is still exact, see INFO_FLAGS).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

RULE_RE = re.compile(
    r"believable testimony that (?:they|he|she|it) (?:are|is) (?P<phrase>.+?)\.\s+Now consider",
    re.S,
)
TESTIMONY_RE = re.compile(r"^\s*Witness (?P<witness>\S+) says that (?P<statement>.+?)\s*$", re.M)
IS_RE = re.compile(r"^(?P<target>\S+) is (?P<rest>.+)$")
BINARY_Q_RE = re.compile(r"Final question:\s*can we believe that (?P<statement>.+?)\?", re.S)
MULTI_Q_RE = re.compile(r"Final question:\s*which witnesses can be believed", re.S)


def normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


@dataclass
class Puzzle:
    kind: str                                   # "binary" | "multi" | "unknown"
    attack_phrase: str | None
    witnesses: list[str] = field(default_factory=list)           # order of appearance
    statements: dict[str, str] = field(default_factory=dict)      # witness -> first statement
    testimonies: list[tuple[str, str]] = field(default_factory=list)  # every (witness, statement), in order
    duplicate_speakers: list[str] = field(default_factory=list)   # witnesses who testify more than once
    attacks: list[tuple[str, str]] = field(default_factory=list)  # (attacker, target)
    facts: dict[str, str] = field(default_factory=dict)           # witness -> first non-attack statement
    fact_lines: list[tuple[str, str]] = field(default_factory=list)  # every non-attack testimony
    other_is: list[tuple[str, str, str]] = field(default_factory=list)  # (w, target, rest): "<Witness> is ..." with another phrase
    question: str | None = None
    queried: list[str] = field(default_factory=list)              # witnesses whose statement matches the question
    unparsed_lines: list[str] = field(default_factory=list)


def _facts_block(prompt: str) -> str:
    start = prompt.find("following facts:")
    if start == -1:
        return prompt
    start += len("following facts:")
    end = prompt.find("Final question", start)   # only a question *after* the facts ends them
    return prompt[start: end if end != -1 else None]


def parse_prompt(prompt: str) -> Puzzle:
    flat = normalize_ws(prompt)
    rule = RULE_RE.search(flat)
    phrase = rule.group("phrase").strip() if rule else None

    if BINARY_Q_RE.search(flat):
        kind = "binary"
    elif MULTI_Q_RE.search(flat):
        kind = "multi"
    else:
        kind = "unknown"
    pz = Puzzle(kind=kind, attack_phrase=phrase)

    block = _facts_block(prompt)
    for line in block.splitlines():
        if not line.strip():
            continue
        m = TESTIMONY_RE.match(line)
        if not m:
            pz.unparsed_lines.append(line.strip())
            continue
        w, s = m.group("witness"), normalize_ws(m.group("statement"))
        if w in pz.statements:
            if w not in pz.duplicate_speakers:
                pz.duplicate_speakers.append(w)
        else:
            pz.witnesses.append(w)
            pz.statements[w] = s
        pz.testimonies.append((w, s))

    names = set(pz.witnesses)
    for w, s in pz.testimonies:
        m = IS_RE.match(s)
        if m and m.group("target") in names:
            if phrase is not None and m.group("rest") == phrase:
                if (w, m.group("target")) not in pz.attacks:
                    pz.attacks.append((w, m.group("target")))
                continue
            pz.other_is.append((w, m.group("target"), m.group("rest")))
        pz.facts.setdefault(w, s)
        pz.fact_lines.append((w, s))

    if kind == "binary":
        q = normalize_ws(BINARY_Q_RE.search(flat).group("statement"))
        pz.question = q
        for same in (lambda a, b: a == b, lambda a, b: a.lower() == b.lower()):
            pz.queried = list(dict.fromkeys(w for w, st in pz.testimonies if same(st, q)))
            if pz.queried:
                break
    return pz
