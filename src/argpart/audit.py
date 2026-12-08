"""Independent checks of a stress-suite puzzle's gold answers (used by scripts/audit_stress.py).

1. Second solver: grounded extension as the least fixed point of the characteristic
   function F(S) = {a | every attacker of a is attacked by S}, iterated from the empty
   set (Dung 1995) — a different algorithm from `solver.py`.
2. Text vs graph: every gold attack (a, t) has a sentence by a naming t that is not a
   non-attack form, and that sentence uses the rule's attack phrase (or a typo of it, or
   says the witness lied); every sentence naming another witness — or its own speaker
   twice — without being a gold attack is a known non-attack form (denial, question,
   conditional, retracted belief); every witness speaks and every speaker is a witness;
   every speaker is named in its sentence (or it starts with a pronoun); the question
   asks about the gold statement (or the gold witness).
3. Synthetic suite only: the graph written by the units equals the gold graph, and
   Steging's closed form agrees with the solver.
4. Rendering: both prompts show every sentence, in the recorded display order, and a
   pronoun sentence ("He also says that ...") always follows a sentence by the same speaker
   (otherwise a reader would give it to someone else).
"""
import re
from collections import Counter

# The non-attack wordings of the generators, phrase by phrase (a bare "if" or "whether"
# anywhere would also excuse a real attack that happens to contain the word).
NON_ATTACK = re.compile(
    # stress.py: DENIALS, DECOYS
    r"denies that|not true that|false that|rejects the claim|asks whether|used to think|"
    # a conditional clause, also after a rewrite: "that if ...", "According to X, if ...",
    # "X's claim: if ...", '"If ...'
    r"(?:\bthat|[,:\"]|^)\s*if\b|"
    r"wonders whether|would be surprised if|"
    # synth.py: DENIALS, DECOYS
    r"disputes that|accusation that .+ is wrong|a mistake to think|doubts that|asks the court whether|"
    r"unsure whether|, were\b|once believed|not anymore", re.I)
# "X lied", "X's testimony is false", "nothing X said is true": an attack on the testimony
# itself (D15), which needs no attack phrase.
CONTENT_ATTACK = re.compile(
    r"\b(?:is a lie|lied|not telling the truth|testimony is false|said is untrue|"
    r"made up their testimony|nothing .+ said is true|account is fabricated)\b",
    re.IGNORECASE,
)
RULE_PHRASE = re.compile(r"believable testimony that (?:they|he|she|it) (?:are|is) (.+?)\.(?:\s|$)", re.I)
PRONOUN_START = re.compile(
    r"^((she|he|they|the same (?:witness|source|expert|agent|informant)) also|"
    r"(moreover|in addition|furthermore), (she|he|they|the same person)|this \w+ also)\b",
    re.I,
)


def grounded_by_characteristic_function(args: list[str], attacks: list[tuple[str, str]]) -> set[str]:
    args = list(dict.fromkeys(list(args) + [x for e in attacks for x in e]))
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
    if not names:
        return lambda text: Counter()
    pat = re.compile(r"(?<![\w-])(" + "|".join(sorted((re.escape(n.lower()) for n in names), key=len, reverse=True))
                     + r")(?![\w-])")
    canon = {n.lower(): n for n in names}
    return lambda text: Counter(canon[m] for m in pat.findall(text.lower()))


