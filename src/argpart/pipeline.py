"""Text -> attack graph -> grounded solver -> answers for both subtasks.

The graph comes from the rule-based parser. Cases the parser cannot handle are
reported as flags, so they can be routed to the LLM extractor (A4) and counted
in the error analysis.
"""
from __future__ import annotations

import re

from dataclasses import dataclass, field

from .metadata import build_attackers, has_cycle
from .parser import Puzzle, parse_prompt
from .solver import answer_binary, answer_multi_label

# Answer used when the queried witness cannot be identified ("no" is the majority class).
FALLBACK_BINARY = "no"

FLAG_NAMES = (
    "no_rule_phrase",        # the attack phrase was not found in the rule
    "unparsed_lines",        # lines in the facts block that are not "Witness X says that ..."
    "other_is",              # "<Witness> is <phrase>" with a phrase different from the rule
    "query_not_found",       # no witness made the queried statement
    "query_ambiguous",       # several witnesses made the queried statement
    "cycle",                 # the extracted graph contains a cycle
    "witness_set_differs",   # binary and multi-label prompts list different witnesses
    "unknown_question",      # question template not recognised
    "no_attacks",            # several witnesses but not a single attack was found
    "fact_mentions_witness", # a non-attack testimony names another witness (missed attack?)
    "duplicate_speaker",     # a witness testifies more than once (never in train)
    "no_witnesses",          # not a single "Witness X says that ..." line was found
)

# Flags that describe the puzzle without casting doubt on the parse: the parser reads every
# line of a witness who testifies twice (all attacks count), and is exact on such puzzles
# (synth/plain: 322/322 with this flag alone). The hybrid keeps the parser's answer when
# these are the only flags (D20).
INFO_FLAGS = frozenset({"duplicate_speaker"})


def needs_llm(flags) -> bool:
    """Hybrid routing: hand the puzzle to the LLM if a flag says the parse may be wrong."""
    return bool(set(flags) - INFO_FLAGS)


@dataclass
class Prediction:
    id: str
    binary: str
    multi_label: list[str]
    flags: list[str] = field(default_factory=list)

    def to_submission(self) -> dict:
        return {"id": self.id, "binary": self.binary, "multi_label": self.multi_label}


def _flags(pz: Puzzle) -> list[str]:
    out = []
    if pz.attack_phrase is None:
        out.append("no_rule_phrase")
    if pz.unparsed_lines:
        out.append("unparsed_lines")
    if pz.other_is:
        out.append("other_is")
    if pz.kind == "unknown":
        out.append("unknown_question")
    if has_cycle(build_attackers(pz.witnesses, pz.attacks)):
        out.append("cycle")
    if len(pz.witnesses) > 1 and not pz.attacks:
        out.append("no_attacks")
    if _fact_mentions_witness(pz):
        out.append("fact_mentions_witness")
    if pz.duplicate_speakers:
        out.append("duplicate_speaker")
    if not pz.witnesses:
        out.append("no_witnesses")
    return out


_FACT_WORD_RE = re.compile(r"[^\W\d_][\w'\u2019-]*")


def _fact_mentions_witness(pz: Puzzle) -> bool:
    """True if a non-attack line mentions any witness (case-insensitively, including
    possessives like "Alice's" and self-mentions like "witness Alice is lying").

    In train, facts never mention witnesses, so this catches attacks the regex missed,
    e.g. "Witness X says that witness Y is lying.", "... that Y's testimony is false",
    or "... that y is lying".
    """
    names_low = {n.lower() for n in pz.witnesses}
    for _, s in pz.fact_lines:
        for tok in _FACT_WORD_RE.findall(s):
            low = tok.lower()
            base = re.sub(r"['\u2019]s$", "", low)
            if low in names_low or base in names_low:
                return True
    return False


def predict_binary(pz: Puzzle) -> tuple[str, list[str]]:
    flags = _flags(pz)
    if len(pz.queried) == 1:
        return answer_binary(pz.witnesses, pz.attacks, pz.queried[0]), flags
    flags.append("query_not_found" if not pz.queried else "query_ambiguous")
    if pz.queried:
        # Several witnesses made the statement: believable if ANY of them is believed (D15).
        answers = {answer_binary(pz.witnesses, pz.attacks, w) for w in pz.queried}
        return ("yes" if "yes" in answers else "no"), flags
    return FALLBACK_BINARY, flags


def predict_multi(pz: Puzzle) -> tuple[list[str], list[str]]:
    return answer_multi_label(pz.witnesses, pz.attacks), _flags(pz)


def predict_row(row: dict) -> Prediction:
    pb = parse_prompt(row["binary_prompt"])
    pm = parse_prompt(row["multi_label_prompt"])
    binary, fb = predict_binary(pb)
    multi, fm = predict_multi(pm)
    flags_set = set(fb) | set(fm)
    if set(pb.witnesses) != set(pm.witnesses):
        flags_set.add("witness_set_differs")
    return Prediction(id=row["id"], binary=binary, multi_label=multi, flags=sorted(flags_set))
