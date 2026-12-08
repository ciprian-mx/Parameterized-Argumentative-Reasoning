"""Stress suite (Roadmap A4b, stage 1): shifts we did NOT design the system for.

The OOD sets (`ood.py`) imitate the variations announced by the organizers, and the
system already scores 1.000 on them. This suite looks for where it breaks. Each axis
puts one component under pressure; `combo` stacks several shifts at once. Every
puzzle is built from a known graph (a dev puzzle, or a generated one), so the gold
answers come from the grounded solver.

    S1  nonce        invented attack word, defined only by the rule; invented verbs
    S2  multiline    several testimonies per line, or one paragraph     -> segmentation
    S3  layout       numbered / bulleted lists, no ':' after the header,
                     question before the facts, rule after the facts    -> segmentation
    S4  multitarget  "X says that A is lying, and so is B"              -> one attack per line
    S5  coref        "She also says that ..."                           -> no context per line
    S6  negation     "denies that", "it is not true that", "it is false that"
    S7  content      "Y's testimony is false", "Y lied"                 -> attacks on content
    S8  questions    question about a witness; same statement from two witnesses;
                     unusual question wording                           -> Task 1 matching
    S9  cycles       cycles and self-attacks                            -> semantics
    S10 huge         500-1,000 witnesses                                -> scale, context
    S11 hardnames    titles, initials, diacritics, lower-case names
    S12 vocabulary   "sources", "experts", "agents" instead of witnesses
    S13 combo        3 of the above at once

Gold conventions (decisions D15-D17 in notes/decisions.md):
  * a claim that someone lied / that their testimony is false is an attack on them;
  * a statement made by several witnesses is believable if ANY of them is believed;
  * self-attacks and cycles follow grounded semantics (UNDEC = not believed).
"""
from __future__ import annotations

import random
import re
from dataclasses import dataclass, field

from .ood import EXTRA_NAMES, Case, case_from_row
from .solver import answer_multi_label, believed

AXES = ("nonce", "multiline", "layout", "multitarget", "coref", "negation", "content",
        "questions", "cycles", "huge", "hardnames", "vocabulary", "combo",
        # crazy tier (Sergiu: "take the difficulty up a good notch")
        "alien", "reported", "narrative", "noise", "decoys", "mega")

NONCE_PHRASES = ["blorfish", "a zibbler", "quantly", "snorvish", "a glimmerkin", "trevulous", "a wumple"]
NONCE_VERBS = ["glimmers", "vorps", "trindles", "zorks", "plimbs", "skrees"]
DENIALS = ["Witness {n} denies that {t} is {p}", "Witness {n} says that it is not true that {t} is {p}",
           "Witness {n} says that it is false that {t} is {p}", "Witness {n} rejects the claim that {t} is {p}"]
CONTENT = ["{s} says that {t}'s testimony is false", "{s} says that {t} lied",
           "{s} says that everything {t} said is untrue", "{s} says that {t} is not telling the truth"]
PRONOUNS = ["She also says that", "He also says that", "They also say that", "The same witness also says that"]
HARD_FIRST = ["Ștefan", "Zoë", "Björn", "Chloé", "Ion-Andrei", "María José", "Ngozi", "Søren", "Anaïs", "Đorđe",
              "Mihaela", "José", "Renée", "Łukasz", "Siobhán", "Nuño", "Ayşe", "Thảo"]
HARD_LAST = ["O'Neil", "Popescu", "Müller", "Dąbrowski", "Ó Briain", "van der Berg", "Nguyễn", "Ionescu"]
NOUNS = [("source", "sources"), ("expert", "experts"), ("agent", "agents"), ("informant", "informants")]
ODD_QUESTIONS = ["Final question: based on the believable testimony, is it the case that {stmt}?",
                 "Final question: should we accept that {stmt}?",
                 "Final question: {Stmt}. Is this believable?"]


@dataclass
class SP:
    """A stress puzzle under construction."""
    witnesses: list[str]
    attacks: list[tuple[str, str]]
    utts: list[tuple[str, str]]            # (speaker, sentence without final period), display order
    phrase: str
    stmt: str                              # the statement Task 1 asks about
    stmt_speakers: list[str]
    noun: tuple[str, str] = ("witness", "witnesses")
    query_witness: str | None = None       # Task 1 asks about a witness instead of a statement
    q_template: str = "Final question: can we believe that {stmt}?"
    layout: str = "lines"
    flags: list[str] = field(default_factory=list)


