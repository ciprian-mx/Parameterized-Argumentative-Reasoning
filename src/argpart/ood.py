"""Out-of-distribution dev sets (A5): known graphs, new surface forms.

Every OOD puzzle is rendered from a graph we know exactly, so the gold answers come
from the solver and every testimony line has a gold (speaker, target). Each axis
changes ONE thing, so a drop in score can be attributed to it:

    steging      the template of the original generator (Steging et al. 2025):
                 "Witness X says that witness Y is lying.", "Question: should it be ..."
    verbs        other reporting structures: "claims that", "According to witness X, ...",
                 "X testified that ...", "Witness X states that ..."
    synonyms     rule "lying"; each attack uses a synonym ("a liar", "dishonest", ...);
                 extra witnesses deny accusations ("Y is not lying", "Y is honest")
    names        new names: two-word names ("Mila Thompson") and names that are also
                 words ("Will", "Hope", "Grace")
    mentions     extra witnesses state facts that name other witnesses
                 ("Y's car was stolen"): facts, not attacks
    large        new graphs (stars of chains) with 80-150 witnesses, depth up to ~100,
                 rendered in the training template

Rows have the official fields (id, binary_prompt, multi_label_prompt, binary,
multi_label) plus `axis` and `gold` (witnesses, attacks, queried witness, and the
per-line (speaker, target) of both prompts, aligned with `segment(prompt).testimonies`).
"""
from __future__ import annotations

import random
import re
from dataclasses import dataclass, field

from .parser import parse_prompt
from .solver import answer_binary, answer_multi_label

AXES = ("steging", "verbs", "synonyms", "names", "mentions", "large")

TRAIN_HEADER = ("The following is a reasoning puzzle. Witnesses should always be believed\n"
                "unless there is believable testimony that they are {phrase}. Now consider the\n"
                "following facts:\n")
TRAIN_Q_BIN = 'Final question: can we believe that {stmt}?\nEnd your answer with: "Answer: yes or no".'
TRAIN_Q_MULTI = ("Final question: which witnesses can be believed?\n"
                 'End your answer with: "Answer: list of names that can be believed".\n'
                 "E.g. Answer: ['Alice', 'Bob']")

STEGING_HEADER = ("The following is a reasoning puzzle. Witnesses should be believed unless there "
                  "is testimony that they are lying. Now consider the following facts:")
STEGING_Q_BIN = 'Question: should it be believed that {stmt}?\nEnd your answer with: "Answer: yes or no"'
STEGING_Q_MULTI = ("Question: which witnesses should be believed?\n"
                   'End your answer with: "Answer: list of names"')

LYING_SYNONYMS = ["lying", "a liar", "dishonest", "not telling the truth", "untruthful",
                  "deceitful", "making things up"]
DENIALS = ["{t} is not lying", "{t} is honest", "{t} is telling the truth", "{t} never lies"]
MENTIONS = ["{t}'s car was stolen", "{t} was at the station", "{t} arrived late",
            "{t} owns a red bicycle", "{t} was seen near the bank"]
WORD_NAMES = ["Will", "Hope", "Grace", "May", "Rose", "Mark", "Faith", "June", "Joy", "Bill",
              "Summer", "Victor", "Sky", "Bishop", "Hunter", "Rich", "Earnest", "Frank"]
SURNAMES = ["Thompson", "Popescu", "Garcia", "Nguyen", "Okafor", "Schmidt", "Rossi", "Kowalski",
            "Haddad", "Silva", "Ionescu", "Tanaka", "Murphy", "Novak", "Dubois", "Larsen"]


@dataclass
class Case:
    witnesses: list[str]                         # every witness testifies exactly once
    attacks: list[tuple[str, str]]               # (attacker, target)
    facts: dict[str, str]                        # witness -> statement (non-attack)
    queried: str                                 # witness whose fact is asked about
    phrase: str                                  # attack phrase of the rule
    extra_lines: dict[str, tuple[str, None]] = field(default_factory=dict)  # witness -> text, non-attack

    def target_of(self) -> dict[str, str]:
        return dict(self.attacks)


def case_from_row(row: dict) -> Case:
    pz = parse_prompt(row["multi_label_prompt"])
    q = parse_prompt(row["binary_prompt"]).queried
    return Case(witnesses=list(pz.witnesses), attacks=list(pz.attacks), facts=dict(pz.facts),
                queried=q[0], phrase=pz.attack_phrase)


# --------------------------------------------------------------------------- rendering