def _edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def _osa_distance(a: str, b: str) -> int:
    """Optimal string alignment (Damerau-Levenshtein) distance: a single adjacent
    transposition (stress.py typos) or single insertion/deletion/substitution (synth.py
    typos) counts as 1 edit."""
    la, lb = len(a), len(b)
    d = [[0] * (lb + 1) for _ in range(la + 1)]
    for i in range(la + 1):
        d[i][0] = i
    for j in range(lb + 1):
        d[0][j] = j
    for i in range(1, la + 1):
        for j in range(1, lb + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[la][lb]


def uses_phrase(sentence: str, phrase: str) -> bool:
    """The rule's attack phrase (whole-word), or a single typo of it (noise axes: at most
    1 Damerau-Levenshtein edit), or a claim that the witness lied (content attacks)."""
    flat = " ".join(sentence.split()).lower()
    p = phrase.lower()
    if re.search(rf"(?<![\w-]){re.escape(p)}(?![\w-])", flat) or CONTENT_ATTACK.search(flat):
        return True
    words, k = flat.split(), len(p.split())
    return any(_osa_distance(" ".join(words[i:i + k]).strip(".,;:!?\"'"), p) <= 1
               for i in range(len(words) - k + 1))


def audit_row(r: dict) -> list[str]:
    g = r["gold"]
    w, att = g["witnesses"], [tuple(a) for a in g["attacks"]]
    utts = g["utterances"]
    problems = []
    # 1. second solver
    ext = grounded_by_characteristic_function(w, att)
    ext_low = {x.lower() for x in ext}
    if ext_low != {x.lower() for x in r["multi_label"]}:
        problems.append("SOLVER_T2")
    if g["query_witness"]:
        b = "yes" if g["query_witness"].lower() in ext_low else "no"
    else:
        b = "yes" if any(s.lower() in ext_low for s in g["stmt_speakers"]) else "no"
    if b != str(r["binary"]).lower():
        problems.append("SOLVER_T1")
    # 2. text vs graph
    count = name_counter(w)
    named = [(sp, u, count(u)) for sp, u in utts]
    edges = set(att)
    m = RULE_PHRASE.search(" ".join(r["multi_label_prompt"].split()))
    phrase = m.group(1) if m else None
    for a, t in att:
        carriers = [u for sp, u, c in named if sp == a and c[t] >= (2 if a == t else 1)]
        if not carriers:
            problems.append(f"EDGE_WITHOUT_TEXT {a}->{t}")
        elif all(NON_ATTACK.search(" ".join(u.split())) for u in carriers):
            # the only sentences that could carry the attack are denials / questions / ...:
            # the gold says "attack", the text says "no attack"
            problems.append(f"EDGE_ON_NON_ATTACK {a}->{t}")
        elif phrase and not any(uses_phrase(u, phrase) for u in carriers):
            # "Y is not credible" while the rule says "trevulous": not an attack in the
            # sense of the rule, yet the gold counts it
            problems.append(f"ATTACK_WITHOUT_RULE_PHRASE {a}->{t}")
    for sp, u, c in named:
        if sp is None:
            if c:
                problems.append("NOISE_NAMES_A_WITNESS")
            continue
        if not c[sp] and not PRONOUN_START.match(u):
            problems.append(f"SPEAKER_NOT_IN_SENTENCE {sp}")
        non_attack = NON_ATTACK.search(" ".join(u.split()))
        for x in c:
            if x != sp and (sp, x) not in edges and not non_attack:
                problems.append(f"UNEXPLAINED {sp} mentions {x}: {u[:80]}")
        if c[sp] >= 2 and (sp, sp) not in edges and not non_attack:
            problems.append(f"UNEXPLAINED_SELF {sp}: {u[:80]}")
    speakers = {sp for sp, _ in utts if sp is not None}
    if set(w) - speakers:
        problems.append("SILENT_WITNESS")
    if speakers - set(w):
        problems.append("PHANTOM_SPEAKER")
    # the question asks about the gold statement / witness (outside the testimonies),
    # and every speaker in stmt_speakers actually uttered stmt
    rest = " ".join(r["binary_prompt"].split()).lower()
    for _, u in sorted(utts, key=lambda x: -len(x[1])):
        rest = rest.replace(" ".join(u.split()).lower(), " ")
    if g.get("query_witness"):
        if not mentions(g["query_witness"], rest):
            problems.append("QUESTION_NOT_ABOUT_GOLD_WITNESS")
    elif "stmt" not in g:
        problems.append("MISSING_GOLD_STMT")
    else:
        stmt_low = " ".join(g["stmt"].split()).lower()
        if stmt_low not in rest:
            problems.append("QUESTION_NOT_ABOUT_GOLD_STATEMENT")
        stmt_words = stmt_low.split()
        for sp in g["stmt_speakers"]:
            sp_utts = [" ".join(u.split()).lower() for s, u in utts if s and s.lower() == sp.lower()]
            ok_sp = any(
                stmt_low in u or (
                    len(u.split()) >= len(stmt_words)
                    and any(_osa_distance(" ".join(u.split()[j:j + len(stmt_words)]).strip(".,;:!?\"'"), stmt_low) <= 1
                            for j in range(len(u.split()) - len(stmt_words) + 1))
                )
                for u in sp_utts
            )
            if not ok_sp:
                problems.append(f"STMT_SPEAKER_DID_NOT_SAY_STMT {sp}")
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
            needle = " ".join(utts[i][1].split()).lower()
            pos = flat.find(needle, cursor)
            if pos < 0:
                problems.append(f"NOT_RENDERED in {key} (in order): {utts[i][1][:60]}")
                break
            cursor = pos + len(needle)    # the next sentence starts after this one
        for k, i in enumerate(order):
            sp, u = utts[i]
            if sp is not None and PRONOUN_START.match(u.strip()):
                prev = utts[order[k - 1]][0] if k else None
                if prev != sp:
                    problems.append(f"PRONOUN_AFTER_OTHER_SPEAKER in {key}: {sp} after {prev}: {u[:50]}")
    return problems


