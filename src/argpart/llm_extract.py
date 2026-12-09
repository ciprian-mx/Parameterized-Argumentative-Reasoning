"""Graph extraction with an LLM, one testimony at a time.

Supports both the original 2-field schema (`baseline_2field`: speaker + attacks) and
the 4-field schema (`few_shot`, `rules`, `few_shot_rules`):

    {"speaker": <witness>, "verb": <reporting verb>, "attacks": <witness or null>,
     "accusation_phrase": <phrase or null>}

The attack graph is the union of these local decisions and the grounded solver
computes the answers. Each decision is short and independent of the size and depth
of the graph.
"""
from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field

from .parser import IS_RE, QUOTED_TESTIMONY_RE, TESTIMONY_RE, normalize_ws, parse_prompt

PROMPT_STYLES = ("baseline_2field", "few_shot", "rules", "few_shot_rules")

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

SYSTEM_PROMPT_FEW_SHOT = (
    "Extract the claim from ONE testimony using the puzzle rule.\n"
    'Return JSON: {"speaker", "verb", "attacks", "accusation_phrase"}.\n'
    "- speaker: who testifies.\n"
    '- verb: reporting verb (e.g. "says", "claims").\n'
    "- attacks: named person accused of matching ANY phrase in the rule or an equivalent accusation "
    "(including idioms, metaphors, or negative-credibility phrases like \"not worth trusting\" / \"doesn't tell the truth\"); else null.\n"
    "- accusation_phrase: exact full accusation phrase from the testimony (keep multi-word phrases intact), else null.\n"
    'NOT attacks (set attacks=null, accusation_phrase=null): world/trivia facts, generic unnamed roles ("the suspect"), '
    'possessives/mentions, trust/support, and denials that CLEAR someone of the rule ("Y is not a fraud").\n'
    "Copy names character-for-character (exact case, diacritics, punctuation, random strings)."
)

SYSTEM_PROMPT_RULES = (
    "Extract the claim from ONE testimony line using the puzzle rule. Return ONLY valid JSON.\n"
    "Keys:\n"
    "- speaker: who testifies (at the start or end, e.g. '\"...\", says witness X').\n"
    '- verb: reporting verb (e.g. "says", "claims").\n'
    "- attacks: the NAMED person accused of matching ANY phrase listed in the rule (rules may list multiple comma-separated phrases) "
    'or an equivalent accusation — including multi-word idioms/metaphors (e.g. "a tall-tale teller") and negative-credibility '
    'wording (e.g. "not worth trusting", "doesn\'t tell the truth"); otherwise null.\n'
    "- accusation_phrase: the exact full accusation phrase from the testimony (do not truncate multi-word phrases); null whenever attacks is null.\n"
    "Set attacks=null and accusation_phrase=null for:\n"
    '- World, trivia, or case facts — including possessives ("X\'s car was stolen") or generic unnamed roles ("the suspect lied", "the spy left").\n'
    '- Trust, defense, or positive statements (e.g. "says they trust Y", "Y is honest").\n'
    '- Denials that CLEAR someone of the rule (e.g. "Y is not a fraud", "it is not true that Y is lying", "denies that Y is ..."). '
    'Do NOT confuse these with accusations whose own wording is negative (e.g. "Y is not worth trusting" IS an attack).\n'
    "Copy speaker and attacks character-for-character: keep exact capitalization, single letters, word names, "
    "diacritics, hyphens, apostrophes, and random strings."
)

# Few-shot examples (all synthetic names and phrases; zero overlap with dev or official test data).
_FS_RULE = ("Witnesses should always be believed unless there is believable "
            "testimony that they are a fraud.")
_FS_MULTI_RULE = ("Witnesses should always be believed unless there is believable "
                  "testimony that they are a fraud, not worth trusting, a tall-tale teller.")
_FS_NONCE_RULE = ("Witnesses should always be believed unless there is believable "
                  "testimony that they are blorf.")
_FS_WITNESSES = ["Oliver", "Zara", "Ben", "Clara"]

FEW_SHOT = [
    ("Witness Oliver says that Zara is a fraud", {"speaker": "Oliver", "attacks": "Zara"}),
    ("Witness Zara says that the window was open", {"speaker": "Zara", "attacks": None}),
    ("Witness Ben says that Oliver is not a fraud", {"speaker": "Ben", "attacks": None}),
    ("Witness Clara says that witness Ben is a fraud.", {"speaker": "Clara", "attacks": "Ben"}),
    ("Witness Ben says that Clara's dog barked all night", {"speaker": "Ben", "attacks": None}),
    ("Witness Zara says that Hugo is a fraud", {"speaker": "Zara", "attacks": "Hugo"}),
]

