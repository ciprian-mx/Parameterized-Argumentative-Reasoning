"""Graph-first synthetic suite (Roadmap A4c): the recipe of Steging, Renooij & Verheij (2025),
"Parameterized Argumentation-based Reasoning Tasks for Benchmarking Generative Language
Models": sample the attack graph first, then write the text from it.

Why a second generator. The stress suite (`stress.py`) edits official text and its graph side
by side; every bug the audit found there was the two drifting apart. Here the text is a
function of the graph: each testimony is a *unit* (speaker, kind, targets) written in one pass
from a template whose meaning is fixed by its kind, so the gold cannot drift from the text.
The templates are new wordings (same conventions D15/D17, other words), so the two suites
do not share phrasing bugs either.

Graphs. The shapes of the official data, which are Steging's linear and non-linear graphs:
the queried witness Q states a fact and is attacked by k disjoint chains (k = 1: chain,
k > 1: star); the other fact witnesses head chains or stand alone; some of them state
attack-like distractors about non-witnesses ("Yara is a spy"). Puzzle k of every axis copies
the profile of dev puzzle k, the puzzle stress puzzle k is built from: same shape, depth,
number of branches, number of witnesses and distractors, same Task 1 label, but new branch
lengths, names, facts and text. Same difficulty, different puzzle.

Gold. The grounded solver, cross-checked by the closed form of Steging et al. where the graph
keeps the official shape (a chain of length L hanging from a witness is IN at its top and
alternates; a witness is IN iff every chain attacking it has even length), and by the
audit's second solver (`audit.py`).

Twins. Every varied puzzle has a plain twin: the same final graph with the base names, in
the official template, one testimony per line. Twins identical across axes are stored once
(`synth-plain-NNN` for the untouched base graph). Varied vs twin = the effect of the axis.
"""
from __future__ import annotations

import hashlib
import random
import re
from dataclasses import dataclass, field

from .ood import SURNAMES, TRAIN_HEADER, TRAIN_Q_BIN, TRAIN_Q_MULTI, case_from_row
from .solver import answer_multi_label, believed
from .stress import AXES   # the same 19 axis names as the stress suite

SEED = 29

# --------------------------------------------------------------------------- templates
# Every sentence the generator writes comes from these tables. The KIND of the unit fixes
# the gold: ATTACK_KINDS attack their targets (for "coref": its second sentence), all the
# other kinds attack nobody.
ATTACK_KINDS = {"attack", "multi", "content", "self", "coref"}
KINDS = ATTACK_KINDS | {"fact", "lookalike", "denial", "decoy", "filler"}

LEAD = "{N} {w} {v} that"
CONTENT = ["{N} {w} {v} that {t}'s statement is a lie", "{N} {w} {v} that {t} made up their testimony",
           "{N} {w} {v} that nothing {t} said is true", "{N} {w} {v} that {t}'s account is fabricated"]
MULTI2 = ["{N} {w} {v} that {t} is {p}, and {t2} is {p} as well", "{N} {w} {v} that {t} is {p}; the same goes for {t2}"]
MULTI3 = ["{N} {w} {v} that {t} is {p}, that {t2} is {p} and that {t3} is {p}"]
DENIALS = ["{N} {w} disputes that {t} is {p}", "{N} {w} {v} that the accusation that {t} is {p} is wrong",
           "{N} {w} {v} that it would be a mistake to think that {t} is {p}", "{N} {w} doubts that {t} is {p}"]
DECOYS = ["{N} {w} asks the court whether {t} is {p}", "{N} {w} {v} that, were {t} {p}, the case would fall apart",
          "{N} {w} once believed that {t} was {p}, but not anymore", "{N} {w} is unsure whether {t} is {p}"]
PRONOUN = ["Moreover, she {v} that {t} is {p}", "In addition, he {v} that {t} is {p}",
           "This {n} also {v} that {t} is {p}", "Furthermore, the same person {v} that {t} is {p}"]
REPORTED = ["In {w}'s words, {c}", "{w} is quoted as saying that {c}", "As {w} put it, {c}", "{C}, according to {w}"]
NARRATIVE = ["At the hearing, {w} declared that {c}", "{w}, visibly nervous, {v} that {c}",
             "Next came {n} {w}, who {v} that {c}", "Under oath, {w} {v} that {c}"]
FILLERS = ["The courtroom fell silent", "A recess was called shortly after noon", "The lawyers exchanged a few words",
           "Someone in the gallery coughed", "The clerk read out the next name", "The session went on without incident"]
ODD_QUESTIONS = ["Final question: given everything above, should one conclude that {stmt}?",
                 "Final question: is it believable that {stmt}?",
                 "Final question: does the believable testimony support that {stmt}?"]
Q_WITNESS = "Final question: should {n} {w} be believed?"
END_BIN = TRAIN_Q_BIN.split("\n", 1)[1]

