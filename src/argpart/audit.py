"""Independent checks of a stress-suite puzzle's gold answers (used by scripts/audit_stress.py).

1. Second solver: grounded extension as the least fixed point of the characteristic
   function F(S) = {a | every attacker of a is attacked by S}, iterated from the empty
   set (Dung 1995) — a different algorithm from `solver.py`.
2. Text vs graph: every gold attack (a, t) has a sentence by a naming t that is not a
   non-attack form; every sentence naming another witness without being a gold attack
   is a known non-attack form (denial, question, conditional, retracted belief); every
   witness speaks; every speaker is named in its sentence (or it starts with a pronoun).
3. Synthetic suite only: the graph written by the units equals the gold graph, and
   Steging's closed form agrees with the solver.
4. Rendering: both prompts show every sentence, in the recorded display order, and a
   pronoun sentence ("He also says that ...") always follows a sentence by the same speaker
   (otherwise a reader would give it to someone else).
"""
import re
from collections import Counter

NON_ATTACK = re.compile(r"denies that|not true that|false that|rejects the claim|asks whether|\bif\b|"
                        r"used to think|wonders whether|would be surprised|"
                        # wordings of the synthetic suite (synth.py: DENIALS, DECOYS)
                        r"disputes that|\bis wrong\b|a mistake to think|doubts that|\bwhether\b|, were\b|"
                        r"once believed|not anymore", re.I)
PRONOUN_START = re.compile(r"^((she|he|they|the same witness) also|(moreover|in addition|furthermore), "
                           r"(she|he|they|the same person)|this \w+ also)\b", re.I)


def grounded_by_characteristic_function(args: list[str], attacks: list[tuple[str, str]]) -> set[str]:
    attackers = {a: set() for a in args}
    for x, y in attacks:
        attackers[y].add(x)
    s: set[str] = set()
    while True:
        attacked_by_s = {y for x, y in attacks if x in s}
        nxt = {a for a in args if attackers[a] <= attacked_by_s}
        if nxt == s:
            return s
        s = nxt


def mentions(name: str, text: str) -> int:
    return len(re.findall(rf"(?<![\w-]){re.escape(name.lower())}(?![\w-])", text.lower()))


def name_counter(names: list[str]):
    """Counts of every witness name in a sentence, with one regex (longest names first)."""
    pat = re.compile(r"(?<![\w-])(" + "|".join(sorted((re.escape(n.lower()) for n in names), key=len, reverse=True))
                     + r")(?![\w-])")
    canon = {n.lower(): n for n in names}
    return lambda text: Counter(canon[m] for m in pat.findall(text.lower()))


def audit_row(r: dict) -> list[str]:
    g = r["gold"]
    w, att = g["witnesses"], [tuple(a) for a in g["attacks"]]
    utts = g["utterances"]
    problems = []
    # 1. second solver
    ext = grounded_by_characteristic_function(w, att)
    if {x.lower() for x in ext} != {x.lower() for x in r["multi_label"]}:
        problems.append("SOLVER_T2")
    if g["query_witness"]:
        b = "yes" if g["query_witness"] in ext else "no"
    else:
        b = "yes" if any(s in ext for s in g["stmt_speakers"]) else "no"
    if b != r["binary"]:
        problems.append("SOLVER_T1")
    # 2. text vs graph
    count = name_counter(w)
    named = [(sp, u, count(u)) for sp, u in utts]
    edges = set(att)
    for a, t in att:
        carriers = [u for sp, u, c in named if sp == a and c[t] >= (2 if a == t else 1)]
        if not carriers:
            problems.append(f"EDGE_WITHOUT_TEXT {a}->{t}")
        elif all(NON_ATTACK.search(" ".join(u.split())) for u in carriers):
            # the only sentences that could carry the attack are denials / questions / ...:
            # the gold says "attack", the text says "no attack"
            problems.append(f"EDGE_ON_NON_ATTACK {a}->{t}")
    for sp, u, c in named:
        if sp is None:
            if c:
                problems.append("NOISE_NAMES_A_WITNESS")
            continue
        if not c[sp] and not PRONOUN_START.match(u):
            problems.append(f"SPEAKER_NOT_IN_SENTENCE {sp}")
        for x in c:
            if x != sp and (sp, x) not in edges and not NON_ATTACK.search(" ".join(u.split())):
                problems.append(f"UNEXPLAINED {sp} mentions {x}: {u[:80]}")
    if set(w) - {sp for sp, _ in utts}:
        problems.append("SILENT_WITNESS")
    # synthetic suite: the graph written by the units equals the gold graph, and the
    # closed form (Steging's parity rule) gives the same answers as the solver
    if "kinds" in g:
        from_units = {(sp.lower(), t.lower()) for (sp, _), tt in zip(utts, g["utt_targets"]) if sp for t in tt}
        if from_units != {(a.lower(), t.lower()) for a, t in att}:
            problems.append("UNITS_NOT_GRAPH")
        for (sp, u), k, tt in zip(utts, g["kinds"], g["utt_targets"]):
            if (k in ("attack", "multi", "content", "self", "coref")) != bool(tt):
                problems.append(f"KIND_WITHOUT_TARGETS {k}: {u[:50]}")
    cf = g.get("closed_form")
    if cf and (cf["binary"] != r["binary"] or {x.lower() for x in cf["multi_label"]}
               != {x.lower() for x in r["multi_label"]}):
        problems.append("CLOSED_FORM")
    # 3. rendering: each prompt shows exactly the sentences, in the recorded order, and a
    # pronoun sentence ("She also says that ...") comes right after a sentence by the same speaker
    for key, okey in (("binary_prompt", "order_binary"), ("multi_label_prompt", "order_multi")):
        order = g.get(okey)
        if sorted(order or []) != list(range(len(utts))):
            problems.append(f"BAD_ORDER {okey}")
            continue
        flat, cursor = " ".join(r[key].split()).lower(), 0
        for i in order:
            pos = flat.find(" ".join(utts[i][1].split()).lower(), cursor)
            if pos < 0:
                problems.append(f"NOT_RENDERED in {key} (in order): {utts[i][1][:60]}")
                break
            cursor = pos + 1
        for k, i in enumerate(order):
            sp, u = utts[i]
            if sp is not None and PRONOUN_START.match(u.strip()):
                prev = utts[order[k - 1]][0] if k else None
                if prev != sp:
                    problems.append(f"PRONOUN_AFTER_OTHER_SPEAKER in {key}: {sp} after {prev}: {u[:50]}")
    return problems


