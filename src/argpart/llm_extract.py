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

from .parser import IS_RE, TESTIMONY_RE, normalize_ws, parse_prompt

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
Q_UNPREFIXED = re.compile(r"^(?:can|could|should|may|do|does|is|are|which|who)\b.+\?$", re.IGNORECASE)
# Answer-format lines ("End your answer with: ...", "E.g. Answer: [...]"): never testimonies.
FOOTER = re.compile(r"^(end your answer with\b|e\.g\.\s*answer\b)", re.IGNORECASE)
# The rule sentence itself, and the lines that may continue it ("... Now consider the /
# following facts:").
RULE_CORE = re.compile(
    r"reasoning puzzle|should (?:always )?be believed|believable testimony|^(?:the\s+)?rule\s*:|"
    r"\bunless\b.{0,80}\b(?:believ|credib|reliab|testimon|says|claims)\b",
    re.IGNORECASE,
)
RULE_LINE = re.compile(RULE_CORE.pattern + r"|now consider|consider the following|following facts", re.IGNORECASE)
RULE_LABEL = re.compile(r"^(the\s+)?rule\s*:\s*", re.IGNORECASE)
_TESTIMONY_LIKE = re.compile(
    r"^(?:witness|source|expert|agent|informant|observer|deponent|bystander|testifier)\s+\S+\s+"
    r"(?:says|claims|states|reports|testified|denies|asks|wonders|doubts|disputes|asserts|declares|maintains)\b",
    re.IGNORECASE,
)
_LIST_ITEM = re.compile(r"^(?:\d+\.\s+|[-*]\s+|\([a-z]+\)\s+|testimony\s+\d+:)", re.IGNORECASE)


@dataclass
class Segmented:
    rule: str                 # the rule of the puzzle (+ "Now consider the following facts:")
    testimonies: list[str]    # every other non-empty line, in order
    question: str | None


def _intro(line: str) -> bool:
    """A short heading such as "Testimonies:" or "The facts are:"."""
    return line.endswith(":") and len(line.split()) <= 6


def segment(prompt: str) -> Segmented:
    """Split a puzzle into rule, testimony lines and question, wherever they are.

    Generic on purpose: it does not look for "Witness X says that". The question is the
    first line beginning with "Question"/"Final question" (failing that, an unprefixed
    question line, preferring a standalone paragraph, or finally the last line ending with
    '?'), anywhere in the prompt. The rule is the run of rule lines in its paragraph,
    before or after the testimonies, including wrapped continuations of a dedicated rule
    paragraph. Answer-format lines and short headings ("Testimonies:") are dropped; every
    other line is a testimony. On the official layout this gives exactly the header / lines
    / question split of the first version.
    """
    lines, para, pid, blank = [], [], 0, False
    for raw in prompt.splitlines():
        ln = raw.strip()
        if not ln:
            blank = True
            continue
        if blank and lines:
            pid += 1
        blank = False
        lines.append(ln)
        para.append(pid)
    para_sizes: dict[int, int] = {}
    for p in para:
        para_sizes[p] = para_sizes.get(p, 0) + 1

    q = next((i for i, ln in enumerate(lines) if QUESTION_START.match(ln)), None)
    if q is None:
        q = next((i for i in range(len(lines) - 1, -1, -1)
                  if Q_UNPREFIXED.match(lines[i]) and para_sizes[para[i]] == 1), None)
    if q is None:
        q = next((i for i in range(len(lines) - 1, -1, -1) if Q_UNPREFIXED.match(lines[i])), None)
    if q is None:
        q = next((i for i in range(len(lines) - 1, -1, -1) if lines[i].endswith("?")), None)
    skip = {i for i, ln in enumerate(lines) if FOOTER.match(ln)} | ({q} if q is not None else set())

    r0 = next((i for i, ln in enumerate(lines)
               if i not in skip and RULE_CORE.search(ln) and not _TESTIMONY_LIKE.match(ln)), None)
    if r0 is None:
        r0 = next((i for i, ln in enumerate(lines) if i not in skip and RULE_CORE.search(ln)), None)
    if r0 is None:      # no recognisable rule: the header ends at the first line ending with ':'
        h_end = next((i for i, ln in enumerate(lines) if ln.endswith(":") and i not in skip), 0)
        rule_idx = set(range(h_end + 1)) - skip if lines else set()
    else:               # the run of rule lines around r0, inside its paragraph
        p_lines = [i for i in range(len(lines)) if para[i] == para[r0] and i not in skip]
        pure_rule_para = (
            not any(_TESTIMONY_LIKE.match(lines[i]) or _LIST_ITEM.match(lines[i]) for i in p_lines)
            and not any(lines[i].endswith(":") for i in p_lines[:-1])
        )
        if pure_rule_para:
            rule_idx = set(p_lines)
        else:
            a = b = r0
            while a > 0 and para[a - 1] == para[r0] and (a - 1) not in skip and RULE_LINE.search(lines[a - 1]):
                a -= 1
            while b + 1 < len(lines) and para[b + 1] == para[r0] and (b + 1) not in skip \
                    and RULE_LINE.search(lines[b + 1]):
                b += 1
            rule_idx = set(range(a, b + 1))
    rule = " ".join(lines[i] for i in sorted(rule_idx))
    rule = RULE_LABEL.sub("", rule)
    testimonies = [ln for i, ln in enumerate(lines) if i not in skip and i not in rule_idx and not _intro(ln)]
    return Segmented(rule=rule, testimonies=testimonies, question=lines[q] if q is not None else None)