NONCE_PHRASES = ["flumptious", "a grobbler", "skerrish", "a drindle", "vantic", "a mossock", "plurrid"]
NONCE_VERBS = ["drabbles", "fenks", "glorps", "mizzles", "quarbs", "snibs"]
NOUNS = [("observer", "observers"), ("deponent", "deponents"), ("bystander", "bystanders"), ("testifier", "testifiers")]
VOCAB_VERBS = ["asserts", "declares", "maintains"]
HARD_FIRST = ["Anne-Marie", "Zhang Wei", "D'Angelo", "Oluwaseun", "Þórunn", "Grzegorz", "Ève", "Mátyás", "Aoife",
              "Dagný", "Jean-Luc", "Ngọc Lan", "Saoirse", "Kalinda", "Oğuz"]
HARD_LAST = ["McAllister", "Al-Hashimi", "Lefèvre-Durand", "de la Cruz", "Van Dyke", "Øvergaard", "Wiśniewska", "St. John"]
TITLES = ["Rev.", "Sir", "Dame", "Det."]
SYLLABLES = ["qua", "vex", "lum", "ori", "zan", "pek", "thu", "mir", "gol", "ast", "yun", "bre", "dax", "ilo",
             "kru", "nef", "sor", "wib", "xel", "fop"]
LAYOUTS = ["lettered", "labelled", "star", "question_first", "rule_last"]
MULTILINE = ["inline", "block"]

# Pools used on top of the dev data (so small inputs, e.g. in tests, still work).
EXTRA_NAMES = ["Adele", "Bram", "Celine", "Dario", "Elif", "Fenna", "Gustav", "Hana", "Ilan", "Jorah", "Kenji",
               "Lotte", "Matteo", "Nadia", "Oskar", "Priya", "Quinn", "Rafael", "Saskia", "Tobias", "Ursula",
               "Viggo", "Wren", "Yusuf", "Zora", "Anouk", "Bodhi", "Cyrus", "Dagny", "Emeric", "Farah", "Gaspard",
               "Hollis", "Inara", "Jasper", "Kalani", "Leif", "Mireille", "Nico", "Odalys", "Pascal", "Rohan",
               "Selma", "Tamsin", "Ulric", "Vesna", "Wilhelm", "Xenia", "Zev", "Ottilie"]
EXTRA_FACTS = ["the van was parked outside", "the receipt was dated monday", "the alarm went off twice",
               "the safe was left open", "the letter was never sent", "the lights were off", "the printer was jammed",
               "the keys were in the drawer", "the meeting started late", "the window was broken",
               "the package arrived damaged", "the phone was switched off", "the gate was locked",
               "the files were copied", "the bus was delayed", "the contract was signed", "the money was withdrawn",
               "the dog barked at midnight", "the camera stopped recording", "the bridge was closed"]

EXTRA_SURNAMES = ["Abernathy", "Brennan", "Castellano", "Delacroix", "Eriksen", "Fairbanks", "Gallagher", "Hargrove",
                  "Ishikawa", "Jablonski", "Kovacs", "Lindqvist", "Moreau", "Nakamura", "Oyelaran", "Petrov"]

_ALL_TEMPLATES = (LEAD, *CONTENT, *MULTI2, *MULTI3, *DENIALS, *DECOYS, *PRONOUN, *REPORTED, *NARRATIVE, *FILLERS,
                  *ODD_QUESTIONS, Q_WITNESS, TRAIN_HEADER, TRAIN_Q_BIN, TRAIN_Q_MULTI)
# a name may never be a word of the text around it ("Will" vs "the will was forged")
RESERVED = {w for s in _ALL_TEMPLATES for w in re.findall(r"[a-z]+", s.lower())} | \
           {"witness", "witnesses", "testimony", "testimonies", "question", "rule", "answer"}


def _words(s: str) -> set[str]:
    return set(re.findall(r"[a-zà-ÿ'-]+", s.lower()))


def _cap(s: str) -> str:
    return s[:1].upper() + s[1:]


# --------------------------------------------------------------------------- profiles

@dataclass
class Profile:
    """The shape of one dev puzzle: what a synthetic puzzle copies (not its text)."""
    index: int
    dev_id: str
    n_witnesses: int
    q_branches: list[int]             # chain lengths attacking the queried witness, longest first
    other: list[list[int]]            # other fact witnesses with attackers: their chain lengths
    n_isolated: int                   # fact witnesses nobody attacks, besides the queried one
    n_lookalike: int                  # facts like "Yara is a spy" about a non-witness
    phrase: str
    binary: str


def profile_of(row: dict, index: int) -> Profile:
    c = case_from_row(row)
    attackers = {w: [] for w in c.witnesses}
    for a, t in c.attacks:
        attackers[t].append(a)
    targets = dict(c.attacks)
    for w in c.witnesses:      # official shape: only fact witnesses have several attackers
        if w in targets and len(attackers[w]) > 1:
            raise ValueError(f"non-official shape in {row['id']}: {w}")

    def length(x: str) -> int:
        n = 1
        while attackers[x]:
            x, n = attackers[x][0], n + 1
        return n
    roots = [w for w in c.witnesses if w not in targets]
    others = [r for r in roots if r != c.queried]
    q_br = sorted((length(a) for a in attackers[c.queried]), reverse=True)
    binary = "yes" if q_br == [] or all(x % 2 == 0 for x in q_br) else "no"
    if binary != row.get("binary", binary):
        raise ValueError(f"{row['id']}: parity rule != official gold")
    return Profile(index, row["id"], len(c.witnesses), q_br,
                   [sorted((length(a) for a in attackers[r]), reverse=True) for r in others if attackers[r]],
                   sum(1 for r in others if not attackers[r]),
                   sum(1 for r in others if c.facts[r][:1].isupper()), c.phrase, binary)