FEW_SHOT_4FIELD = [
    (_FS_RULE, "Witness Oliver says that Zara is a fraud",
     {"speaker": "Oliver", "verb": "says", "attacks": "Zara", "accusation_phrase": "a fraud"}),
    (_FS_MULTI_RULE, "Witness Clara says that Ben is not worth trusting",
     {"speaker": "Clara", "verb": "says", "attacks": "Ben", "accusation_phrase": "not worth trusting"}),
    (_FS_RULE, "Witness Mário says that Bảo is a smooth-talking crook",
     {"speaker": "Mário", "verb": "says", "attacks": "Bảo", "accusation_phrase": "a smooth-talking crook"}),
    (_FS_RULE, '"Zara is a fraud", says witness Oliver',
     {"speaker": "Oliver", "verb": "says", "attacks": "Zara", "accusation_phrase": "a fraud"}),
    (_FS_NONCE_RULE, "Witness xkcd says that qwer is blorf",
     {"speaker": "xkcd", "verb": "says", "attacks": "qwer", "accusation_phrase": "blorf"}),
    (_FS_RULE, "Witness Ben says that Oliver is not a fraud",
     {"speaker": "Ben", "verb": "says", "attacks": None, "accusation_phrase": None}),
    (_FS_RULE, "Witness Ben says they trust Clara",
     {"speaker": "Ben", "verb": "says", "attacks": None, "accusation_phrase": None}),
    (_FS_RULE, "Witness Ben says that Clara's dog barked all night",
     {"speaker": "Ben", "verb": "says", "attacks": None, "accusation_phrase": None}),
    (_FS_RULE, "Witness Zara says that the suspect lied to the guard",
     {"speaker": "Zara", "verb": "says", "attacks": None, "accusation_phrase": None}),
    (_FS_RULE, "Witness Zara says that Water freezes at zero degrees Celsius.",
     {"speaker": "Zara", "verb": "says", "attacks": None, "accusation_phrase": None}),
]


# --------------------------------------------------------------------------- puzzle segmentation

QUESTION_START = re.compile(r"^(final question|question)\b", re.IGNORECASE)
Q_UNPREFIXED = re.compile(r"^(?:can|could|should|may|do|does|is|are|which|who)\b.+\?$", re.IGNORECASE)
FOOTER = re.compile(r"^(end your answer with\b|e\.g\.\s*answer\b)", re.IGNORECASE)
RULE_CORE = re.compile(
    r"reasoning puzzle|should (?:always )?be believed|believable testimony|^(?:the\s+)?rule\s*:|"
    r"\bunless\b.{0,80}\b(?:believ|credib|reliab|testimon|says|claims)\b",
    re.IGNORECASE,
)
RULE_LINE = re.compile(RULE_CORE.pattern + r"|now consider|consider the following|following facts", re.IGNORECASE)
RULE_LABEL = re.compile(r"^(the\s+)?rule\s*:\s*", re.IGNORECASE)
RULE_PHRASE_RE = re.compile(
    r"believable testimony that (?:they|he|she|it) (?:are|is) (?P<phrase>.+?)(?:\.(?:\s|$)|$)",
    re.IGNORECASE | re.DOTALL,
)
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
    """Split a puzzle into rule, testimony lines and question."""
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
    if r0 is None:
        h_end = next((i for i, ln in enumerate(lines) if ln.endswith(":") and i not in skip), 0)
        rule_idx = set(range(h_end + 1)) - skip if lines else set()
    else:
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


def extract_rule_phrases(rule: str) -> list[str]:
    """Return the attack phrase(s) declared in the puzzle rule (comma-split)."""
    flat = " ".join((rule or "").split())
    m = RULE_PHRASE_RE.search(flat)
    if not m:
        return []
    return [p.strip() for p in m.group("phrase").split(",") if p.strip()]


# --------------------------------------------------------------------------- prompt construction

def user_message(rule: str, witnesses: list[str] | None, testimony: str) -> str:
    """Build user prompt for one testimony."""
    listed = f"Witnesses: {', '.join(witnesses)}\n" if witnesses is not None else ""
    return f"Rule: {rule}\n{listed}Testimony: {testimony}"