def base(case: Case) -> SP:
    tgt = {}
    for a, t in case.attacks:
        tgt.setdefault(a, []).append(t)
    utts = []
    for w in case.witnesses:
        if w in tgt:
            utts.append((w, f"Witness {w} says that {tgt[w][0]} is {case.phrase}"))
        else:
            utts.append((w, f"Witness {w} says that {case.facts[w]}"))
    return SP(list(case.witnesses), list(case.attacks), utts, case.phrase,
              case.facts[case.queried], [case.queried])


def _cap(s: str) -> str:
    return s[:1].upper() + s[1:]


PRONOUN_LINE = re.compile(r"^(she|he|they|the same (?:witness|source|expert|agent|informant)) also", re.I)


def _is_pronoun(s: str) -> bool:
    return PRONOUN_LINE.match(s.strip()) is not None


def _insert(sp: SP, rng, item: tuple) -> None:
    """Insert a sentence at a random place, but never between a sentence and the pronoun
    sentence that continues it ("He also says ..." must stay right after its speaker)."""
    ok = [i for i in range(len(sp.utts) + 1) if i == len(sp.utts) or not _is_pronoun(sp.utts[i][1])]
    sp.utts.insert(rng.choice(ok), item)


def _blocks(utts: list) -> list[list[int]]:
    """Sentence indices grouped so a pronoun sentence moves together with the one before it."""
    out: list[list[int]] = []
    for i, (_, u) in enumerate(utts):
        if out and _is_pronoun(u):
            out[-1].append(i)
        else:
            out.append([i])
    return out


def render(sp: SP, rng: random.Random) -> dict:
    noun, nouns = sp.noun
    rule = (f"The following is a reasoning puzzle. {_cap(nouns)} should always be believed unless there is "
            f"believable testimony that they are {sp.phrase}.")
    order = list(range(len(sp.utts)))
    blocks = _blocks(sp.utts)
    rng.shuffle(blocks)          # the official binary prompts list the facts in another order
    order_b = [i for b in blocks for i in b]
    if sp.query_witness:
        q_bin = f"Final question: can we believe {noun} {sp.query_witness}?"
    else:
        q_bin = sp.q_template.format(stmt=sp.stmt, Stmt=_cap(sp.stmt))
    q_multi = f"Final question: which {nouns} can be believed?"

    def body(idx):
        sents = [sp.utts[i][1] for i in idx]
        if sp.layout == "paragraph":
            return ". ".join(sents) + "."
        if sp.layout == "multi":
            out, k = [], 0
            while k < len(sents):
                n = rng.choice([2, 3])
                out.append("; ".join(sents[k:k + n]) + ".")
                k += n
            return "\n".join(out)
        if sp.layout == "numbered":
            return "\n".join(f"{i}. {s}" for i, s in enumerate(sents, 1))
        if sp.layout == "bullets":
            return "\n".join(f"- {s}" for s in sents)
        return "\n".join(sents)

    def prompt(idx, q):
        b = body(idx)
        if sp.layout == "no_colon":
            return f"{rule} Consider the following facts.\n\n{b}\n\n{q}"
        if sp.layout == "question_first":
            return f"{rule}\n\n{q}\n\nThe facts are:\n{b}"
        if sp.layout == "rule_after":
            return f"Consider the following facts:\n\n{b}\n\nRule: {rule}\n\n{q}"
        return f"{rule} Now consider the following facts:\n\n{b}\n\n{q}"

    labels_in = set(believed(sp.witnesses, sp.attacks))
    if sp.query_witness:
        binary = "yes" if sp.query_witness in labels_in else "no"
    else:
        binary = "yes" if any(w in labels_in for w in sp.stmt_speakers) else "no"
    return {"binary_prompt": prompt(order_b, q_bin), "multi_label_prompt": prompt(order, q_multi),
            "binary": binary, "multi_label": answer_multi_label(sp.witnesses, sp.attacks),
            "gold": {"witnesses": sp.witnesses, "attacks": [list(a) for a in sp.attacks],
                     # each sentence with its speaker (None = not a testimony), for auditing
                     "utterances": [[w, u] for w, u in sp.utts],
                     # display order of the sentences in each prompt (indices into utterances)
                     "order_binary": order_b, "order_multi": order,
                     "stmt": sp.stmt, "stmt_speakers": sp.stmt_speakers, "query_witness": sp.query_witness,
                     "layout": sp.layout, "noun": sp.noun[0], "flags": sp.flags}}