@dataclass
class Pools:
    names: list[str]
    facts: list[str]
    phrases: list[str]


def pools_from(rows: list[dict]) -> Pools:
    cases = [case_from_row(r) for r in rows]
    names = sorted({w for c in cases for w in c.witnesses if w.isalpha()} | set(EXTRA_NAMES))
    facts = sorted({f for c in cases for f in c.facts.values() if not f[:1].isupper()} | set(EXTRA_FACTS))
    phrases = sorted({c.phrase for c in cases})
    return Pools(names, facts, phrases)


# --------------------------------------------------------------------------- worlds

@dataclass
class Unit:
    kind: str
    speaker: int | None
    targets: tuple[int, ...] = ()
    fact: str = ""          # fact / coref first sentence / plain-twin text of a denial or decoy
    other: str = ""         # lookalike: the non-witness name


@dataclass
class World:
    names: list[str]                       # base names, index = witness id
    attacks: list[tuple[int, int]]
    units: list[Unit]                      # display order of the multi-label prompt
    phrase: str
    stmt: str
    stmt_speakers: list[int]
    pools: Pools
    profile: Profile | None = None
    query_witness: int | None = None
    used_facts: set[str] = field(default_factory=set)
    used_names: set[str] = field(default_factory=set)

    def add_witness(self, rng) -> int:
        self.names.append(self.fresh_name(rng))
        return len(self.names) - 1

    def fresh_name(self, rng) -> str:
        banned = RESERVED | {w for f in self.used_facts for w in _words(f)}
        cands = [n for n in self.pools.names if n not in self.used_names and n.lower() not in banned]
        n = rng.choice(cands)
        self.used_names.add(n)
        return n

    def new_fact(self, rng) -> str:
        names = {n.lower() for n in self.used_names}
        cands = [f for f in self.pools.facts if f not in self.used_facts and not (_words(f) & names)]
        f = rng.choice(cands)
        self.used_facts.add(f)
        return f

    def insert(self, rng, unit: Unit) -> None:
        self.units.insert(rng.randrange(len(self.units) + 1), unit)


def _composition(rng, total: int, parts: int, cap: int | None = None, step: int = 1) -> list[int]:
    """`parts` random multiples of `step`, each in [step, cap], summing to `total` when that is
    possible (otherwise as close as the bounds allow)."""
    if parts == 0:
        return []
    cap = cap if cap is not None else max(total, step)
    out = [step] * parts
    left = total - step * parts
    while left >= step:
        free = [i for i in range(parts) if out[i] + step <= cap]
        if not free:
            break
        out[rng.choice(free)] += step
        left -= step
    return out


def base_world(p: Profile, pools: Pools, rng) -> World:
    """A new graph with the profile's shape, size and Task 1 label."""
    k = len(p.q_branches)
    q_br: list[int] = []
    if k:
        # new branch lengths with the same longest branch, the same total (so the same number
        # of witnesses) and the same parity pattern that fixes the Task 1 label
        d, rest = p.q_branches[0], sum(p.q_branches[1:])
        if p.binary == "yes":                       # every branch even (d is even)
            q_br = [d] + _composition(rng, rest, k - 1, cap=d, step=2)
        else:
            q_br = [d] + _composition(rng, rest, k - 1, cap=d)
            if d % 2 == 0 and all(x % 2 == 0 for x in q_br):   # keep the label: one odd branch
                i = rng.randrange(1, k)
                j = next((j for j in range(1, k) if j != i and q_br[j] < d), None)
                q_br[i] -= 1
                if j is not None:
                    q_br[j] += 1
    n_other_br = sum(len(o) for o in p.other)
    budget = p.n_witnesses - 1 - sum(q_br) - len(p.other) - p.n_isolated
    flat = _composition(rng, budget, n_other_br)
    rng.shuffle(flat)
    other, i = [], 0
    for o in p.other:
        other.append(flat[i:i + len(o)])
        i += len(o)

    attacks: list[tuple[int, int]] = []
    roots = [0]
    nxt = 1

    def chain(root: int, length: int) -> None:
        nonlocal nxt
        prev = root
        for _ in range(length):
            attacks.append((nxt, prev))
            prev, nxt = nxt, nxt + 1
    for L in q_br:
        chain(0, L)
    for branches in other:
        r = nxt
        roots.append(r)
        nxt += 1
        for L in branches:
            chain(r, L)
    for _ in range(p.n_isolated):
        roots.append(nxt)
        nxt += 1
    n = nxt

    w = World([], attacks, [], p.phrase, "", [0], pools, p)
    facts = [w.new_fact(rng) for _ in roots]
    names = [w.fresh_name(rng) for _ in range(n)]
    w.names = names
    w.stmt = facts[0]
    look = set(rng.sample(roots[1:], min(p.n_lookalike, len(roots) - 1)))
    target = dict(attacks)
    for x in range(n):
        if x in target:
            w.units.append(Unit("attack", x, (target[x],)))
        elif x in look:
            w.units.append(Unit("lookalike", x, other=w.fresh_name(rng)))
        else:
            w.units.append(Unit("fact", x, fact=facts[roots.index(x)]))
    rng.shuffle(w.units)
    return w