def _segment_v1(prompt: str) -> Segmented:
    """The first version (header = up to the first line ending with ':'), kept only to
    check in the tests that the official layout is split exactly as before."""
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


def json_schema() -> dict:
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


# The noun the puzzle uses for its witnesses, sometimes copied in front of the name
# ("witness Andrew", "Source Ana").
ROLE_PREFIX = re.compile(r"^(?:witness|source|expert|agent|informant|observer|deponent|bystander|testifier)"
                         r"(?:e?s)?\s+", re.IGNORECASE)
# What the model writes when it has no name (the schema asks for a string).
NULL_NAMES = {"null", "none", "nobody", "no one", "n/a", "unknown"}
# A final period that belongs to the name: an initial ("J.") or one of these abbreviations.
ABBREVIATIONS = {"jr", "sr", "st", "dr", "mr", "mrs", "ms", "prof", "rev", "det"}


def _keeps_period(token: str, n_parts: int = 2) -> bool:
    t = token.rstrip(".")
    if t.lower() in ABBREVIATIONS:
        return True
    # A single-letter initial keeps its period in multi-token names ("A. B."), not as a lone
    # single-letter name at sentence end ('"Bob is lying," said A.').
    return len(t) <= 1 and n_parts > 1


def clean_name(name) -> str | None:
    """Whitespace-normalized name: no leading role noun ("witness Andrew" -> "Andrew"),
    no possessive "'s", no trailing ',;:' and no sentence-final period ("Bob." -> "Bob",
    "A." -> "A"), while keeping the period of multi-token initials or abbreviations
    ("John Jr.", "A. B."). Not a string, or a placeholder such as "null", -> None."""
    if not isinstance(name, str):
        return None
    n = " ".join(name.split())
    n = ROLE_PREFIX.sub("", n) or n
    n = n.strip(" ,;:")
    n = re.sub(r"(?<=[^\W\d_])['\u2019]s$", "", n)
    while n.endswith(".") and n[:-1].split():
        parts = n.split()
        if _keeps_period(parts[-1], len(parts)):
            break
        n = n[:-1].rstrip(" ,;:")
    if n.lower() in NULL_NAMES:
        return None
    return n or None


def _edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


WORD_RE = re.compile(r"[\w'\u2019-]+")


