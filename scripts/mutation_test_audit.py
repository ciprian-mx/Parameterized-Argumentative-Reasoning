"""How good is the stress-gold audit? Inject known bugs and count how many it catches.

Each mutation imitates a generator bug that could slip into the gold. The audit
(`argpart.audit.audit_row`) must report every mutated puzzle; a mutation it misses is a
blind spot. Graph mutations recompute the answers from the (wrong) graph, as a buggy
generator would, so only the text-vs-graph checks can catch them.

    python scripts/mutation_test_audit.py                    # every stress puzzle, every mutation
    python scripts/mutation_test_audit.py --dir data/synth   # the synthetic suite

Prints "ALL CAUGHT" and exits with 0 only if every injected bug was reported.
"""
import argparse
import copy
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

from argpart import PROJECT_ROOT
from argpart.audit import CONTENT_ATTACK, NON_ATTACK, PRONOUN_START, _osa_distance, audit_row, mentions
from argpart.data import load_jsonl
from argpart.solver import answer_multi_label, believed


def phrase_of(r):
    m = re.search(r"testimony that they are (.+?)\.", r["multi_label_prompt"])
    return m.group(1) if m else "lying"


def regold(r):
    g = r["gold"]
    att = [tuple(a) for a in g["attacks"]]
    r["multi_label"] = answer_multi_label(g["witnesses"], att)
    ins = set(believed(g["witnesses"], att))
    r["binary"] = ("yes" if g["query_witness"] in ins else "no") if g["query_witness"] else \
        ("yes" if any(s in ins for s in g["stmt_speakers"]) else "no")


def replace_sentence(r, old, new):
    for i, (s, u) in enumerate(r["gold"]["utterances"]):
        if u == old:
            r["gold"]["utterances"][i] = [s, new]
    for k in ("binary_prompt", "multi_label_prompt"):
        r[k] = r[k].replace(old, new)


def m_drop_edge(r, rng):
    edges = r["gold"]["attacks"]          # self-attacks included
    if not edges:
        return False
    r["gold"]["attacks"].remove(rng.choice(edges))
    regold(r)
    return True


def m_drop_self_attack(r, rng):
    """A generator that forgets the self-attack of "Witness S says that S is lying"."""
    selfs = [a for a in r["gold"]["attacks"] if a[0] == a[1]]
    if not selfs:
        return False
    r["gold"]["attacks"].remove(rng.choice(selfs))
    regold(r)
    return True


def m_wrong_question(r, rng):
    """The question asks about something else than the gold statement / witness."""
    g = r["gold"]
    lines = r["binary_prompt"].split("\n")
    k = next((i for i, ln in enumerate(lines) if re.match(r"^(?:final\s+)?question\b", ln, re.I)), None)
    if k is None:
        return False
    if g.get("query_witness"):
        others = [w for w in g["witnesses"] if w.lower() not in g["query_witness"].lower()
                  and g["query_witness"].lower() not in w.lower()]
        new = re.sub(re.escape(g["query_witness"]), others[0] if others else "Nobody", lines[k], flags=re.I)
    elif "stmt" in g:
        new = re.sub(re.escape(g["stmt"]), "pigs can fly", lines[k], flags=re.I)
    else:
        return False
    if new == lines[k]:
        return False
    lines[k] = new
    r["binary_prompt"] = "\n".join(lines)
    return True


def m_wrong_stmt_speaker(r, rng):
    """Gold stmt_speakers names a witness who did not make the queried statement."""
    g = r["gold"]
    if g.get("query_witness") or "stmt" not in g:
        return False
    others = [w for w in g["witnesses"] if w not in g["stmt_speakers"]]
    if not others:
        return False
    g["stmt_speakers"] = [rng.choice(others)]
    regold(r)
    return True


ENGLISH_PHRASES = ["not credible", "a fraud", "unreliable", "a spy"]


