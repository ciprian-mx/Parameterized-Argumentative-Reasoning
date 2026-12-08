"""Rule-based reference & verification parser for PART prompts.

Used purely for:
  1. Independent verification and disagreement diagnosis against LLM-extracted graphs;
  2. Solving the canonicalized sentences produced by the LLM Rewriter hypothesis.

Handles the official layout plus verified syntactic variants:
  - standard lines:    Witness <W> says that <statement>
  - quoted lines:      "<statement>", says witness <W>
  - trust lines:       Witness <W> says they trust <T>  (registered witness, non-attack)
  - comma-listed attack phrases in the rule ("... that they are <p1>, <p2>.")
  - Task 1 questions:  can we believe / can it be believed / should it be believed that <S>?
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

RULE_RE = re.compile(
    r"believable testimony that (?:they|he|she|it) (?:are|is) (?P<phrase>.+?)\.\s+Now consider",
    re.S,
)
TESTIMONY_RE = re.compile(r"^\s*Witness (?P<witness>\S+) says that (?P<statement>.+?)\s*$", re.M)
QUOTED_TESTIMONY_RE = re.compile(r'^\s*"(?P<statement>.+)",\s*says\s+witness\s+(?P<witness>\S+)\s*$', re.I)
TRUST_RE = re.compile(r"^\s*Witness\s+(?P<witness>\S+)\s+says\s+they\s+trust\s+(?P<target>\S+)\s*$", re.I)
IS_RE = re.compile(r"^(?P<target>\S+) is (?P<rest>.+)$")
BINARY_Q_RE = re.compile(
    r"(?:Final question|Question):\s*(?:can (?:we believe|it be believed|one believe)|"
    r"should it be believed) that (?P<statement>.+?)\?",
    re.S | re.I,
)
MULTI_Q_RE = re.compile(r"(?:Final question|Question):\s*which witnesses can be believed", re.S | re.I)


def normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


@dataclass
class Puzzle:
    kind: str                                   # "binary" | "multi" | "unknown"
    attack_phrase: str | None
    attack_phrases: list[str] = field(default_factory=list)
    witnesses: list[str] = field(default_factory=list)           # order of appearance
    statements: dict[str, str] = field(default_factory=dict)      # witness -> first statement
    testimonies: list[tuple[str, str]] = field(default_factory=list)  # every (witness, statement), in order
    duplicate_speakers: list[str] = field(default_factory=list)   # witnesses who testify more than once
    attacks: list[tuple[str, str]] = field(default_factory=list)  # (attacker, target)
    trust_lines: list[tuple[str, str]] = field(default_factory=list)  # (speaker, trusted)
    facts: dict[str, str] = field(default_factory=dict)           # witness -> first non-attack statement
    fact_lines: list[tuple[str, str]] = field(default_factory=list)  # every non-attack testimony
    other_is: list[tuple[str, str, str]] = field(default_factory=list)  # (w, target, rest)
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


def parse_prompt(prompt: str, extra_attack_phrases: set[str] | None = None) -> Puzzle:
    flat = normalize_ws(prompt)
    rule = RULE_RE.search(flat)
    phrase = rule.group("phrase").strip() if rule else None
    phrases = [p.strip() for p in phrase.split(",") if p.strip()] if phrase else []

    if BINARY_Q_RE.search(flat):
        kind = "binary"
    elif MULTI_Q_RE.search(flat):
        kind = "multi"
    else:
        kind = "unknown"
    pz = Puzzle(kind=kind, attack_phrase=phrase, attack_phrases=phrases)

    block = _facts_block(prompt)
    for line in block.splitlines():
        if not line.strip():
            continue
        m = TESTIMONY_RE.match(line) or QUOTED_TESTIMONY_RE.match(line)
        if m:
            w, s = m.group("witness"), normalize_ws(m.group("statement"))
            if w in pz.statements:
                if w not in pz.duplicate_speakers:
                    pz.duplicate_speakers.append(w)
            else:
                pz.witnesses.append(w)
                pz.statements[w] = s
            pz.testimonies.append((w, s))
            continue
        tm = TRUST_RE.match(line)
        if tm:
            w, tgt = tm.group("witness"), tm.group("target")
            s = f"they trust {tgt}"
            if w in pz.statements:
                if w not in pz.duplicate_speakers:
                    pz.duplicate_speakers.append(w)
            else:
                pz.witnesses.append(w)
                pz.statements[w] = s
            pz.trust_lines.append((w, tgt))
            continue
        pz.unparsed_lines.append(line.strip())

    names = set(pz.witnesses)
    valid_phrases = {p.lower() for p in phrases}
    if extra_attack_phrases:
        valid_phrases |= {p.lower() for p in extra_attack_phrases}
    for w, s in pz.testimonies:
        m = IS_RE.match(s)
        if m and m.group("target") in names:
            rest = m.group("rest").strip()
            if valid_phrases and rest.lower() in valid_phrases:
                if (w, m.group("target")) not in pz.attacks:
                    pz.attacks.append((w, m.group("target")))
                continue
            pz.other_is.append((w, m.group("target"), rest))
        pz.facts.setdefault(w, s)
        pz.fact_lines.append((w, s))

    if kind == "binary":
        q = normalize_ws(BINARY_Q_RE.search(flat).group("statement"))
        pz.question = q
        q_low = q.lower()
        pz.queried = list(dict.fromkeys(w for w, st in pz.testimonies if st.lower() == q_low))
    return pz