def align_to_line(name: str | None, line: str) -> str | None:
    """Replace a misspelled name with the closest name actually written in the line.

    The model sometimes "corrects" rare names towards frequent spellings ("Janiah" ->
    "Janiyah", "Skya" -> "Skye", "Greyson" -> "Grayson"). The true name is always in
    the testimony, so: keep the name if it occurs in the line; otherwise take the
    stretch of the line (same number of words, +-1) with the smallest edit distance,
    if that distance is at most max(1, len(name) // 4). Candidates are copied from the
    line as written, so "Dr. Ana Pop" keeps its period. Capitalized candidates win ties.
    Returns None only if `name` is None.
    """
    if name is None:
        return None
    if _in_line(name, line):
        return _with_period(name, line)
    spans = [m.span() for m in WORD_RE.finditer(line)]
    n = len(name.split())
    best = None
    for k in {max(n - 1, 1), n, n + 1}:
        for i in range(len(spans) - k + 1):
            raw_cand = " ".join(line[spans[i][0]:spans[i + k - 1][1]].split())
            cand = re.sub(r"(?<=[^\W\d_])['\u2019]s$", "", raw_cand)
            cand_cmp = _with_period(cand, line)
            d = _edit_distance(cand_cmp.lower(), name.lower())
            key = (d, not cand_cmp[:1].isupper(), abs(k - n))
            if best is None or key < best[0]:
                best = (key, cand_cmp)
    if best is not None and best[0][0] <= max(1, len(name) // 4):
        return best[1]
    return name


def _with_period(name: str, line: str) -> str:
    """"John Jr" in "Witness John Jr. says ..." -> "John Jr." (the name as written)."""
    parts = name.split()
    if not parts or name.endswith(".") or not _keeps_period(parts[-1], len(parts)):
        return name
    if re.search(rf"(?<![\w'\u2019-]){re.escape(name)}\.", line, re.IGNORECASE):
        return name + "."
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
    else:
        speaker = _snap(raw_speaker, witnesses)
        if speaker is None:
            flags.append("unknown_speaker")
        elif line is not None and not _in_line(speaker, line):
            # A witness list makes a hallucinated speaker look plausible, not true (D10).
            flags.append("speaker_not_in_line")
            return LineResult(None, None, flags)
        attacks = _snap(raw_attacks, witnesses)
        if raw_attacks is not None and attacks is None:
            flags.append("target_not_witness")   # e.g. "Yara is not reliable", Yara not a witness
    if attacks is not None and speaker is not None and attacks.lower() == speaker.lower():
        # A real self-attack ("Witness Sam says that Sam is lying") names the witness twice;
        # a single mention means the model copied the speaker into "attacks".
        if line is not None and _count_in_line(speaker, line) < 2:
            flags.append("self_attack_dropped")
            attacks = None
        else:
            flags.append("self_attack")    # kept: the witness is undecided (D2)
    return LineResult(speaker, attacks, flags)


def _name_re(name: str) -> str:
    # not inside a longer word, and not a piece of "O'Neil" / "D'Angelo"; a possessive
    # "'s" after the name is fine ("In Bob's words, ...", "Bob's testimony")
    return rf"(?<![\w'\u2019-]){re.escape(name)}(?![\w-])(?!['\u2019](?!s(?![\w-])))"


def _in_line(name: str, line: str) -> bool:
    return re.search(_name_re(name), line, re.IGNORECASE) is not None


def _count_in_line(name: str, line: str) -> int:
    return len(re.findall(_name_re(name), line, re.IGNORECASE))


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

def gold_lines(prompt: str) -> tuple[list[str], list[tuple[str | None, str | None]]]:
    """Witnesses and per-line (speaker, target) from the rule-based parser.

    On the training distribution the parser reproduces 100% of the gold answers, so
    its graph is used as the reference for the extraction metrics. Computes targets line
    by line so repeated speakers with both a fact and an attack are labelled accurately.
    """
    pz = parse_prompt(prompt)
    names = set(pz.witnesses)
    seg = segment(prompt)
    gold = []
    for line in seg.testimonies:
        m = TESTIMONY_RE.match(line)
        if not m:
            gold.append((None, None))
            continue
        w, s = m.group("witness"), normalize_ws(m.group("statement"))
        im = IS_RE.match(s)
        tgt = (im.group("target")
               if im and pz.attack_phrase is not None
               and im.group("target") in names and im.group("rest") == pz.attack_phrase
               else None)
        gold.append((w, tgt))
    return pz.witnesses, gold