# --------------------------------------------------------------------------- transforms

def _reaches(src: str, dst: str, attacks: list[tuple[str, str]]) -> bool:
    nxt = {}
    for a, t in attacks:
        nxt.setdefault(a, []).append(t)
    seen, stack = set(), [src]
    while stack:
        x = stack.pop()
        if x == dst:
            return True
        if x not in seen:
            seen.add(x)
            stack.extend(nxt.get(x, []))
    return False


def _fresh(rng, sp: SP, n: int) -> list[str]:
    # not a witness, and not a name the text already uses (a distractor "Cosmin is a spy"
    # would turn into a real attack on the new witness)
    taken = set(sp.witnesses) | {x for _, u in sp.utts for x in re.findall(r"[A-Z][\w'-]*", u)}
    return rng.sample([x for x in EXTRA_NAMES if x not in taken], n)


def t_nonce(sp: SP, rng) -> SP:
    """Invented attack word and reporting verbs. The rule's phrase is replaced wherever a
    sentence uses it (attacks with one or several targets, pronoun sentences, denials,
    decoys, distractors), so no sentence keeps an English phrase the rule no longer
    declares; the queried statement stays as the question asks it."""
    old, new = sp.phrase, rng.choice(NONCE_PHRASES)
    pat = re.compile(rf"\b(is|are|was|were|be) {re.escape(old)}(?![\w-])")
    utts = []
    for w, s in sp.utts:
        s = s.replace(" says that ", f" {rng.choice(NONCE_VERBS)} that ", 1)
        if not s.endswith(f" that {sp.stmt}"):
            s = pat.sub(lambda m: f"{m.group(1)} {new}", s)
        utts.append((w, s))
    sp.utts, sp.phrase = utts, new
    return sp


def t_multitarget(sp: SP, rng) -> SP:
    attackers = [a for a, _ in sp.attacks]
    rng.shuffle(attackers)
    done = 0
    for w in attackers:
        if done == 3:
            break
        t1 = next(t for a, t in sp.attacks if a == w)
        cands = [x for x in sp.witnesses if x not in (w, t1) and not _reaches(x, w, sp.attacks)]
        if not cands:
            continue
        t2 = rng.choice(cands)
        tmpl = rng.choice(["{a} is {p}, and so is {b}", "{a} is {p} and that {b} is {p} too"])
        # rewrite only the sentence that carries the attack on t1 (after `coref` the witness
        # also has a fact sentence, which must stay), keeping its frame ("He also says")
        k = next((i for i, (s, u) in enumerate(sp.utts) if s == w and u.endswith(f"{t1} is {sp.phrase}")), None)
        if k is None:
            continue
        sp.attacks.append((w, t2))
        frame = sp.utts[k][1].split(" that ", 1)[0]
        sp.utts[k] = (w, f"{frame} that " + tmpl.format(a=t1, b=t2, p=sp.phrase))
        done += 1
    return sp


def t_coref(sp: SP, rng, facts_pool: list[str]) -> SP:
    attackers = list(dict.fromkeys(a for a, _ in sp.attacks))
    rng.shuffle(attackers)
    chosen = set(attackers[:5])
    pool = [f for f in facts_pool if f != sp.stmt]
    utts = []
    for w, s in sp.utts:
        if w in chosen:
            utts.append((w, f"Witness {w} says that {rng.choice(pool)}"))
            rest = s.split(" that ", 1)[1]   # after any reporting verb (invented ones too)
            utts.append((w, f"{rng.choice(PRONOUNS)} {rest}"))
        else:
            utts.append((w, s))
    sp.utts = utts
    return sp