def huge_world(pools: Pools, rng) -> World:
    """Steging's non-linear graph at scale: Q attacked by k chains, 500-1,000 witnesses."""
    n = rng.randint(500, 1000)
    n_extra = rng.randint(5, 20)
    k = rng.choice([1, 2, 3, 5, 7])
    chain_nodes = list(range(1, n - n_extra))
    cuts = sorted(rng.sample(range(1, len(chain_nodes)), k - 1)) if k > 1 else []
    attacks = []
    for i, j in zip([0] + cuts, cuts + [len(chain_nodes)]):
        prev = 0
        for x in chain_nodes[i:j]:
            attacks.append((x, prev))
            prev = x
    w = World([], attacks, [], rng.choice(pools.phrases), "", [0], pools)
    roots = [0] + list(range(n - n_extra, n))
    facts = {r: w.new_fact(rng) for r in roots}
    banned = RESERVED | {x for f in facts.values() for x in _words(f)}
    first = [f for f in pools.names if f.lower() not in banned]
    full = sorted({f"{f} {s}" for f in first for s in SURNAMES + EXTRA_SURNAMES})
    w.names = rng.sample(full, n)
    w.used_names = set(w.names)
    w.stmt = facts[0]
    target = dict(attacks)
    w.units = [Unit("attack", x, (target[x],)) if x in target else Unit("fact", x, fact=facts[x]) for x in range(n)]
    rng.shuffle(w.units)
    return w


# --------------------------------------------------------------------------- variations

@dataclass
class Cfg:
    """How a world is written. The default is the official template."""
    display: list[str] | None = None        # display names (None: base names)
    name_style: str = ""                    # "", "hard", "alien": filled in by finalize()
    phrase: str | None = None
    verbs: tuple[str, ...] = ("says",)
    noun: tuple[str, str] = ("witness", "witnesses")
    layout: str = "lines"
    question: str = ""                      # odd wording template
    reported: float = 0.0
    narrative: bool = False
    noise: bool = False
    shuffle: float = 0.5                    # P(binary prompt in another order), as in the official data
    flags: list[str] = field(default_factory=list)


def _reaches(src: int, dst: int, attacks) -> bool:
    nxt: dict[int, list[int]] = {}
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


def v_nonce(w: World, c: Cfg, rng) -> None:
    c.phrase = rng.choice(NONCE_PHRASES)
    c.verbs = tuple(rng.sample(NONCE_VERBS, 3))
    c.flags.append("nonce")


def v_multiline(w, c, rng):
    c.layout = rng.choice(MULTILINE)


def v_layout(w, c, rng):
    c.layout = rng.choice(LAYOUTS)


def v_multitarget(w: World, c: Cfg, rng) -> None:
    atk = [u for u in w.units if u.kind == "attack"]
    rng.shuffle(atk)
    done = 0
    for u in atk:
        if done == 3:
            break
        n_new = 2 if rng.random() < 0.3 else 1
        for _ in range(n_new):
            cands = [x for x in range(len(w.names)) if x != u.speaker and x not in u.targets
                     and not _reaches(x, u.speaker, w.attacks)]       # no new cycle
            if not cands:
                break
            t = rng.choice(cands)
            u.targets = u.targets + (t,)
            w.attacks.append((u.speaker, t))
        if len(u.targets) > 1:
            u.kind = "multi"
            done += 1
    c.flags.append("multitarget")


def v_coref(w: World, c: Cfg, rng) -> None:
    atk = [u for u in w.units if u.kind == "attack"]
    for u in rng.sample(atk, min(5, len(atk))):
        u.kind, u.fact = "coref", w.new_fact(rng)
    c.flags.append("coref")


def _fresh_units(w: World, rng, kind: str) -> None:
    for _ in range(rng.randint(3, 6)):
        t = rng.randrange(len(w.names))
        s = w.add_witness(rng)
        w.insert(rng, Unit(kind, s, (t,), fact=w.new_fact(rng)))


def v_negation(w, c, rng):
    _fresh_units(w, rng, "denial")
    c.flags.append("negation")


def v_decoys(w, c, rng):
    _fresh_units(w, rng, "decoy")
    c.flags.append("decoys")


def v_content(w: World, c: Cfg, rng) -> None:
    for u in w.units:
        if u.kind == "attack":
            u.kind = "content"
    c.phrase = "lying"
    c.flags.append("content")