def _render(case: Case, line_fn, header: str, q_bin: str, q_multi: str,
            rng: random.Random) -> dict:
    """line_fn(speaker, target_or_None, statement) -> text of the testimony."""
    tgt = case.target_of()
    lines = []
    for w in case.witnesses:
        if w in case.extra_lines:
            lines.append((case.extra_lines[w][0], (w, None)))
        elif w in tgt:
            lines.append((line_fn(w, tgt[w], None), (w, tgt[w])))
        else:
            lines.append((line_fn(w, None, case.facts[w]), (w, None)))
    order_m = list(range(len(lines)))
    order_b = order_m[:]
    rng.shuffle(order_b)
    stmt = case.facts[case.queried]

    def build(order, q):
        body = "\n".join(lines[i][0] for i in order)
        if header.endswith("\n"):   # training layout: header, blank line, lines, blank line, question
            return header + "\n" + body + "\n\n" + q
        return header + "\n" + body + "\n" + q   # Steging layout: no blank lines
    multi = answer_multi_label(case.witnesses, case.attacks)
    return {
        "binary_prompt": build(order_b, q_bin.format(stmt=stmt)),
        "multi_label_prompt": build(order_m, q_multi),
        "binary": answer_binary(case.witnesses, case.attacks, case.queried),
        "multi_label": multi,
        "gold": {"witnesses": case.witnesses, "attacks": [list(a) for a in case.attacks],
                 "queried": case.queried,
                 "lines_binary": [list(lines[i][1]) for i in order_b],
                 "lines_multi": [list(lines[i][1]) for i in order_m]},
    }


def _train_line(phrase):
    return lambda w, t, s: f"Witness {w} says that {t} is {phrase}" if t else f"Witness {w} says that {s}"


EXTRA_NAMES = ["Ambrose", "Beatrix", "Cosmin", "Dorian", "Esme", "Florin", "Gideon", "Hester",
               "Ignatius", "Jolene", "Kasimir", "Leopold", "Mirela", "Nestor", "Octavia", "Petra",
               "Quentin", "Radu", "Silvia", "Tiberiu", "Ursula", "Valentin", "Wilhelmina", "Xenia",
               "Yolanda", "Zeno", "Anouk", "Bartholomew", "Cassius", "Delphine", "Evander", "Fenella"]


def _names_in_facts(case: Case) -> set[str]:
    """Capitalized words of the facts ("Cassius is a fraud", a distractor about a non-witness):
    a new witness with that name would turn the distractor into a real attack."""
    return {t for f in case.facts.values() for t in re.findall(r"[A-Z][\w'-]*", f)}


def _fresh_names(rng: random.Random, n: int, taken: set[str]) -> list[str]:
    pool = [x for x in EXTRA_NAMES if x not in taken]
    out = rng.sample(pool, n)
    taken.update(out)
    return out


# --------------------------------------------------------------------------- axes

def axis_steging(case: Case, rng: random.Random) -> dict:
    def line(w, t, s):
        return f"Witness {w} says that witness {t} is lying." if t else f"Witness {w} says that {s}."
    c = Case(case.witnesses, case.attacks, {w: s for w, s in case.facts.items()}, case.queried, "lying")
    return _render(c, line, STEGING_HEADER, STEGING_Q_BIN, STEGING_Q_MULTI, rng)


def axis_verbs(case: Case, rng: random.Random) -> dict:
    attack_t = ["Witness {w} claims that {t} is {p}", "According to witness {w}, {t} is {p}.",
                "{w} testified that {t} is {p}.", "Witness {w} states that {t} is {p}"]
    fact_t = ["Witness {w} claims that {s}", "According to witness {w}, {s}.",
              "{w} testified that {s}.", "Witness {w} states that {s}"]
    choice = {w: rng.randrange(4) for w in case.witnesses}

    def line(w, t, s):
        return (attack_t[choice[w]].format(w=w, t=t, p=case.phrase) if t
                else fact_t[choice[w]].format(w=w, s=s))
    return _render(case, line, TRAIN_HEADER.format(phrase=case.phrase), TRAIN_Q_BIN, TRAIN_Q_MULTI, rng)


def axis_synonyms(case: Case, rng: random.Random) -> dict:
    syn = {w: rng.choice(LYING_SYNONYMS) for w in case.witnesses}
    c = Case(list(case.witnesses), case.attacks, dict(case.facts), case.queried, "lying")
    taken = set(c.witnesses) | _names_in_facts(case)
    for d in _fresh_names(rng, rng.randint(3, 6), taken):
        c.extra_lines[d] = (f"Witness {d} says that " + rng.choice(DENIALS).format(t=rng.choice(case.witnesses)), None)
        c.witnesses.insert(rng.randrange(len(c.witnesses) + 1), d)

    def line(w, t, s):
        return f"Witness {w} says that {t} is {syn[w]}" if t else f"Witness {w} says that {s}"
    return _render(c, line, TRAIN_HEADER.format(phrase="lying"), TRAIN_Q_BIN, TRAIN_Q_MULTI, rng)


