"""7-axis dev-derived validation suite matching the real distribution shifts (seed 42).

Built strictly from `data/splits/dev.jsonl` (`load_dev()`) — zero official test data.
Axes (`EVAL_AXES`):
    dev_clean        first N dev puzzles, unmodified official template
    quoted           95% '"<S>", says witness <W>' + 5% standard, 'can it be believed that'
    multiphrase      1-4 comma-listed rule phrases + mixed & off-rule synonym attacks
    trivia_dup       existing witnesses add 15-30 world trivia statements (different b vs m)
    nonce_all        random 6-letter lowercase names, 5-letter phrase, 8-letter 1-word fact
    trust            existing witnesses add 15-30 'Witness <W> says they trust <Y>' lines
    hard_names_scale 100-220 witnesses (chains/stars built from dev facts), diacritics,
                     hyphens, apostrophes, lowercase/word-names ('a', 'Is', 'The', 'One', ...)
"""
from __future__ import annotations

import random
import string
from pathlib import Path

from .audit import grounded_by_characteristic_function
from .ood import TRAIN_HEADER, TRAIN_Q_MULTI, Case, case_from_row, large_case
from .solver import answer_binary, answer_multi_label

SEED = 42
EVAL_AXES = (
    "dev_clean",
    "quoted",
    "multiphrase",
    "trivia_dup",
    "nonce_all",
    "trust",
    "hard_names_scale",
)

ALT_Q_BIN = 'Final question: can it be believed that {stmt}?\nEnd your answer with: "Answer: yes or no".'
TRAIN_Q_BIN = 'Final question: can we believe that {stmt}?\nEnd your answer with: "Answer: yes or no".'

TRIVIA_POOL = [
    "Water freezes at zero degrees Celsius.",
    "The chemical symbol for iron is Fe.",
    "All mammals are vertebrates.",
    "A right angle measures 90 degrees.",
    "The Earth revolves around the Sun.",
    "Light can travel through a vacuum.",
    "Two is the only even prime number.",
    "Hydrogen is a chemical element.",
    "A hexagon has six sides.",
    "The Milky Way is a galaxy.",
    "One is an odd number.",
    "Ice is the solid state of water.",
    "Sound requires a medium to propagate.",
    "An hour contains 60 minutes.",
    "All spiders belong to the class Arachnida.",
    "A cube has twelve edges.",
    "The sum of two even integers is even.",
    "A week contains seven days.",
    "Mercury is closer to the Sun than Venus.",
    "Carbon is a chemical element.",
    "A triangle has three interior angles.",
    "Oxygen is essential for human respiration.",
    "Gold has the chemical symbol Au.",
    "The Moon orbits the Earth.",
    "A square has four equal sides.",
    "Silver is an electrical conductor.",
    "A standard year contains twelve months.",
    "A sphere has no edges.",
    "Two parallel lines in a plane never meet.",
    "The Pacific Ocean is the largest ocean on Earth.",
]

PHRASE_POOL = [
    "lying", "a liar", "dishonest", "untruthful", "not truthful", "deceitful",
    "deceiving", "not credible", "not reliable", "unreliable", "not believable",
    "unbelievable", "not trustworthy", "untrustworthy", "not worthy of belief",
    "unworthy of belief", "not to be believed", "not to be trusted", "mendacious",
    "a fake", "a faker", "a fraud", "a fraudster", "a charlatan", "a con artist",
    "a swindler", "a deceiver", "a perjurer", "a fabulist", "a false witness",
    "a spy", "a mole", "a double agent", "a sleeper agent", "a traitor",
    "a turncoat", "a saboteur", "an impostor", "a phony", "a trickster",
    "a snake-oil salesman", "a Baron Munchausen", "a quisling",
]

