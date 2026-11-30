"""Graph extraction with an LLM, one testimony at a time (A4).

For every testimony the model sees the rule of the puzzle, the list of witnesses and
that single testimony, and answers

    {"speaker": <witness>, "attacks": <witness or null>}

The attack graph is the union of these local decisions and the grounded solver
computes the answers. Each decision is short and independent of the size and depth
of the graph.

This module has no GPU dependency: it splits the puzzle, builds the chat messages and
the JSON schema, parses the model output and assembles the graph. The model call
lives in `scripts/llm_bakeoff.py` (and later in the extraction pipeline).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field

from .parser import TESTIMONY_RE, parse_prompt

SYSTEM_PROMPT = (
    "You read ONE testimony from a reasoning puzzle about witnesses. The rule of the "
    "puzzle says when a witness should not be believed.\n"
    "Return two things:\n"
    "1. speaker: the witness who gives this testimony.\n"
    "2. attacks: the witness whom this testimony accuses in the sense of the rule, i.e. "
    "the testimony claims that this witness is what the rule describes (or something "
    "with the same meaning). Use null if the testimony is a fact about the world, "
    "defends someone, denies an accusation, or accuses nobody in the sense of the rule.\n"
    "Copy names exactly as they are written in the testimony. If the accused person is "
    "not in the list of witnesses, still write their name. Answer only with JSON."
)

# Few-shot examples. They use their own names and rule phrase, so that they do not
# overlap with the probes in configs/probes/ or with the training puzzles.
_FS_RULE = ("Witnesses should always be believed unless there is believable "
            "testimony that they are a fraud.")
_FS_WITNESSES = ["Oliver", "Zara", "Ben", "Clara"]
FEW_SHOT = [
    ("Witness Oliver says that Zara is a fraud", {"speaker": "Oliver", "attacks": "Zara"}),
    ("Witness Zara says that the window was open", {"speaker": "Zara", "attacks": None}),
    ("Witness Ben says that Oliver is not a fraud", {"speaker": "Ben", "attacks": None}),
    ("Witness Clara says that witness Ben is a fraud.", {"speaker": "Clara", "attacks": "Ben"}),
    ("Witness Ben says that Clara's dog barked all night", {"speaker": "Ben", "attacks": None}),
    ("Witness Zara says that Hugo is a fraud", {"speaker": "Zara", "attacks": "Hugo"}),  # Hugo: not a witness
]


# --------------------------------------------------------------------------- puzzle

QUESTION_START = re.compile(r"^(final question|question)\b", re.IGNORECASE)


@dataclass
class Segmented:
    rule: str                 # header of the puzzle (rule + "Now consider ...")
    testimonies: list[str]    # one entry per non-empty line between header and question
    question: str | None


def segment(prompt: str) -> Segmented:
    """Split a puzzle into header, testimony lines and question.

    Generic on purpose: it does not look for "Witness X says that". The header ends at
    the first line ending with ':'; the question starts at the first line beginning
    with "Question"/"Final question" (or, failing that, the last line with a '?').
    Everything after the question (e.g. "End your answer with ...") is ignored.
    """
    lines = [ln.strip() for ln in prompt.splitlines() if ln.strip()]
    h_end = next((i for i, ln in enumerate(lines) if ln.endswith(":")), 0)
    q = next((i for i in range(h_end + 1, len(lines)) if QUESTION_START.match(lines[i])), None)
    if q is None:
        q = next((i for i in range(len(lines) - 1, h_end, -1) if lines[i].endswith("?")), len(lines))
    header = " ".join(lines[: h_end + 1])
    return Segmented(rule=header, testimonies=lines[h_end + 1 : q],
                     question=lines[q] if q < len(lines) else None)


# --------------------------------------------------------------------------- prompt

def user_message(rule: str, witnesses: list[str] | None, testimony: str) -> str:
    """The witness list is optional: without it, the witnesses are the speakers."""
    listed = f"Witnesses: {', '.join(witnesses)}\n" if witnesses is not None else ""
    return f"Rule: {rule}\n{listed}Testimony: {testimony}"


def build_messages(rule: str, witnesses: list[str] | None, testimony: str,
                   few_shot: bool = True) -> list[dict]:
    """Chat for one testimony. The few-shot turns use the same format (with or
    without the witness list) as the final question."""
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    fs_witnesses = _FS_WITNESSES if witnesses is not None else None
    if few_shot:
        for line, ans in FEW_SHOT:
            msgs.append({"role": "user", "content": user_message(_FS_RULE, fs_witnesses, line)})
            msgs.append({"role": "assistant", "content": json.dumps(ans)})
    msgs.append({"role": "user", "content": user_message(rule, witnesses, testimony)})
    return msgs


def json_schema(witnesses: list[str]) -> dict:
    """Constrained decoding of the FORMAT only; names are free strings.

    v0 restricted both names to an enum of witnesses. The bake-off showed that this
    forces errors: when a testimony accuses someone who is not a witness (a distractor,
    frequent in train), the model had to pick the closest witness ("Liza" -> "Lizbeth")
    instead of writing the real name. Now the model copies the name and the code maps a
    target that is not a witness to "no attack" (flag `target_not_witness`).
    """
    return {
        "type": "object",
        "properties": {
            "speaker": {"type": "string"},
            "attacks": {"anyOf": [{"type": "string"}, {"type": "null"}]},
        },
        "required": ["speaker", "attacks"],
        "additionalProperties": False,
    }


# --------------------------------------------------------------------------- output

THINK_RE = re.compile(r"<think>.*?</think>", re.DOTALL)
OBJ_RE = re.compile(r"\{.*\}", re.DOTALL)


WITNESS_PREFIX = re.compile(r"^witness\s+", re.IGNORECASE)


def clean_name(name) -> str | None:
    """Whitespace-normalized name without a leading 'witness ' ('witness Andrew')."""
    if name is None:
        return None
    n = WITNESS_PREFIX.sub("", " ".join(str(name).split())).strip(" .,;:")
    return n or None


def _edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


WORD_RE = re.compile(r"[\w'-]+")


def align_to_line(name: str | None, line: str) -> str | None:
    """Replace a misspelled name with the closest name actually written in the line.

    The model sometimes "corrects" rare names towards frequent spellings ("Janiah" ->
    "Janiyah", "Skya" -> "Skye", "Greyson" -> "Grayson"). The true name is always in
    the testimony, so: keep the name if it occurs in the line; otherwise take the
    word n-gram of the line (same number of words, +-1) with the smallest edit
    distance, if that distance is at most max(1, len(name) // 4). Capitalized
    candidates win ties. Returns None only if `name` is None.
    """
    if name is None or _in_line(name, line):
        return name
    words = WORD_RE.findall(line)
    n = len(name.split())
    best = None
    for k in {max(n - 1, 1), n, n + 1}:
        for i in range(len(words) - k + 1):
            cand = " ".join(words[i:i + k])
            d = _edit_distance(cand.lower(), name.lower())
            key = (d, not cand[:1].isupper(), abs(k - n))
            if best is None or key < best[0]:
                best = (key, cand)
    if best is not None and best[0][0] <= max(1, len(name) // 4):
        return best[1]
    return name


def _snap(name, witnesses: list[str]) -> str | None:
    key = clean_name(name)
    if key is None:
        return None
    for w in witnesses:
        if w.lower() == key.lower():
            return w
    return None


@dataclass
class LineResult:
    speaker: str | None
    attacks: str | None
    flags: list[str] = field(default_factory=list)


def parse_output(text: str, witnesses: list[str] | None, line: str | None = None) -> LineResult:
    """Parse one model answer. Never raises: problems become flags.

    With a witness list, names are snapped to it (a target that is not a witness
    becomes "no attack"). Without one, names are returned cleaned but unsnapped;
    `snap_to_speakers` resolves them once every testimony has been read.
    With `line`, both names are first aligned to the spelling in the testimony
    (`align_to_line`, flag `name_aligned`).
    """
    text = THINK_RE.sub("", text or "")
    m = OBJ_RE.search(text)
    if not m:
        return LineResult(None, None, ["invalid_json"])
    try:
        obj = json.loads(m.group(0))
    except json.JSONDecodeError:
        return LineResult(None, None, ["invalid_json"])
    if not isinstance(obj, dict):
        return LineResult(None, None, ["invalid_json"])
    flags = []
    raw_speaker, raw_attacks = clean_name(obj.get("speaker")), clean_name(obj.get("attacks"))
    if line is not None:
        al_speaker, al_attacks = align_to_line(raw_speaker, line), align_to_line(raw_attacks, line)
        if (al_speaker, al_attacks) != (raw_speaker, raw_attacks):
            flags.append("name_aligned")
        raw_speaker, raw_attacks = al_speaker, al_attacks
    if witnesses is None:
        speaker, attacks = raw_speaker, raw_attacks
        if speaker is None:
            flags.append("unknown_speaker")
        if attacks is not None and speaker is not None and attacks.lower() == speaker.lower():
            flags.append("self_attack")
            attacks = None
        return LineResult(speaker, attacks, flags)
    speaker = _snap(raw_speaker, witnesses)
    if speaker is None:
        flags.append("unknown_speaker")
    raw_target = raw_attacks
    attacks = _snap(raw_target, witnesses)
    if raw_target is not None and attacks is None:
        flags.append("target_not_witness")   # e.g. "Yara is not reliable", Yara not a witness
    if attacks is not None and attacks == speaker:
        flags.append("self_attack")
        attacks = None
    return LineResult(speaker, attacks, flags)


def _in_line(name: str, line: str) -> bool:
    return re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", line, re.IGNORECASE) is not None


def snap_to_speakers(results: list[LineResult], lines: list[str]) -> tuple[list[str], list[LineResult]]:
    """Witnesses = the speakers (in PART every witness gives a testimony).

    Returns the witness list (first spelling wins, case-insensitive dedup) and the
    results with targets snapped to it; a target who never speaks is not a witness
    (an attack-like distractor) and becomes "no attack". A speaker that does not
    occur in its own line is a copying error: it is flagged (`speaker_not_in_line`)
    and dropped, so it cannot add a phantom witness to the Task 2 answer.
    """
    witnesses, seen = [], set()
    out = []
    for r, line in zip(results, lines):
        flags, speaker = list(r.flags), r.speaker
        if speaker is not None and not _in_line(speaker, line):
            flags.append("speaker_not_in_line")
            speaker = None
        if speaker is not None and speaker.lower() not in seen:
            seen.add(speaker.lower())
            witnesses.append(speaker)
        out.append(LineResult(speaker, r.attacks if speaker else None, flags))
    snapped = []
    for r in out:
        target, flags = r.attacks, list(r.flags)
        if target is not None:
            target = _snap(target, witnesses)
            if target is None:
                flags.append("target_not_witness")
        speaker = _snap(r.speaker, witnesses) if r.speaker else None
        snapped.append(LineResult(speaker, target, flags))
    return witnesses, snapped


def assemble(results: list[LineResult], witnesses: list[str]) -> tuple[list[tuple[str, str]], list[str]]:
    """Union of the local decisions -> (attacks, flags). Duplicate edges are kept once."""
    attacks, flags = [], set()
    for r in results:
        flags.update(r.flags)
        if r.speaker and r.attacks and (r.speaker, r.attacks) not in attacks:
            attacks.append((r.speaker, r.attacks))
    return attacks, sorted(flags)


# --------------------------------------------------------------------------- gold

def gold_lines(prompt: str) -> tuple[list[str], list[tuple[str, str | None]]]:
    """Witnesses and per-line (speaker, target) from the rule-based parser.

    On the training distribution the parser reproduces 100% of the gold answers, so
    its graph is used as the reference for the extraction metrics.
    """
    pz = parse_prompt(prompt)
    target_of = dict(pz.attacks)  # out-degree <= 1 in the PART data
    seg = segment(prompt)
    gold = []
    for line in seg.testimonies:
        m = TESTIMONY_RE.match(line)
        w = m.group("witness") if m else None
        gold.append((w, target_of.get(w)))
    return pz.witnesses, gold