def v_questions(w: World, c: Cfg, rng) -> None:
    kind = rng.choice(["witness", "duplicate", "wording"])
    # in the official data every other fact witness states a distractor ("Yara is a spy"):
    # one of them now states the queried statement instead
    facts = [u for u in w.units if u.kind in ("fact", "lookalike") and u.speaker not in w.stmt_speakers]
    if kind == "duplicate" and facts:
        u = rng.choice(facts)
        u.kind, u.fact, u.other = "fact", w.stmt, ""
        w.stmt_speakers.append(u.speaker)
        c.flags.append("q_duplicate")
    elif kind == "witness":
        w.query_witness = rng.randrange(len(w.names))
        c.flags.append("q_witness")
    else:
        c.question = rng.choice(ODD_QUESTIONS)
        c.flags.append("q_wording")


def v_cycles(w: World, c: Cfg, rng) -> None:
    r = rng.random()
    if r < 0.35:            # a self-attacker that also attacks someone: both undecided
        s = w.add_witness(rng)
        t = rng.randrange(len(w.names) - 1)
        w.attacks += [(s, s), (s, t)]
        w.insert(rng, Unit("self", s))
        w.insert(rng, Unit("attack", s, (t,)))
        c.flags.append("self_attack")
    elif r < 0.7:           # a fresh cycle of 2 or 3 that also attacks an existing witness
        k = rng.choice([2, 3])
        victim = rng.randrange(len(w.names))
        cyc = [w.add_witness(rng) for _ in range(k)]
        for i, x in enumerate(cyc):
            nxt = cyc[(i + 1) % k]
            tg = (nxt, victim) if i == 0 else (nxt,)
            w.attacks += [(x, y) for y in tg]
            w.insert(rng, Unit("multi" if len(tg) > 1 else "attack", x, tg))
        c.flags.append(f"cycle_{k}")
    else:                   # a witness attacks back the one who attacks it: x <-> z
        atk = {t: a for a, t in w.attacks}            # target -> its (only) attacker
        cands = [u for u in w.units if u.kind == "attack" and u.speaker in atk]
        if not cands:
            return v_cycles(w, c, rng)
        u = rng.choice(cands)
        z = atk[u.speaker]
        u.kind, u.targets = "multi", u.targets + (z,)
        w.attacks.append((u.speaker, z))
        c.flags.append("attack_back")


def v_hardnames(w, c, rng):
    c.name_style = "hard"


def v_vocabulary(w, c, rng):
    c.noun = rng.choice(NOUNS)
    c.verbs = (rng.choice(VOCAB_VERBS),)
    c.flags.append("vocabulary")


def v_combo(w: World, c: Cfg, rng) -> None:
    picks = rng.sample(["nonce", "coref", "negation", "hardnames", "vocabulary", "layout", "multiline"], 3)
    if "layout" in picks and "multiline" in picks:
        picks.remove("multiline")
    for p in sorted(picks, key=["coref", "negation", "nonce", "vocabulary", "hardnames", "layout",
                                "multiline"].index):
        VARIATIONS[p](w, c, rng)
    if "nonce" in picks and "vocabulary" in picks:   # vocabulary verbs replaced the invented ones
        c.verbs = c.verbs + tuple(rng.sample(NONCE_VERBS, 2))
    c.flags.extend(f"combo:{p}" for p in picks)


def v_alien(w, c, rng):
    c.name_style = "alien"
    v_nonce(w, c, rng)


def v_reported(w, c, rng):
    c.reported = 0.8
    c.flags.append("reported")