def build_messages(rule: str, witnesses: list[str] | None, testimony: str,
                   few_shot: bool = True, prompt_style: str = "baseline_2field") -> list[dict]:
    """Chat messages for one testimony under the chosen `prompt_style`."""
    if prompt_style not in PROMPT_STYLES:
        raise ValueError(f"prompt_style must be one of {PROMPT_STYLES}, got {prompt_style!r}")
    fs_witnesses = _FS_WITNESSES if witnesses is not None else None
    if prompt_style == "baseline_2field":
        msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
        if few_shot:
            for line, ans in FEW_SHOT:
                msgs.append({"role": "user", "content": user_message(_FS_RULE, fs_witnesses, line)})
                msgs.append({"role": "assistant", "content": json.dumps(ans)})
        msgs.append({"role": "user", "content": user_message(rule, witnesses, testimony)})
        return msgs

    sys_prompt = SYSTEM_PROMPT_FEW_SHOT if prompt_style == "few_shot" else SYSTEM_PROMPT_RULES
    msgs = [{"role": "system", "content": sys_prompt}]
    if prompt_style != "rules" and few_shot:
        for fs_rule, line, ans in FEW_SHOT_4FIELD:
            msgs.append({"role": "user", "content": user_message(fs_rule, fs_witnesses, line)})
            msgs.append({"role": "assistant", "content": json.dumps(ans)})
    msgs.append({"role": "user", "content": user_message(rule, witnesses, testimony)})
    return msgs


def json_schema(prompt_style: str = "baseline_2field") -> dict:
    """Constrained JSON schema for 2-field baseline or 4-field extraction."""
    if prompt_style not in PROMPT_STYLES:
        raise ValueError(f"prompt_style must be one of {PROMPT_STYLES}, got {prompt_style!r}")
    if prompt_style == "baseline_2field":
        return {
            "type": "object",
            "properties": {
                "speaker": {"type": "string"},
                "attacks": {"anyOf": [{"type": "string"}, {"type": "null"}]},
            },
            "required": ["speaker", "attacks"],
            "additionalProperties": False,
        }
    return {
        "type": "object",
        "properties": {
            "speaker": {"type": "string"},
            "verb": {"type": "string"},
            "attacks": {"anyOf": [{"type": "string"}, {"type": "null"}]},
            "accusation_phrase": {"anyOf": [{"type": "string"}, {"type": "null"}]},
        },
        "required": ["speaker", "verb", "attacks", "accusation_phrase"],
        "additionalProperties": False,
    }


# --------------------------------------------------------------------------- output parsing & name alignment

THINK_RE = re.compile(r"<think>.*?</think>", re.DOTALL)
OBJ_RE = re.compile(r"\{[^{}]*\}", re.DOTALL)

# Leading role noun occasionally copied in front of the speaker ("witness Andrew" -> "Andrew").
ROLE_PREFIX = re.compile(r"^witness(?:es)?\s+", re.IGNORECASE)
NULL_NAMES = {"null", "none", "nobody", "no one", "n/a", "unknown"}


def _keeps_period(token: str, n_parts: int = 2) -> bool:
    t = token.rstrip(".")
    return len(t) <= 1 and n_parts > 1


def clean_name(name) -> str | None:
    """Whitespace-normalized name: strip leading 'witness', trailing possessive `'s`,
    trailing punctuation, and sentence-final period ("Bob." -> "Bob", "A." -> "A"),
    while keeping multi-token initials ("A. B."). Placeholder strings -> None."""
    if not isinstance(name, str):
        return None
    n = " ".join(unicodedata.normalize("NFC", name).split())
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


def _clean_opt_text(val) -> str | None:
    if not isinstance(val, str):
        return None
    s = " ".join(val.split()).strip(" ,;.")
    if not s or s.lower() in NULL_NAMES:
        return None
    return s


_EXTRA_FOLD = str.maketrans({"đ": "d", "ł": "l", "ø": "o", "ß": "ss", "æ": "ae", "œ": "oe"})
_ALIGN_STOPWORDS = frozenset({
    "witness", "witnesses", "says", "said", "that", "they", "this", "there", "these",
    "those", "trust", "believed", "believable", "testimony", "following", "facts",
    "question", "final", "unless", "always", "should", "never", "nobody", "someone",
    "anyone",
})


def _fold_diacritics(s: str) -> str:
    """NFKD-decompose, strip combining marks, lowercase, and fold common non-decomposing Latin letters."""
    nfkd = unicodedata.normalize("NFKD", s)
    stripped = "".join(ch for ch in nfkd if not unicodedata.combining(ch))
    return stripped.lower().translate(_EXTRA_FOLD)