def m_english_phrase(r, rng):
    """The bug found by the external audit (Dec 4): an attack sentence keeps an English
    phrase after the rule switched to an invented one, and the gold still counts it."""
    p, g = phrase_of(r), r["gold"]
    alt = rng.choice([e for e in ENGLISH_PHRASES if e not in p and p not in e])
    for a, t in rng.sample(g["attacks"], len(g["attacks"])):
        for s, u in g["utterances"]:
            if s == a and mentions(t, u) and p in u and not NON_ATTACK.search(u) and not CONTENT_ATTACK.search(u):
                replace_sentence(r, u, _replace_phrase(u, p, alt))
                return True
    return False


def _replace_phrase(u: str, p: str, alt: str) -> str:
    """Every use of the phrase in the sentence, typos included (noise axes)."""
    words, k, i, out = u.split(" "), len(p.split()), 0, []
    while i < len(words):
        win = " ".join(words[i:i + k])
        core = win.rstrip(".,;:!?\"'")
        if _osa_distance(core.lower(), p.lower()) <= 1:
            out.append(alt + win[len(core):])
            i += k
        else:
            out.append(words[i])
            i += 1
    return " ".join(out)


def m_add_edge(r, rng):
    g = r["gold"]
    for _ in range(20):
        a, t = rng.sample(g["witnesses"], 2)
        said = [u for s, u in g["utterances"] if s == a]
        if [a, t] not in g["attacks"] and not any(mentions(t, u) for u in said):
            g["attacks"].append([a, t])
            regold(r)
            return True
    return False


def m_attack_to_denial(r, rng):
    g = r["gold"]
    for a, t in rng.sample(g["attacks"], len(g["attacks"])):
        if a == t:
            continue
        for s, u in g["utterances"]:
            if s == a and mentions(t, u) and not NON_ATTACK.search(u):
                replace_sentence(r, u, f"Witness {a} denies that {t} is {phrase_of(r)}")
                return True
    return False


def m_denial_to_attack(r, rng):
    g = r["gold"]
    edges = {tuple(x) for x in g["attacks"]}
    for s, u in g["utterances"]:
        if s and NON_ATTACK.search(u):
            for x in g["witnesses"]:
                if x != s and mentions(x, u) and (s, x) not in edges:
                    replace_sentence(r, u, f"Witness {s} says that {x} is {phrase_of(r)}")
                    return True
    facts = [(s, u) for s, u in g["utterances"] if s and not any(mentions(x, u) for x in g["witnesses"] if x != s)]
    if not facts:
        return False
    s, u = rng.choice(facts)
    cands = [w for w in g["witnesses"] if w != s and (s, w) not in edges]   # a new attack, not a repeat
    if not cands:
        return False
    x = rng.choice(cands)
    replace_sentence(r, u, f"Witness {s} says that {x} is {phrase_of(r)}")
    return True


def m_swap_target(r, rng):
    g = r["gold"]
    for a, t in rng.sample(g["attacks"], len(g["attacks"])):
        others = [w for w in g["witnesses"] if w not in (a, t) and not any(w in x or x in w for x in (a, t))]
        for s, u in g["utterances"]:
            if s == a and a != t and mentions(t, u) == 1 and others:
                new = re.sub(rf"(?<![\w-]){re.escape(t)}(?![\w-])", rng.choice(others), u, count=1, flags=re.I)
                if new == u:
                    continue
                replace_sentence(r, u, new)
                return True
    return False


def m_wrong_answer(r, rng):
    if rng.random() < 0.5 or not r["multi_label"]:
        r["binary"] = "no" if r["binary"] == "yes" else "yes"
    else:
        r["multi_label"] = r["multi_label"][1:]
    return True


def m_drop_rendered(r, rng):
    s, u = rng.choice(r["gold"]["utterances"])
    if u not in r["multi_label_prompt"]:
        return False
    r["multi_label_prompt"] = r["multi_label_prompt"].replace(u, "", 1)
    return True


def m_wrong_speaker(r, rng):
    g = r["gold"]
    cand = [i for i, (s, u) in enumerate(g["utterances"]) if s]
    i = rng.choice(cand)
    s = g["utterances"][i][0]
    other = rng.choice([w for w in g["witnesses"] if w != s])
    g["utterances"][i][0] = other
    g["attacks"] = [[other if a == s else a, t] for a, t in g["attacks"]]   # graph follows the wrong speaker
    regold(r)
    return True