def t_negation(sp: SP, rng) -> SP:
    for n in _fresh(rng, sp, rng.randint(3, 6)):
        t = rng.choice(sp.witnesses)
        sp.witnesses.append(n)
        _insert(sp, rng, (n, rng.choice(DENIALS).format(n=n, t=t, p=sp.phrase)))
    return sp


def t_content(sp: SP, rng) -> SP:
    old = sp.phrase
    tgt = dict(sp.attacks)
    pat = re.compile(rf"\b(is|are|was|were|be) {re.escape(old)}(?![\w-])")
    utts = []
    for w, s in sp.utts:
        if w in tgt:
            utts.append((w, rng.choice(CONTENT).format(s=f"Witness {w}", t=tgt[w])))
        elif not s.endswith(f" that {sp.stmt}"):
            utts.append((w, pat.sub(lambda m: f"{m.group(1)} lying", s)))
        else:
            utts.append((w, s))
    sp.utts = utts
    sp.phrase = "lying"
    return sp


def t_questions(sp: SP, rng) -> SP:
    kind = rng.choice(["witness", "duplicate", "wording"])
    tgt = dict(sp.attacks)
    others = [w for w in sp.witnesses if w not in tgt and w not in sp.stmt_speakers]
    if kind == "duplicate" and others:
        f = rng.choice(others)
        sp.utts = [(w, f"Witness {w} says that {sp.stmt}" if w == f else s) for w, s in sp.utts]
        sp.stmt_speakers = sp.stmt_speakers + [f]
        sp.flags.append("q_duplicate")
    elif kind == "witness":
        sp.query_witness = rng.choice(sp.witnesses)
        sp.flags.append("q_witness")
    else:
        sp.q_template = rng.choice(ODD_QUESTIONS)
        sp.flags.append("q_wording")
    return sp


def t_cycles(sp: SP, rng) -> SP:
    if rng.random() < 0.4:
        (s,) = _fresh(rng, sp, 1)
        sp.witnesses.append(s)
        sp.attacks.append((s, s))
        _insert(sp, rng, (s, f"Witness {s} says that {s} is {sp.phrase}"))
        sp.flags.append("self_attack")
    else:
        k = rng.choice([2, 3])
        cyc = _fresh(rng, sp, k)
        victim = rng.choice(sp.witnesses)
        sp.witnesses.extend(cyc)
        for i, c in enumerate(cyc):
            sp.attacks.append((c, cyc[(i + 1) % k]))
            _insert(sp, rng, (c, f"Witness {c} says that {cyc[(i + 1) % k]} is {sp.phrase}"))
        # one cycle member also attacks an existing witness: that witness becomes undecided
        sp.attacks.append((cyc[0], victim))
        sp.utts = [(w, f"Witness {w} says that {cyc[1]} is {sp.phrase}, and so is {victim}" if w == cyc[0] else s)
                   for w, s in sp.utts]
        sp.flags.append(f"cycle_{k}")
    return sp


def t_hardnames(sp: SP, rng) -> SP:
    lower = rng.random() < 0.3
    new, taken = {}, set()
    for w in sp.witnesses:
        style = rng.choice(["title", "initials", "diacritics", "diacritics"])
        tries = 0
        while True:
            tries += 1
            if tries % 50 == 0:   # this style has run out of new names: try another one
                style = rng.choice(["title", "initials", "diacritics"])
            if style == "title":
                n = f"{rng.choice(['Dr.', 'Prof.', 'Mrs.', 'Mr.'])} {w} {rng.choice(HARD_LAST)}"
            elif style == "initials":
                n = f"{w[0]}. {rng.choice('ABCDEFGHJKLMNPRSTW')}. {rng.choice(HARD_LAST)}"
            else:
                n = f"{rng.choice(HARD_FIRST)} {rng.choice(HARD_LAST)}"
            n = n.lower() if lower else n
            if n not in taken and not any(_nested(n, t) for t in taken):
                break
        taken.add(n)
        new[w] = n
    _rename(sp, new)
    sp.flags.append("lowercase" if lower else "mixedcase")
    return sp