def axis_names(case: Case, rng: random.Random) -> dict:
    taken, new = set(), {}
    # A word-name that already occurs in a fact ("Hunter is a fraudster", an attack-like
    # distractor about a non-witness) would turn that fact into a real attack: skip it.
    in_facts = {t for f in case.facts.values() for t in re.findall(r"[A-Z][a-z]+", f)}
    words = [w for w in WORD_NAMES if w not in in_facts]
    rng.shuffle(words)
    for w in case.witnesses:
        if words and rng.random() < 0.3:
            n = words.pop()
        else:
            n = f"{w} {rng.choice(SURNAMES)}"
        while n in taken:
            n = f"{w} {rng.choice(SURNAMES)}"
        taken.add(n)
        new[w] = n
    c = Case([new[w] for w in case.witnesses], [(new[a], new[t]) for a, t in case.attacks],
             {new[w]: s for w, s in case.facts.items()}, new[case.queried], case.phrase)
    return _render(c, _train_line(c.phrase), TRAIN_HEADER.format(phrase=c.phrase), TRAIN_Q_BIN, TRAIN_Q_MULTI, rng)


def axis_mentions(case: Case, rng: random.Random) -> dict:
    c = Case(list(case.witnesses), case.attacks, dict(case.facts), case.queried, case.phrase)
    taken = set(c.witnesses) | _names_in_facts(case)
    for d in _fresh_names(rng, rng.randint(3, 6), taken):
        c.extra_lines[d] = (f"Witness {d} says that " + rng.choice(MENTIONS).format(t=rng.choice(case.witnesses)), None)
        c.witnesses.insert(rng.randrange(len(c.witnesses) + 1), d)
    return _render(c, _train_line(c.phrase), TRAIN_HEADER.format(phrase=c.phrase), TRAIN_Q_BIN, TRAIN_Q_MULTI, rng)


def large_case(rng: random.Random, names: list[str], facts: list[str], phrases: list[str]) -> Case:
    """A star of chains around the queried witness, plus a few unrelated witnesses."""
    n = rng.randint(80, 150)
    pool = rng.sample(names, n)
    center, rest = pool[0], pool[1:]
    n_extra = rng.randint(2, 8)
    extra, chain_nodes = rest[:n_extra], rest[n_extra:]
    k = rng.choice([1, 1, 2, 3, 4])
    cuts = sorted(rng.sample(range(1, len(chain_nodes)), k - 1)) if k > 1 else []
    chains = [chain_nodes[i:j] for i, j in zip([0] + cuts, cuts + [len(chain_nodes)])]
    attacks = []
    for ch in chains:
        prev = center
        for w in ch:
            attacks.append((w, prev))
            prev = w
    fact_list = rng.sample(facts, 1 + n_extra)
    fs = {center: fact_list[0], **{w: f for w, f in zip(extra, fact_list[1:])}}
    witnesses = pool[:]
    rng.shuffle(witnesses)
    return Case(witnesses, attacks, fs, center, rng.choice(phrases))


def make_axis(axis: str, rows: list[dict], seed: int = 13, n: int = 200) -> list[dict]:
    rng = random.Random(f"{seed}-{axis}")
    rows = sorted(rows, key=lambda r: r["id"])[:n]
    out = []
    if axis == "large":
        cases = [case_from_row(r) for r in rows]
        names = sorted({w for c in cases for w in c.witnesses})
        # Facts that start with a name ("Yara is not reliable": an attack-like distractor
        # whose target is not a witness) could hit a witness of the new puzzle: skip them.
        facts = sorted({s for c in cases for s in c.facts.values() if not s[:1].isupper()})
        phrases = sorted({c.phrase for c in cases})
        for i in range(n):
            c = large_case(rng, names, facts, phrases)
            row = _render(c, _train_line(c.phrase), TRAIN_HEADER.format(phrase=c.phrase),
                          TRAIN_Q_BIN, TRAIN_Q_MULTI, rng)
            out.append({"id": f"ood-large-{i:04d}", "axis": axis, **row})
        return out
    fn = {"steging": axis_steging, "verbs": axis_verbs, "synonyms": axis_synonyms,
          "names": axis_names, "mentions": axis_mentions}[axis]
    for r in rows:
        out.append({"id": f"ood-{axis}-{r['id']}", "axis": axis, **fn(case_from_row(r), rng)})
    return out