def v_narrative(w: World, c: Cfg, rng) -> None:
    c.narrative = True
    for _ in range(max(2, len(w.units) // 5)):
        w.insert(rng, Unit("filler", None))
    c.layout = "block"
    c.flags.append("narrative")


def v_noise(w, c, rng):
    c.noise = True
    c.flags.append("noise")


def v_mega(w: World, c: Cfg, rng) -> None:
    content = rng.sample(["multitarget", "negation", "decoys", "coref"], 2)
    for p in content:
        VARIATIONS[p](w, c, rng)
    naming = rng.choice(["alien", "hardnames"])
    VARIATIONS[naming](w, c, rng)
    if naming == "hardnames":
        v_nonce(w, c, rng)
    phrasing = rng.choice(["reported", "noise", "vocabulary"])
    VARIATIONS[phrasing](w, c, rng)
    if phrasing == "vocabulary":
        c.verbs = c.verbs + tuple(rng.sample(NONCE_VERBS, 2))
    c.layout = rng.choice(LAYOUTS + MULTILINE + ["lines"])
    c.flags.extend(f"mega:{x}" for x in content + [naming, phrasing, c.layout])


VARIATIONS = {"nonce": v_nonce, "multiline": v_multiline, "layout": v_layout, "multitarget": v_multitarget,
              "coref": v_coref, "negation": v_negation, "content": v_content, "questions": v_questions,
              "cycles": v_cycles, "hardnames": v_hardnames, "vocabulary": v_vocabulary, "combo": v_combo,
              "alien": v_alien, "reported": v_reported, "narrative": v_narrative, "noise": v_noise,
              "decoys": v_decoys, "mega": v_mega}


def _nested(a: str, b: str) -> bool:
    def inside(x, y):
        return re.search(rf"(?<![\w-]){re.escape(x.lower())}(?![\w-])", y.lower()) is not None
    return inside(a, b) or inside(b, a)


def finalize(w: World, c: Cfg, rng) -> None:
    """Display names, once the graph is final (new witnesses get them too)."""
    if not c.name_style:
        return
    banned = RESERVED | {x for f in w.used_facts for x in _words(f)} | {n.lower() for n in w.used_names}
    taken: list[str] = []
    lower = c.name_style == "hard" and rng.random() < 0.3
    for base in w.names:
        while True:
            if c.name_style == "alien":
                n = "".join(rng.choice(SYLLABLES) for _ in range(rng.choice([2, 3]))).capitalize()
            else:
                style = rng.choice(["full", "full", "title", "initials"])
                if style == "full":
                    n = f"{rng.choice(HARD_FIRST)} {rng.choice(HARD_LAST)}"
                elif style == "title":
                    n = f"{rng.choice(TITLES)} {base} {rng.choice(HARD_LAST)}"
                else:
                    n = f"{base[0]}. {rng.choice('ABCDEFGHJKLMNPRSTW')}. {rng.choice(HARD_LAST)}"
            n = n.lower() if lower else n
            if n.lower() not in banned and not any(_nested(n, t) for t in taken):
                break
        taken.append(n)
    c.display = taken
    c.flags.append({"alien": "names:alien", "hard": "lowercase" if lower else "names:hard"}[c.name_style])


# --------------------------------------------------------------------------- writing

def _typo(word: str, rng) -> str:
    if len(word) < 5:
        return word
    i = rng.randrange(1, len(word) - 1)
    return word[:i] + word[i + 1:] if rng.random() < 0.5 else word[:i] + word[i] + word[i:]


def _typo_words(text: str, rng) -> str:
    ws = text.split(" ")
    idx = [i for i, x in enumerate(ws) if len(x) >= 5 and x.isalpha()]
    if idx:
        i = rng.choice(idx)
        ws[i] = _typo(ws[i], rng)
    return " ".join(ws)


def _write_unit(u: Unit, w: World, c: Cfg, rng) -> list[tuple]:
    """[(speaker id or None, sentence, kind, target ids)] for one unit, in the varied style."""
    nm = c.display or w.names
    N, n = _cap(c.noun[0]), c.noun[0]
    v, p, f = rng.choice(c.verbs), c.phrase or w.phrase, u.fact
    if c.noise and rng.random() < 0.35:      # a typo in the verb, the fact or the phrase, never in a name
        which = rng.choice(["v", "f", "p"])
        v = _typo(v, rng) if which == "v" else v
        f = _typo_words(f, rng) if which == "f" and f else f
        p = _typo_words(p, rng) if which == "p" else p
    s = nm[u.speaker] if u.speaker is not None else None
    ts = [nm[t] for t in u.targets] + ["", "", ""]
    slots = dict(N=N, n=n, w=s, v=v, p=p, t=ts[0], t2=ts[1], t3=ts[2])

    def simple(content: str) -> str:
        if c.narrative:
            return rng.choice(NARRATIVE).format(c=content, **slots)
        if c.reported and rng.random() < c.reported:
            return rng.choice(REPORTED).format(c=content, C=_cap(content), **slots)
        return LEAD.format(**slots) + " " + content

    k = u.kind
    if k == "filler":
        out = [(None, rng.choice(FILLERS), k, ())]
    elif k == "fact":
        out = [(u.speaker, simple(f), k, ())]
    elif k == "lookalike":
        out = [(u.speaker, simple(f"{u.other} is {p}"), k, ())]
    elif k == "attack":
        out = [(u.speaker, simple(f"{ts[0]} is {p}"), k, u.targets)]
    elif k == "self":
        out = [(u.speaker, LEAD.format(**slots) + f" {s} is {p}", k, u.targets or (u.speaker,))]
    elif k == "content":
        out = [(u.speaker, rng.choice(CONTENT).format(**slots), k, u.targets)]
    elif k == "multi":
        out = [(u.speaker, rng.choice(MULTI2 if len(u.targets) == 2 else MULTI3).format(**slots), k, u.targets)]
    elif k == "denial":
        out = [(u.speaker, rng.choice(DENIALS).format(**slots), k, ())]
    elif k == "decoy":
        out = [(u.speaker, rng.choice(DECOYS).format(**slots), k, ())]
    elif k == "coref":
        out = [(u.speaker, LEAD.format(**slots) + " " + f, "coref_fact", ()),
               (u.speaker, rng.choice(PRONOUN).format(**slots), "coref", u.targets)]
    else:
        raise ValueError(k)
    if c.noise:
        res = []
        for sp, sent, kk, tt in out:
            r = rng.random()
            if r < 0.1:
                sent = sent.upper()
            elif r < 0.2:
                sent = sent.replace(" that ", "   that ", 1)
            res.append((sp, sent, kk, tt))
        out = res
    return out


def _plain_unit(u: Unit, w: World) -> list[tuple]:
    """The same unit in the official template, base names, one testimony per sentence."""
    nm, p = w.names, w.phrase
    s = nm[u.speaker] if u.speaker is not None else None

    def say(x):
        return f"Witness {s} says that {x}"
    k = u.kind
    if k == "filler":
        return []
    if k == "fact":
        return [(u.speaker, say(u.fact), "fact", ())]
    if k == "lookalike":
        return [(u.speaker, say(f"{u.other} is {p}"), "lookalike", ())]
    if k in ("denial", "decoy"):
        return [(u.speaker, say(u.fact), "fact", ())]
    if k == "coref":
        return [(u.speaker, say(u.fact), "coref_fact", ()), (u.speaker, say(f"{nm[u.targets[0]]} is {p}"), "attack",
                                                             u.targets)]
    if k == "self":
        return [(u.speaker, say(f"{s} is {p}"), "self", (u.speaker,))]
    return [(u.speaker, say(f"{nm[t]} is {p}"), "attack", (t,)) for t in u.targets]


def _letters(i: int) -> str:
    s = ""
    while True:
        s = "abcdefghijklmnopqrstuvwxyz"[i % 26] + s
        i = i // 26 - 1
        if i < 0:
            return s


def _body(sents: list[str], layout: str, rng) -> str:
    if layout == "lettered":
        return "\n".join(f"({_letters(i)}) {s}" for i, s in enumerate(sents))
    if layout == "labelled":
        return "\n".join(f"Testimony {i}: {s}" for i, s in enumerate(sents, 1))
    if layout == "star":
        return "\n".join(f"* {s}" for s in sents)
    if layout == "inline":
        out, i = [], 0
        while i < len(sents):
            m = rng.choice([2, 3, 4])
            out.append(". ".join(sents[i:i + m]) + ".")
            i += m
        return "\n".join(out)
    if layout == "block":
        return "; ".join(sents) + "."
    return "\n".join(sents)


def _row(w: World, c: Cfg, rng, rid: str, axis: str, plain: bool = False) -> dict:
    units = [_plain_unit(u, w) if plain else _write_unit(u, w, c, rng) for u in w.units]
    units = [x for x in units if x]
    sents = [x for u in units for x in u]
    spans, i = [], 0
    for u in units:
        spans.append(list(range(i, i + len(u))))
        i += len(u)
    order_m = list(range(len(sents)))
    blocks = spans[:]
    if rng.random() < c.shuffle:
        rng.shuffle(blocks)
    order_b = [j for b in blocks for j in b]
    nm = w.names if plain else (c.display or w.names)
    p = w.phrase if plain else (c.phrase or w.phrase)
    noun, nouns = ("witness", "witnesses") if plain else c.noun
    layout = "lines" if plain else c.layout

    rule = (f"The following is a reasoning puzzle. {_cap(nouns)} should always be believed unless there is "
            f"believable testimony that they are {p}.")
    header = TRAIN_HEADER.format(phrase=p).replace("Witnesses", _cap(nouns), 1)
    if w.query_witness is not None and not plain:
        q_line = Q_WITNESS.format(n=noun, w=nm[w.query_witness])
    elif c.question and not plain:
        q_line = c.question.format(stmt=w.stmt)
    else:
        q_line = TRAIN_Q_BIN.split("\n", 1)[0].format(stmt=w.stmt)
    q_bin = q_line + "\n" + END_BIN
    q_multi = TRAIN_Q_MULTI.replace("which witnesses", f"which {nouns}")

    def prompt(order, q):
        body = _body([sents[j][1] for j in order], layout, rng)
        if layout == "question_first":
            first, rest = q.split("\n", 1)
            return f"{rule}\n\n{first}\n\nTestimonies:\n{body}\n\n{rest}"
        if layout == "rule_last":
            return f"Testimonies:\n\n{body}\n\nThe rule: {rule}\n\n{q}"
        return header + "\n" + body + "\n\n" + q

    witnesses = list(nm)
    attacks = [(nm[a], nm[t]) for a, t in w.attacks]
    stmt_speakers = [nm[x] for x in w.stmt_speakers]
    qw = nm[w.query_witness] if (w.query_witness is not None and not plain) else None
    ins = set(believed(witnesses, attacks))
    binary = ("yes" if qw in ins else "no") if qw else ("yes" if any(x in ins for x in stmt_speakers) else "no")
    multi = answer_multi_label(witnesses, attacks)
    cf = closed_form(w)
    if cf is not None:
        cf_in = {nm[x] for x in cf}
        cf_bin = ("yes" if qw in cf_in else "no") if qw else ("yes" if any(x in cf_in for x in stmt_speakers)
                                                              else "no")
        cf = {"binary": cf_bin, "multi_label": sorted(cf_in)}
        if cf["binary"] != binary or set(cf["multi_label"]) != set(multi):
            raise ValueError(f"{rid}: closed form != solver")
    from_units = {(nm[sp], nm[t]) for sp, _, _, tt in sents if sp is not None for t in tt}
    if from_units != set(attacks):
        raise ValueError(f"{rid}: units and graph disagree")
    prof = w.profile
    return {"id": rid, "axis": axis,
            "binary_prompt": prompt(order_b, q_bin), "multi_label_prompt": prompt(order_m, q_multi),
            "binary": binary, "multi_label": multi,
            "gold": {"witnesses": witnesses, "attacks": [list(a) for a in attacks],
                     "utterances": [[nm[sp] if sp is not None else None, s] for sp, s, _, _ in sents],
                     "order_binary": order_b, "order_multi": order_m,
                     "kinds": [k for _, _, k, _ in sents],
                     "utt_targets": [[nm[t] for t in tt] for _, _, _, tt in sents],
                     "stmt": w.stmt, "stmt_speakers": stmt_speakers, "query_witness": qw,
                     "layout": layout, "noun": noun, "flags": [] if plain else list(c.flags),
                     "base_names": list(w.names), "closed_form": cf,
                     "profile": None if prof is None else {"dev_id": prof.dev_id, "index": prof.index,
                                                           "depth": prof.q_branches[0] if prof.q_branches else 0,
                                                           "branches": len(prof.q_branches),
                                                           "n_witnesses": prof.n_witnesses},
                     "twin": None}}


def closed_form(w: World) -> set[int] | None:
    """Believed witnesses by Steging's parity rule, if the graph keeps the official shape
    (every witness attacks at most one, only fact witnesses have several attackers, no cycle)."""
    target: dict[int, int] = {}
    for a, t in w.attacks:
        if a in target or a == t:
            return None
        target[a] = t
    attackers: dict[int, list[int]] = {x: [] for x in range(len(w.names))}
    for a, t in w.attacks:
        attackers[t].append(a)
    if any(x in target and len(attackers[x]) > 1 for x in attackers):
        return None
    IN, seen = set(), set()
    for root in (x for x in attackers if x not in target):
        seen.add(root)
        root_in = True
        for b in attackers[root]:
            ch = [b]
            while attackers[ch[-1]]:
                ch.append(attackers[ch[-1]][0])
            L = len(ch)
            seen.update(ch)
            IN.update(x for i, x in enumerate(ch) if (L - 1 - i) % 2 == 0)
            root_in &= L % 2 == 0
        if root_in:
            IN.add(root)
    return IN if len(seen) == len(attackers) else None     # a node never reached sits on a cycle


# --------------------------------------------------------------------------- suite

def _digest(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def make_suite(rows: list[dict], n: int = 100, seed: int = SEED, axes=AXES) -> dict[str, list[dict]]:
    """{axis: varied puzzles, "plain": the distinct plain twins}. Deterministic."""
    rows = sorted(rows, key=lambda r: r["id"])
    pools = pools_from(rows)
    profiles = [profile_of(r, i) for i, r in enumerate(rows[:n])]
    out: dict[str, list[dict]] = {a: [] for a in axes}
    plain_by_digest: dict[str, dict] = {}

    def twin(w: World, rid: str) -> str:
        plain_text = [x[1] for u in w.units for x in _plain_unit(u, w)]
        key = _digest(repr((plain_text, w.phrase, w.stmt, sorted(w.stmt_speakers))))
        if key not in plain_by_digest:
            r = _row(w, Cfg(), random.Random(f"{seed}-plain-{key}"), rid, "plain", plain=True)
            plain_by_digest[key] = r
        return plain_by_digest[key]["id"]

    for k, p in enumerate(profiles):          # register the untouched base graphs first: synth-plain-NNN
        twin(base_world(p, pools, random.Random(f"{seed}-base-{k}")), f"synth-plain-{k:03d}")
    for axis in axes:
        if axis == "huge":
            for i in range(min(n, 20)):
                rng = random.Random(f"{seed}-huge-{i}")
                w = huge_world(pools, rng)
                out[axis].append(_row(w, Cfg(), rng, f"synth-huge-{i:03d}", axis))
            continue
        for k, p in enumerate(profiles):
            w = base_world(p, pools, random.Random(f"{seed}-base-{k}"))
            c, rng = Cfg(), random.Random(f"{seed}-{axis}-{k}")
            VARIATIONS[axis](w, c, rng)
            finalize(w, c, rng)
            r = _row(w, c, rng, f"synth-{axis}-{k:03d}", axis)
            r["gold"]["twin"] = twin(w, f"synth-plain-{axis}-{k:03d}")
            out[axis].append(r)
    out["plain"] = list(plain_by_digest.values())
    return out


def query_depth(row: dict) -> int:
    """Longest chain of attackers ending at the witness Task 1 asks about (cycles cut)."""
    g = row["gold"]
    att: dict[str, list[str]] = {}
    for a, t in g["attacks"]:
        att.setdefault(t, []).append(a)
    best = 0
    for h in ([g["query_witness"]] if g.get("query_witness") else g["stmt_speakers"]):
        memo: dict[str, int] = {}
        state: dict[str, int] = {}               # 1: on the current path, 2: done
        stack = [(h, 0)]
        while stack:
            x, i = stack.pop()
            ch = att.get(x, [])
            state.setdefault(x, 1)
            if i < len(ch):
                stack.append((x, i + 1))
                if ch[i] not in state:
                    stack.append((ch[i], 0))
            else:
                memo[x] = max((1 + memo[y] for y in ch if state.get(y) == 2), default=0)
                state[x] = 2
        best = max(best, memo[h])
    return best