def _nested(a: str, b: str) -> bool:
    """True if one name occurs inside the other as whole words ("José O'Neil" in "María José O'Neil")."""
    def inside(x, y):
        return re.search(rf"(?<![\w-]){re.escape(x.lower())}(?![\w-])", y.lower()) is not None
    return inside(a, b) or inside(b, a)


def _rename(sp: SP, new: dict[str, str]) -> None:
    """Rename witnesses everywhere (whole-word, longest names first)."""
    pat = re.compile(r"(?<![\w-])(" + "|".join(sorted(map(re.escape, new), key=len, reverse=True)) + r")(?![\w-])")
    sp.utts = [(new.get(w, w), pat.sub(lambda m: new[m.group(1)], s)) for w, s in sp.utts]
    sp.witnesses = [new[w] for w in sp.witnesses]
    sp.attacks = [(new[a], new[t]) for a, t in sp.attacks]
    sp.stmt_speakers = [new[w] for w in sp.stmt_speakers]
    if sp.query_witness:
        sp.query_witness = new[sp.query_witness]


def t_vocabulary(sp: SP, rng) -> SP:
    sp.noun = rng.choice(NOUNS)
    cap = _cap(sp.noun[0])
    verb = rng.choice(["says", "claims", "reports"])
    sp.utts = [
        (w, s.replace("Witness ", f"{cap} ", 1)
             .replace("The same witness ", f"The same {sp.noun[0]} ", 1)
             .replace(" says that ", f" {verb} that ", 1))
        for w, s in sp.utts
    ]
    return sp


def huge_case(rng, names: list[str], facts: list[str], phrases: list[str]) -> Case:
    n = rng.randint(500, 1000)
    pool = rng.sample(names, n)
    center, rest = pool[0], pool[1:]
    n_extra = rng.randint(5, 20)
    extra, chain_nodes = rest[:n_extra], rest[n_extra:]
    k = rng.choice([1, 2, 3, 4, 6])
    cuts = sorted(rng.sample(range(1, len(chain_nodes)), k - 1)) if k > 1 else []
    attacks = []
    for i, j in zip([0] + cuts, cuts + [len(chain_nodes)]):
        prev = center
        for w in chain_nodes[i:j]:
            attacks.append((w, prev))
            prev = w
    fs = dict(zip([center] + extra, rng.sample(facts, 1 + n_extra)))
    witnesses = pool[:]
    rng.shuffle(witnesses)
    return Case(witnesses, attacks, fs, center, rng.choice(phrases))


# --------------------------------------------------------------------------- crazy tier
# Sergiu: "take the difficulty up a good notch". Each axis stacks harder shifts.

SYLLABLES = ["zor", "bla", "quix", "vem", "tal", "dro", "nik", "sha", "rup", "lio", "fen", "gar", "mox",
             "pel", "tur", "kae", "vos", "jin", "ulm", "bry"]
NOISE_SENTENCES = ["It was raining heavily that evening", "The judge called for silence",
                   "Several reporters were waiting outside", "Nobody objected to this",
                   "The hearing was adjourned for ten minutes", "A phone rang somewhere in the room"]
NARRATIVE = ["Witness {w}, who arrived late, testified that {c}", "Later, witness {w} insisted that {c}",
             "When asked, {w} replied that {c}", "Witness {w} told the court that {c}"]
REPORTED = ["According to {w}, {c}", "{w}'s claim: {c}", "It was {w} who said that {c}",
            '{w} stated: "{C}"', '"{C}," said {w}', "It is claimed by {w} that {c}"]
DECOYS = ["Witness {n} asks whether {t} is {p}", "Witness {n} says that if {t} is {p}, the case collapses",
          "Witness {n} used to think that {t} was {p}, but no longer does",
          "Witness {n} wonders whether {t} is {p}", "Witness {n} would be surprised if {t} were {p}"]
REPORTING_VERBS = {"says", "claims", "reports", "states", *NONCE_VERBS}
LEAD = re.compile(r"^(?:Witness|Source|Expert|Agent|Informant) (?P<w>.+?) (?P<verb>[A-Za-z]+) that (?P<c>.+)$")