def _swap_in_binary(r, a, b, update_order):
    """Swap the sentences at display positions a and b of the binary prompt."""
    g = r["gold"]
    order, utts, p = g["order_binary"], g["utterances"], r["binary_prompt"]
    u, v = utts[order[a]][1], utts[order[b]][1]
    if p.count(u) != 1 or p.count(v) != 1 or u in v or v in u:
        return False
    r["binary_prompt"] = p.replace(u, "\0", 1).replace(v, u, 1).replace("\0", v, 1)
    if update_order:
        order[a], order[b] = order[b], order[a]
    return True


def m_detach_pronoun(r, rng):
    """The bug found on Dec 3: shuffling the binary prompt moved "He also says ..." away
    from its speaker, so a reader gives the attack to someone else."""
    g = r["gold"]
    order, utts = g["order_binary"], g["utterances"]
    pron = [k for k, i in enumerate(order) if utts[i][0] and PRONOUN_START.match(utts[i][1].strip())]
    if not pron:
        return False
    k = rng.choice(pron)
    sp = utts[order[k]][0]
    for m in rng.sample(range(len(order)), len(order)):
        if m == k:
            continue
        new = order[:]
        new[k], new[m] = new[m], new[k]
        before = utts[new[m - 1]][0] if m else None
        if before != sp and _swap_in_binary(r, k, m, update_order=True):
            return True
    return False


def m_misordered_render(r, rng):
    """The prompt shows two sentences in another order than the one recorded."""
    n = len(r["gold"]["order_binary"])
    if n < 2:
        return False
    for _ in range(10):
        a, b = rng.sample(range(n), 2)
        if _swap_in_binary(r, a, b, update_order=False):
            return True
    return False


MUTATIONS = {"drop_edge": m_drop_edge, "add_edge": m_add_edge, "attack_to_denial": m_attack_to_denial,
             "denial_to_attack": m_denial_to_attack, "swap_target": m_swap_target,
             "wrong_answer": m_wrong_answer, "drop_rendered": m_drop_rendered, "wrong_speaker": m_wrong_speaker,
             "detach_pronoun": m_detach_pronoun, "misordered_render": m_misordered_render,
             "drop_self_attack": m_drop_self_attack, "wrong_question": m_wrong_question,
             "wrong_stmt_speaker": m_wrong_stmt_speaker, "english_phrase": m_english_phrase}


def run(rows: list[dict], seed: int = 0) -> dict:
    rng = random.Random(seed)
    res = {k: Counter() for k in MUTATIONS}
    for r in rows:
        if probs := audit_row(r):
            raise RuntimeError(f"clean puzzle failed audit: {r['id']}: {probs}")
        for name, fn in MUTATIONS.items():
            m = copy.deepcopy(r)
            if not fn(m, rng):
                continue
            res[name]["applied"] += 1
            res[name]["caught"] += bool(audit_row(m))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(PROJECT_ROOT / "data" / "stress"))
    args = ap.parse_args()
    # "huge" (500-1,000 witnesses) is skipped: the mutations scan every name in every sentence,
    # and the generator code paths it uses are the same as for the other axes.
    rows = [r for f in sorted(Path(args.dir).glob("*.jsonl")) if f.stem != "huge" for r in load_jsonl(f)]
    res = run(rows)
    print(f"{'mutation':18s} {'applied':>8s} {'caught':>8s}  rate")
    missed = 0
    never_applied = []
    for k, c in res.items():
        if not c["applied"]:
            never_applied.append(k)
            rate = "n/a (NEVER APPLIED)"
        else:
            rate = f"{c['caught'] / c['applied']:.3f}"
        print(f"{k:18s} {c['applied']:8d} {c['caught']:8d}  {rate}")
        missed += c["applied"] - c["caught"]
    ok = missed == 0 and not never_applied
    print("ALL CAUGHT" if ok else f"MISSED {missed} injected bugs; never applied: {never_applied}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
