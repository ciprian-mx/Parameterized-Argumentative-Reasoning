"""Structural metadata of an attack graph (size, depth, shape, cycles)."""
from __future__ import annotations

from collections import defaultdict

from .solver import build_attackers


def has_cycle(attackers: dict) -> bool:
    color: dict = {}
    for start in attackers:
        if start in color:
            continue
        stack = [(start, iter(attackers[start]))]
        color[start] = 1
        while stack:
            node, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                color[node] = 2
                stack.pop()
            elif color.get(nxt) == 1:
                return True
            elif nxt not in color:
                color[nxt] = 1
                stack.append((nxt, iter(attackers[nxt])))
    return False


def depth_into(node, attackers: dict) -> int:
    """Length (in edges) of the longest attack path that ends at `node`.
    Assumes an acyclic graph; nodes on a cycle are visited once."""
    memo: dict = {}
    stack = [(node, False)]
    on_path: set = set()
    while stack:
        n, done = stack.pop()
        if done:
            on_path.discard(n)
            memo[n] = max((memo.get(a, 0) + 1 for a in attackers[n]), default=0)
            continue
        if n in memo or n in on_path:
            continue
        on_path.add(n)
        stack.append((n, True))
        for a in attackers[n]:
            if a not in memo and a not in on_path:
                stack.append((a, False))
    return memo.get(node, 0)


def component_of(node, witnesses: list, attacks: list) -> set:
    adj = defaultdict(set)
    for a, b in attacks:
        adj[a].add(b)
        adj[b].add(a)
    seen, stack = {node}, [node]
    while stack:
        n = stack.pop()
        for m in adj[n]:
            if m not in seen:
                seen.add(m)
                stack.append(m)
    return seen


def shape(node, witnesses: list, attacks: list) -> str:
    """Shape of the weakly connected component containing `node`.
    single: no attacks; chain: every in- and out-degree <= 1; star: only `node` has
    in-degree > 1; tree: in-degree > 1 elsewhere as well; multi_target: someone attacks
    several witnesses; cyclic: contains a cycle."""
    comp = component_of(node, witnesses, attacks)
    sub = list(dict.fromkeys((a, b) for a, b in attacks if a in comp and b in comp))
    if not sub:
        return "single"
    attackers = build_attackers(comp, sub)
    if has_cycle(attackers):
        return "cyclic"
    out_deg = defaultdict(int)
    for a, _ in sub:
        out_deg[a] += 1
    if any(d > 1 for d in out_deg.values()):
        return "multi_target"
    multi = [n for n, atts in attackers.items() if len(atts) > 1]
    if not multi:
        return "chain"
    if multi == [node]:
        return "star"
    return "tree"


QUERY_KEYS = ("query_in_degree", "query_depth", "query_component_size", "n_outside_query_component", "shape")


def graph_metadata(witnesses: list, attacks: list, queried: str | None = None) -> dict:
    """Size, degrees, cycles, depth; the query_* keys and `shape` are always present
    (None when the queried witness is unknown, e.g. on a layout the parser cannot read)."""
    attacks = list(dict.fromkeys((a, b) for a, b in attacks))
    attackers = build_attackers(witnesses, attacks)
    out_deg = defaultdict(int)
    for a, _ in attacks:
        out_deg[a] += 1
    in_attack = {a for a, _ in attacks} | {b for _, b in attacks}
    cyc = has_cycle(attackers)
    meta = {
        "n_witnesses": len(witnesses),
        "n_attacks": len(attacks),
        "n_isolated": sum(1 for w in witnesses if w not in in_attack),
        "max_in_degree": max((len(v) for v in attackers.values()), default=0),
        "max_out_degree": max(out_deg.values(), default=0),
        "has_cycle": cyc,
        "max_depth": None if cyc else max((depth_into(w, attackers) for w in attackers), default=0),
    }
    meta.update(dict.fromkeys(QUERY_KEYS))
    if queried is not None and queried in attackers:
        comp = component_of(queried, witnesses, attacks)
        meta.update({
            "query_in_degree": len(attackers[queried]),
            "query_depth": None if cyc else depth_into(queried, attackers),
            "query_component_size": len(comp),
            "n_outside_query_component": len(set(witnesses) - comp),
            "shape": shape(queried, witnesses, attacks),
        })
    return meta