INTL_NAMES = [
    "Ștefan", "Zoë", "Björn", "Chloé", "Ion-Andrei", "María-José", "Søren", "Anaïs",
    "Đorđe", "Renée", "Łukasz", "Siobhán", "Nuño", "Ayşe", "Thảo", "Egīls",
    "Lucreţiea", "Samuilă", "Blažena", "Özhan", "Óla", "Åge", "Ken'ichi", "Da'd",
    "Ma'anit", "Shin'ichi", "Jürgen", "Hélène", "Răzvan", "Cătălin", "Nadia", "Klara",
    "Tâm", "Gábor", "Inês", "Piotr", "Željana", "Věra", "Maja", "Yūki",
    "Hai-Yun", "Chao-Yi", "Ji-Hoon", "Min-Jun", "Al-Mansoor", "O'Brien", "D'Angelo", "De-Luxe",
]
WORD_AND_LOWER_NAMES = ["a", "e", "n", "The", "Is", "In", "One", "Ice", "Baron", "Will", "May", "Can"]


def _verify_gold(witnesses: list[str], attacks: list[tuple[str, str]],
                 multi_label: list[str], binary: str, queried: str) -> None:
    ext = grounded_by_characteristic_function(witnesses, attacks)
    if {x.lower() for x in ext} != {x.lower() for x in multi_label}:
        raise ValueError("grounded_by_characteristic_function disagrees with solver multi_label")
    exp_bin = "yes" if queried.lower() in {x.lower() for x in ext} else "no"
    if exp_bin != binary:
        raise ValueError("grounded_by_characteristic_function disagrees with solver binary")


def _build_row(rid: str, axis: str, rule_phrases: list[str],
               lines_m: list[tuple[str, str, str | None, str | None, str]],
               lines_b: list[tuple[str, str, str | None, str | None, str]],
               witnesses: list[str], attacks: list[tuple[str, str]], queried: str,
               stmt: str, q_template: str,
               extra_gold: dict | None = None) -> dict:
    phrase_str = ", ".join(rule_phrases)
    header = TRAIN_HEADER.format(phrase=phrase_str)
    bm = header + "\n" + "\n".join(x[4] for x in lines_m) + "\n\n" + TRAIN_Q_MULTI
    bb = header + "\n" + "\n".join(x[4] for x in lines_b) + "\n\n" + q_template.format(stmt=stmt)
    multi = answer_multi_label(witnesses, attacks)
    bin_ans = answer_binary(witnesses, attacks, queried)
    _verify_gold(witnesses, attacks, multi, bin_ans, queried)
    gold = {
        "witnesses": witnesses,
        "attacks": [list(a) for a in attacks],
        "queried": queried,
        "lines_multi": [[x[0], x[1], x[2], x[3]] for x in lines_m],
        "lines_binary": [[x[0], x[1], x[2], x[3]] for x in lines_b],
    }
    if extra_gold:
        gold.update(extra_gold)
    return {
        "id": rid,
        "axis": axis,
        "binary_prompt": bb,
        "multi_label_prompt": bm,
        "binary": bin_ans,
        "multi_label": multi,
        "gold": gold,
    }


def _std_items(case: Case, phrase_map: dict[str, str] | None = None):
    tgt = case.target_of()
    items = []
    for w in case.witnesses:
        if w in tgt:
            ph = phrase_map[w] if phrase_map else case.phrase
            t = tgt[w]
            items.append((w, "says", t, ph, f"Witness {w} says that {t} is {ph}"))
        else:
            items.append((w, "says", None, None, f"Witness {w} says that {case.facts[w]}"))
    return items


def _rand_word(rng: random.Random, k: int, seen: set[str]) -> str:
    while True:
        w = "".join(rng.choice(string.ascii_lowercase) for _ in range(k))
        if w not in seen:
            seen.add(w)
            return w