def t_alien(sp: SP, rng) -> SP:
    """Invented names (pseudo-words), invented attack word, invented verbs."""
    taken, new = set(), {}
    for w in sp.witnesses:
        while True:
            n = "".join(rng.choice(SYLLABLES) for _ in range(rng.choice([2, 3]))).capitalize()
            if n not in taken and n not in sp.witnesses:
                break
        taken.add(n)
        new[w] = n
    _rename(sp, new)
    return t_nonce(sp, rng)


def _rewrite(sp: SP, rng, templates: list[str]) -> SP:
    utts = []
    for w, s in sp.utts:
        m = LEAD.match(s) if w is not None else None
        # Only neutral reporting verbs are rewritten: "denies that ..." rewritten as
        # "according to X, ..." would turn a denial into an accusation (bug found by the audit).
        if m and m.group("w") == w and m.group("verb") in REPORTING_VERBS:
            c = m.group("c")
            s = rng.choice(templates).format(w=w, c=c, C=_cap(c))
        utts.append((w, s))
    sp.utts = utts
    return sp


def t_reported(sp: SP, rng) -> SP:
    """Speaker before / after / inside the sentence, quotes, passive."""
    return _rewrite(sp, rng, REPORTED)


def t_narrative(sp: SP, rng) -> SP:
    """Testimonies inside narrative paragraphs, with sentences that are not testimonies."""
    sp = _rewrite(sp, rng, NARRATIVE)
    for _ in range(max(2, len(sp.utts) // 5)):
        _insert(sp, rng, (None, rng.choice(NOISE_SENTENCES)))
    sp.layout = "paragraph"
    return sp


# Words that carry the meaning of a sentence (negation, question, retraction, reference):
# a typo there could change the gold label, so noise never touches them.
KEEP_WORDS = {"witness", "that", "asks", "whether", "denies", "true", "false", "rejects", "claim", "used",
              "think", "longer", "does", "wonders", "would", "surprised", "never", "lied", "testimony",
              "untrue", "everything", "also", "same", "they", "says", "said", "says,"}


def _typo(word: str, rng) -> str:
    if len(word) < 4:
        return word
    i = rng.randrange(1, len(word) - 2)
    return word[:i] + word[i + 1] + word[i] + word[i + 2:]


def t_noise(sp: SP, rng) -> SP:
    """Typos in verbs and attack phrases (never in names), shouting, extra spaces."""
    names = {part.strip(".,").lower() for w in sp.witnesses for part in w.split()}   # every part of every name
    utts = []
    for w, s in sp.utts:
        r = rng.random()
        if r < 0.35:
            words = s.split(" ")
            cand = [i for i, x in enumerate(words) if x.isalpha() and x.lower() not in names and len(x) >= 4
                    and x.lower() not in KEEP_WORDS]
            if cand:
                i = rng.choice(cand)
                words[i] = _typo(words[i], rng)
            s = " ".join(words)
        elif r < 0.45:
            s = s.upper()
        elif r < 0.55:   # extra spaces, but never inside a (multi-word) name
            s = s.replace(" that ", "  that  ", 1).replace("Witness ", "Witness   ", 1)
        utts.append((w, s))
    sp.utts = utts
    return sp


def t_decoys(sp: SP, rng) -> SP:
    """Witnesses who mention an accusation without making it: questions, conditionals,
    retracted beliefs. Not attacks (D17)."""
    for n in _fresh(rng, sp, rng.randint(3, 6)):
        t = rng.choice(sp.witnesses)
        sp.witnesses.append(n)
        _insert(sp, rng, (n, rng.choice(DECOYS).format(n=n, t=t, p=sp.phrase)))
    return sp


CRAZY_AXES = ("alien", "reported", "narrative", "noise", "decoys", "mega")


# --------------------------------------------------------------------------- sets

def _mega(sp: SP, rng, facts_pool: list[str]) -> SP:
    """5 shifts at once, applied in a compatible order: graph content, then names,
    then phrasing, then layout."""
    content = rng.sample(["multitarget", "negation", "decoys", "coref"], 2)
    for c in content:
        sp = {"multitarget": lambda x: t_multitarget(x, rng), "negation": lambda x: t_negation(x, rng),
              "decoys": lambda x: t_decoys(x, rng), "coref": lambda x: t_coref(x, rng, facts_pool)}[c](sp)
    naming = rng.choice(["alien", "hardnames"])
    sp = t_alien(sp, rng) if naming == "alien" else t_nonce(t_hardnames(sp, rng), rng)
    phrasing = rng.choice(["reported", "noise", "vocabulary"])
    sp = {"reported": t_reported, "noise": t_noise, "vocabulary": t_vocabulary}[phrasing](sp, rng)
    sp.layout = rng.choice(["numbered", "bullets", "no_colon", "question_first", "paragraph", "multi", "lines"])
    sp.flags.extend(f"mega:{x}" for x in content + [naming, phrasing, sp.layout])
    return sp


def make_axis(axis: str, rows: list[dict], seed: int = 17, n: int = 100) -> list[dict]:
    rng = random.Random(f"{seed}-{axis}")
    cases = [case_from_row(r) for r in sorted(rows, key=lambda r: r["id"])]
    # facts that start with a capital are attack-like distractors naming a non-witness: unsafe to reuse
    facts_pool = sorted({s for c in cases for s in c.facts.values() if not s[:1].isupper()})
    out = []
    if axis == "huge":
        first = sorted({w for c in cases for w in c.witnesses})
        names = sorted({f"{f} {last}" for f in first for last in HARD_LAST[:1] + ["Smith", "Ionescu", "Garcia"]})
        phrases = sorted({c.phrase for c in cases})
        for i in range(min(n, 20)):
            sp = base(huge_case(rng, names, facts_pool, phrases))
            out.append({"id": f"stress-huge-{i:03d}", "axis": axis, **render(sp, rng)})
        return out
    for k, case in enumerate(cases[:n]):
        sp = base(case)
        if axis == "nonce":
            sp = t_nonce(sp, rng)
        elif axis == "multiline":
            sp.layout = rng.choice(["paragraph", "multi"])
        elif axis == "layout":
            sp.layout = rng.choice(["numbered", "bullets", "no_colon", "question_first", "rule_after"])
        elif axis == "multitarget":
            sp = t_multitarget(sp, rng)
        elif axis == "coref":
            sp = t_coref(sp, rng, facts_pool)
        elif axis == "negation":
            sp = t_negation(sp, rng)
        elif axis == "content":
            sp = t_content(sp, rng)
        elif axis == "questions":
            sp = t_questions(sp, rng)
        elif axis == "cycles":
            sp = t_cycles(sp, rng)
        elif axis == "hardnames":
            sp = t_hardnames(sp, rng)
        elif axis == "vocabulary":
            sp = t_vocabulary(sp, rng)
        elif axis == "combo":
            picks = rng.sample(["nonce", "coref", "negation", "hardnames", "vocabulary", "layout", "multiline"], 3)
            if "layout" in picks and "multiline" in picks:
                picks.remove("multiline")
            for p in picks:
                if p == "nonce":
                    sp = t_nonce(sp, rng)
                elif p == "coref":
                    sp = t_coref(sp, rng, facts_pool)
                elif p == "negation":
                    sp = t_negation(sp, rng)
            if "vocabulary" in picks:   # before renaming, it rewrites "Witness <name>"
                sp = t_vocabulary(sp, rng)
            if "hardnames" in picks:
                sp = t_hardnames(sp, rng)
            if "layout" in picks:
                sp.layout = rng.choice(["numbered", "bullets", "no_colon", "question_first", "rule_after"])
            elif "multiline" in picks:
                sp.layout = rng.choice(["paragraph", "multi"])
            sp.flags.extend(f"combo:{p}" for p in picks)
        elif axis == "alien":
            sp = t_alien(sp, rng)
        elif axis == "reported":
            sp = t_reported(sp, rng)
        elif axis == "narrative":
            sp = t_narrative(sp, rng)
        elif axis == "noise":
            sp = t_noise(sp, rng)
        elif axis == "decoys":
            sp = t_decoys(sp, rng)
        elif axis == "mega":
            sp = _mega(sp, rng, facts_pool)
        else:
            raise ValueError(axis)
        out.append({"id": f"stress-{axis}-{k:03d}", "axis": axis, **render(sp, rng)})
    return out
