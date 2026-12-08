"""Text -> attack graph -> grounded solver (verification & rewriter reference pipeline).

Computes answers from the deterministic rule-based parser and raises sanity flags
(`FLAG_NAMES`) for unclear cases so `verify.py` and diagnostics can compare against LLM runs.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .metadata import build_attackers, has_cycle
from .parser import IS_RE, Puzzle, parse_prompt
from .solver import answer_binary, answer_multi_label

FALLBACK_BINARY = "no"

FLAG_NAMES = (
    "no_rule_phrase",        # the attack phrase was not found in the rule
    "unparsed_lines",        # lines in the facts block not matching testimony templates
    "other_is",              # "<Witness> is <phrase>" with a phrase outside the rule
    "query_not_found",       # no witness made the queried statement
    "query_ambiguous",       # several witnesses made the queried statement
    "cycle",                 # the extracted graph contains a cycle
    "witness_set_differs",   # binary and multi-label prompts list different witnesses
    "unknown_question",      # question template not recognised
    "no_attacks",            # several witnesses but not a single attack was found
    "fact_mentions_witness", # a non-attack testimony names another witness (missed attack?)
    "duplicate_speaker",     # a witness testifies more than once (never in train)
    "no_witnesses",          # no testimony line was found
)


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
# Real witnesses in large global name pools can be common short words ("The", "Is", "In",
# "One", "Ice", "a", "An", "Baron"): avoid flagging ordinary English trivia or rule phrases.
_FUNCTION_WORDS = frozenset({
    "a", "an", "the", "is", "in", "on", "to", "be", "do", "he", "my",
    "or", "no", "of", "by", "as", "at", "it", "we", "one", "ice", "sun",
})


def _fact_mentions_witness(pz: Puzzle) -> bool:
    """True if a non-attack line mentions a witness (case-insensitive for normal names,
    including possessives like "Alice's" and self-mentions; guarded against English
    function-word and rule-phrase collisions such as "The", "Is", "One", "a", "Baron").
    """
    normal_low = {n.lower() for n in pz.witnesses if n.lower() not in _FUNCTION_WORDS}
    func_witnesses = [n for n in pz.witnesses if n.lower() in _FUNCTION_WORDS]
    rule_toks = {t.lower() for ph in pz.attack_phrases for t in _FACT_WORD_RE.findall(ph)}
    phrases_low = [ph.lower() for ph in pz.attack_phrases]

    for _, s in pz.fact_lines:
        # Skip hits that come from the rule's own attack phrase in a non-witness distractor
        # (e.g. "Naftali is a Baron Munchausen" when a witness is named "Baron").
        s_clean = s
        if pz.other_is or (IS_RE.match(s) and any(ph in s.lower() for ph in phrases_low)):
            for ph in sorted(phrases_low, key=len, reverse=True):
                s_clean = re.sub(rf"(?i)\b{re.escape(ph)}\b", " ", s_clean)

        for m in _FACT_WORD_RE.finditer(s_clean):
            tok = m.group(0)
            low = tok.lower()
            base = re.sub(r"['\u2019]s$", "", low)
            if low in normal_low or base in normal_low:
                # Ignore rule-phrase token inside an attack-like distractor
                if low in rule_toks and IS_RE.match(s):
                    continue
                return True

        for w in func_witnesses:
            w_low = w.lower()
            for m in _FACT_WORD_RE.finditer(s_clean):
                tok = m.group(0)
                tok_base = re.sub(r"['\u2019]s$", "", tok)
                if tok_base.lower() != w_low:
                    continue
                # Capitalized function-word witness ("The", "Is", "One"): require exact case
                # and skip sentence-initial capitalization in trivia unless accusatory ("One is lying").
                if w[:1].isupper():
                    if tok_base != w:
                        continue
                    if m.start() == 0 and not any(s_clean.lower().endswith(" " + ph) for ph in phrases_low):
                        continue
                    return True
                # Lowercase single-letter witness ("a", "n", "e"): only flag as subject/possessive
                elif "'" in tok or "\u2019" in tok or (m.start() == 0 and s_clean[m.end():].startswith(" is ")):
                    return True
    return False


def predict_binary(pz: Puzzle, extra_attack_phrases: set[str] | None = None) -> tuple[str, list[str]]:
    flags = _flags(pz)
    if len(pz.queried) == 1:
        return answer_binary(pz.witnesses, pz.attacks, pz.queried[0]), flags
    flags.append("query_not_found" if not pz.queried else "query_ambiguous")
    if pz.queried:
        answers = {answer_binary(pz.witnesses, pz.attacks, w) for w in pz.queried}
        return ("yes" if "yes" in answers else "no"), flags
    return FALLBACK_BINARY, flags


def predict_multi(pz: Puzzle) -> tuple[list[str], list[str]]:
    return answer_multi_label(pz.witnesses, pz.attacks), _flags(pz)


def predict_row(row: dict, extra_attack_phrases: set[str] | None = None) -> Prediction:
    pb = parse_prompt(row["binary_prompt"], extra_attack_phrases=extra_attack_phrases)
    pm = parse_prompt(row["multi_label_prompt"], extra_attack_phrases=extra_attack_phrases)
    binary, fb = predict_binary(pb, extra_attack_phrases=extra_attack_phrases)
    multi, fm = predict_multi(pm)
    flags_set = set(fb) | set(fm)
    if set(pb.witnesses) != set(pm.witnesses):
        flags_set.add("witness_set_differs")
    return Prediction(id=row["id"], binary=binary, multi_label=multi, flags=sorted(flags_set))