def make_axis(axis: str, dev_rows: list[dict], n: int = 50, seed: int = SEED) -> list[dict]:
    if axis not in EVAL_AXES:
        raise ValueError(f"Unknown axis {axis!r}; expected one of {EVAL_AXES}")
    rng = random.Random(f"{seed}-{axis}")
    sorted_dev = sorted(dev_rows, key=lambda r: r["id"])
    picked = sorted_dev[:n]
    out: list[dict] = []

    if axis == "dev_clean":
        for i, row in enumerate(picked):
            c = case_from_row(row)
            items = _std_items(c)
            lines_b = items[:]
            rng.shuffle(lines_b)
            out.append(_build_row(
                f"eval-dev_clean-{i:03d}", axis, [c.phrase], items, lines_b,
                c.witnesses, c.attacks, c.queried, c.facts[c.queried], TRAIN_Q_BIN,
            ))
        return out

    if axis == "quoted":
        for i, row in enumerate(picked):
            c = case_from_row(row)
            tgt = c.target_of()
            items = []
            for w in c.witnesses:
                use_std = rng.random() < 0.05
                if w in tgt:
                    t = tgt[w]
                    txt = (f"Witness {w} says that {t} is {c.phrase}" if use_std
                           else f'"{t} is {c.phrase}", says witness {w}')
                    items.append((w, "says", t, c.phrase, txt))
                else:
                    s = c.facts[w]
                    txt = f"Witness {w} says that {s}" if use_std else f'"{s}", says witness {w}'
                    items.append((w, "says", None, None, txt))
            lines_b = items[:]
            rng.shuffle(lines_b)
            out.append(_build_row(
                f"eval-quoted-{i:03d}", axis, [c.phrase], items, lines_b,
                c.witnesses, c.attacks, c.queried, c.facts[c.queried], ALT_Q_BIN,
            ))
        return out

    if axis == "multiphrase":
        for i, row in enumerate(picked):
            c = case_from_row(row)
            k = (i % 4) + 1
            rule_phrases = rng.sample(PHRASE_POOL, k)
            off_pool = [p for p in PHRASE_POOL if p not in rule_phrases]
            # First two puzzles simulate 100% off-rule phrasing (like the extreme B2 regex bug)
            full_off = i < 2
            off_ph = rng.choice(["a snake-oil salesman", "a Baron Munchausen"])
            tgt = c.target_of()
            items = []
            strict_attacks = []
            for w in c.witnesses:
                if w in tgt:
                    t = tgt[w]
                    if full_off:
                        ph = off_ph
                    elif rng.random() < 0.08:
                        ph = rng.choice(off_pool)
                    else:
                        ph = rng.choice(rule_phrases)
                        strict_attacks.append((w, t))
                    items.append((w, "says", t, ph, f"Witness {w} says that {t} is {ph}"))
                else:
                    items.append((w, "says", None, None, f"Witness {w} says that {c.facts[w]}"))
            lines_b = items[:]
            rng.shuffle(lines_b)
            strict_bin = answer_binary(c.witnesses, strict_attacks, c.queried)
            strict_multi = answer_multi_label(c.witnesses, strict_attacks)
            out.append(_build_row(
                f"eval-multiphrase-{i:03d}", axis, rule_phrases, items, lines_b,
                c.witnesses, c.attacks, c.queried, c.facts[c.queried], ALT_Q_BIN,
                extra_gold={
                    "strict_attacks": [list(a) for a in strict_attacks],
                    "strict_binary": strict_bin,
                    "strict_multi_label": strict_multi,
                },
            ))
        return out

    if axis == "trivia_dup":
        for i, row in enumerate(picked):
            c = case_from_row(row)
            base_items = _std_items(c)
            n_extra = rng.randint(15, 30)
            extra_m = [(sp := rng.choice(c.witnesses), "says", None, None,
                        f"Witness {sp} says that {rng.choice(TRIVIA_POOL)}")
                       for _ in range(n_extra)]
            extra_b = [(sp := rng.choice(c.witnesses), "says", None, None,
                        f"Witness {sp} says that {rng.choice(TRIVIA_POOL)}")
                       for _ in range(n_extra)]
            lines_m = base_items + extra_m
            lines_b = base_items + extra_b
            rng.shuffle(lines_m)
            rng.shuffle(lines_b)
            out.append(_build_row(
                f"eval-trivia_dup-{i:03d}", axis, [c.phrase], lines_m, lines_b,
                c.witnesses, c.attacks, c.queried, c.facts[c.queried], ALT_Q_BIN,
            ))
        return out

    if axis == "nonce_all":
        for i, row in enumerate(picked):
            c = case_from_row(row)
            seen: set[str] = set()
            w_map = {w: _rand_word(rng, 6, seen) for w in c.witnesses}
            nonce_ph = _rand_word(rng, 5, seen)
            new_w = [w_map[w] for w in c.witnesses]
            new_att = [(w_map[a], w_map[t]) for a, t in c.attacks]
            new_q = w_map[c.queried]
            tgt = dict(new_att)
            new_facts = {w_map[w]: _rand_word(rng, 8, seen) for w in c.facts}
            items = []
            for w in new_w:
                if w in tgt:
                    t = tgt[w]
                    items.append((w, "says", t, nonce_ph, f"Witness {w} says that {t} is {nonce_ph}"))
                else:
                    items.append((w, "says", None, None, f"Witness {w} says that {new_facts[w]}"))
            lines_b = items[:]
            rng.shuffle(lines_b)
            out.append(_build_row(
                f"eval-nonce_all-{i:03d}", axis, [nonce_ph], items, lines_b,
                new_w, new_att, new_q, new_facts[new_q], ALT_Q_BIN,
            ))
        return out

    if axis == "trust":
        for i, row in enumerate(picked):
            c = case_from_row(row)
            base_items = _std_items(c)
            n_extra = rng.randint(15, 30)
            def _mk_trust():
                sp, tr = rng.sample(c.witnesses, 2)
                return (sp, "says", None, None, f"Witness {sp} says they trust {tr}")
            lines_m = base_items + [_mk_trust() for _ in range(n_extra)]
            lines_b = base_items + [_mk_trust() for _ in range(n_extra)]
            rng.shuffle(lines_m)
            rng.shuffle(lines_b)
            out.append(_build_row(
                f"eval-trust-{i:03d}", axis, [c.phrase], lines_m, lines_b,
                c.witnesses, c.attacks, c.queried, c.facts[c.queried], ALT_Q_BIN,
            ))
        return out

    # axis == "hard_names_scale": 100-220 witnesses built from dev cases + INTL/WORD_AND_LOWER names
    cases = [case_from_row(r) for r in sorted_dev]
    facts_pool = sorted({s for c in cases for s in c.facts.values() if not s[:1].isupper()})
    if len(facts_pool) < 12:
        facts_pool = sorted(set(facts_pool) | {t.rstrip(".").lower() for t in TRIVIA_POOL[:15]})
    phrases_pool = sorted({c.phrase for c in cases} | {"a Baron Munchausen", "a quisling"})
    for i in range(n):
        target_n = rng.randint(100, 220)
        pool_size = max(160, target_n)
        # Synthesize larger name pool deterministically without repeating names inside one puzzle
        pool: list[str] = []
        used = set()
        # Inject several lowercase/word names per puzzle
        w_picks = rng.sample(WORD_AND_LOWER_NAMES, k=min(4, len(WORD_AND_LOWER_NAMES)))
        for wn in w_picks:
            if wn not in used:
                used.add(wn)
                pool.append(wn)
        for nm in INTL_NAMES:
            if len(pool) >= pool_size:
                break
            if nm not in used:
                used.add(nm)
                pool.append(nm)
        k_idx = 1
        while len(pool) < pool_size:
            cand = f"{rng.choice(INTL_NAMES)}-{k_idx}"
            if cand not in used:
                used.add(cand)
                pool.append(cand)
            k_idx += 1
        # Reuse large_case topology builder (stars + chains around queried witness)
        c = large_case(rng, pool, facts_pool, phrases_pool)
        # Expand witness count from large_case's 80-150 up to target_n if needed
        if len(c.witnesses) < target_n:
            extra_pool = [x for x in pool if x not in set(c.witnesses)][:target_n - len(c.witnesses)]
            tail = c.witnesses[-1]
            for ew in extra_pool:
                c.attacks.append((ew, tail))
                tail = ew
                c.witnesses.append(ew)
        items = _std_items(c)
        rng.shuffle(items)
        lines_b = items[:]
        out.append(_build_row(
            f"eval-hard_names_scale-{i:03d}", axis, [c.phrase], items, lines_b,
            c.witnesses, c.attacks, c.queried, c.facts[c.queried], ALT_Q_BIN,
        ))
    return out


def make_all(dev_rows: list[dict], n: int = 50, seed: int = SEED) -> dict[str, list[dict]]:
    return {ax: make_axis(ax, dev_rows, n=n, seed=seed) for ax in EVAL_AXES}