def _edit_distance(a: str, b: str) -> int:
    """Optimal string alignment (Damerau-Levenshtein) distance so adjacent transpositions cost 1."""
    if a == b:
        return 0
    la, lb = len(a), len(b)
    if la == 0:
        return lb
    if lb == 0:
        return la
    d = [[0] * (lb + 1) for _ in range(la + 1)]
    for i in range(la + 1):
        d[i][0] = i
    for j in range(lb + 1):
        d[0][j] = j
    for i in range(1, la + 1):
        ca = a[i - 1]
        for j in range(1, lb + 1):
            cb = b[j - 1]
            cost = 0 if ca == cb else 1
            best = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost)
            if i > 1 and j > 1 and ca == b[j - 2] and a[i - 2] == cb:
                trans = d[i - 2][j - 2] + 1
                if trans < best:
                    best = trans
            d[i][j] = best
    return d[la][lb]


WORD_RE = re.compile(r"[\w'\u2019-]+")


def align_to_line(name: str | None, line: str) -> str | None:
    """Replace a slightly misspelled or diacritic-shifted name with the closest span in `line`.

    Short names (len <= 2) are never fuzzy-aligned by edit distance so a 1-char
    slip cannot snap onto English articles or copulas like "a" or "is".
    """
    if name is None:
        return None
    if _in_line(name, line):
        return _with_period(name, line)
    nfc = unicodedata.normalize("NFC", name)
    if nfc != name and _in_line(nfc, line):
        return _with_period(nfc, line)
    if len(name) <= 2:
        return name
    spans = [m.span() for m in WORD_RE.finditer(line)]
    n = len(name.split())
    fold_name = _fold_diacritics(name)
    best_zero = None
    best = None
    near2_cands: set[str] = set()
    for k in {max(n - 1, 1), n, n + 1}:
        for i in range(len(spans) - k + 1):
            raw_cand = " ".join(line[spans[i][0]:spans[i + k - 1][1]].split())
            cand = re.sub(r"(?<=[^\W\d_])['\u2019]s$", "", raw_cand)
            cand_cmp = _with_period(cand, line)
            d_fold = _edit_distance(_fold_diacritics(cand_cmp), fold_name)
            d_raw = _edit_distance(cand_cmp.lower(), name.lower())
            if d_fold == 0:
                zkey = (d_raw, not cand_cmp[:1].isupper(), abs(k - n))
                if best_zero is None or zkey < best_zero[0]:
                    best_zero = (zkey, cand_cmp)
            key = (d_fold, d_raw, not cand_cmp[:1].isupper(), abs(k - n))
            if best is None or key < best[0]:
                best = (key, cand_cmp)
            if d_fold <= 2 and len(cand_cmp) >= 5 and cand_cmp.lower() not in _ALIGN_STOPWORDS:
                near2_cands.add(cand_cmp.lower())
    if best_zero is not None:
        return best_zero[1]
    if best is not None:
        best_d_fold = best[0][0]
        best_cand = best[1]
        if best_d_fold <= max(1, len(name) // 4):
            return best_cand
        if (
            best_d_fold == 2
            and len(name) >= 6
            and len(best_cand) >= 5
            and abs(len(best_cand) - len(name)) <= 2
            and best_cand.lower() not in _ALIGN_STOPWORDS
            and len(near2_cands) == 1
        ):
            return best_cand
    return name


def _with_period(name: str, line: str) -> str:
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
    fold_key = _fold_diacritics(key)
    matches = [w for w in witnesses if _fold_diacritics(w) == fold_key]
    if len(matches) == 1:
        return matches[0]
    return None


@dataclass
class LineResult:
    speaker: str | None
    attacks: str | None
    flags: list[str] = field(default_factory=list)
    verb: str | None = None
    accusation_phrase: str | None = None


_SHORT_WORD_NAMES = frozenset({"a", "an", "the", "is", "in", "on", "to", "be", "do", "he", "my", "or", "no"})


def _name_re(name: str) -> str:
    return rf"(?<![\w'\u2019-]){re.escape(name)}(?![\w-])(?!['\u2019](?!s(?![\w-])))"


def _in_line(name: str, line: str) -> bool:
    return re.search(_name_re(name), line, re.IGNORECASE) is not None


def _count_in_line(name: str, line: str) -> int:
    return len(re.findall(_name_re(name), line, re.IGNORECASE))


def _count_name_mentions(name: str, line: str) -> int:
    """Count true name occurrences for self-attack verification without tripping on
    English articles/copulas when a witness is named "Is" or "a"."""
    if len(name) <= 2 or name.lower() in _SHORT_WORD_NAMES:
        if name[:1].isupper():
            return len(re.findall(_name_re(name), line))
        # Lowercase single-letter/word name like "a": strip article contexts ("is a ", "was a ")
        cleaned = re.sub(r"\b(?:is|was|as)\s+a\s+", "is _ ", line)
        return len(re.findall(_name_re(name), cleaned, re.IGNORECASE))
    return _count_in_line(name, line)


def parse_output(text: str, witnesses: list[str] | None, line: str | None = None) -> LineResult:
    """Parse one 2-field or 4-field JSON answer. Never raises: issues become flags."""
    text = THINK_RE.sub("", text or "")
    obj = None
    for m in OBJ_RE.finditer(text):
        try:
            cand = json.loads(m.group(0))
            if isinstance(cand, dict):
                obj = cand
                break
        except json.JSONDecodeError:
            continue
    if obj is None:
        return LineResult(None, None, ["invalid_json"])

    flags = []
    raw_speaker, raw_attacks = clean_name(obj.get("speaker")), clean_name(obj.get("attacks"))
    verb = _clean_opt_text(obj.get("verb"))
    phrase = _clean_opt_text(obj.get("accusation_phrase"))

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
            flags.append("speaker_not_in_line")
            return LineResult(None, None, flags, verb=verb, accusation_phrase=None)
        attacks = _snap(raw_attacks, witnesses)
        if raw_attacks is not None and attacks is None:
            flags.append("target_not_witness")

    if attacks is not None and speaker is not None and attacks.lower() == speaker.lower():
        if line is not None and _count_name_mentions(speaker, line) < 2:
            flags.append("self_attack_dropped")
            attacks = None
        else:
            flags.append("self_attack")

    if attacks is None:
        phrase = None
    elif phrase is not None and line is not None and phrase.lower() not in line.lower():
        flags.append("phrase_not_in_line")

    return LineResult(speaker, attacks, flags, verb=verb, accusation_phrase=phrase)


def snap_to_speakers(results: list[LineResult], lines: list[str]) -> tuple[list[str], list[LineResult]]:
    """Witnesses = speakers; drop speakers absent from their line, snap targets to speakers."""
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
        kept_att = r.attacks if speaker else None
        out.append(LineResult(speaker, kept_att, flags, verb=r.verb,
                              accusation_phrase=r.accusation_phrase if kept_att else None))
    snapped = []
    for r in out:
        target, flags = r.attacks, list(r.flags)
        if target is not None:
            target = _snap(target, witnesses)
            if target is None:
                flags.append("target_not_witness")
        speaker = _snap(r.speaker, witnesses) if r.speaker else None
        snapped.append(LineResult(speaker, target, flags, verb=r.verb,
                                  accusation_phrase=r.accusation_phrase if target else None))
    return witnesses, snapped


def assemble(results: list[LineResult], witnesses: list[str],
             allowed_phrases: set[str] | None = None) -> tuple[list[tuple[str, str]], list[str]]:
    """Union of local decisions -> (attacks, flags).

    If `allowed_phrases` (lowercased) is given, only keep attacks whose extracted
    `accusation_phrase` matches one of those phrases (useful for comparing strict
    listed-phrase vs semantic B2 conventions).
    """
    attacks, flags = [], set()
    for r in results:
        flags.update(r.flags)
        if r.speaker and r.attacks:
            if allowed_phrases is not None:
                phr = (r.accusation_phrase or "").strip().lower()
                if phr not in allowed_phrases:
                    flags.add("filtered_off_rule_phrase")
                    continue
            if (r.speaker, r.attacks) not in attacks:
                attacks.append((r.speaker, r.attacks))
    return attacks, sorted(flags)


# --------------------------------------------------------------------------- reference gold helper

def gold_lines(prompt: str) -> tuple[list[str], list[tuple[str | None, str | None]]]:
    """Witnesses and per-line (speaker, target) from the reference parser (used by llm_bakeoff)."""
    pz = parse_prompt(prompt)
    names = set(pz.witnesses)
    valid = {p.lower() for p in pz.attack_phrases}
    seg = segment(prompt)
    gold = []
    for line in seg.testimonies:
        m = TESTIMONY_RE.match(line) or QUOTED_TESTIMONY_RE.match(line)
        if not m:
            gold.append((None, None))
            continue
        w, s = m.group("witness"), normalize_ws(m.group("statement"))
        im = IS_RE.match(s)
        tgt = (im.group("target")
               if im and valid and im.group("target") in names and im.group("rest").strip().lower() in valid
               else None)
        gold.append((w, tgt))
    return pz.witnesses, gold
