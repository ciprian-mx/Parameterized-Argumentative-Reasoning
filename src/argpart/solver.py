"""Grounded semantics for abstract argumentation frameworks (Dung, 1995).

Each witness is an argument; "X says that Y is <attack phrase>" is an attack X -> Y.
Labelling:
    IN    - every attacker is OUT (unattacked arguments are IN)
    OUT   - at least one attacker is IN
    UNDEC - neither (only possible when the graph contains a cycle)

The labelling is computed as a fixed point, so cyclic graphs (e.g. produced by
extraction errors) terminate and leave the arguments on the cycle UNDEC.
A witness is believed if and only if it is labelled IN.
"""
from __future__ import annotations

from typing import Hashable, Iterable

IN, OUT, UNDEC = "IN", "OUT", "UNDEC"


def build_attackers(arguments: Iterable[Hashable],
                    attacks: Iterable[tuple[Hashable, Hashable]]) -> dict:
    """Map each argument to the set of its attackers. Arguments that appear only
    in attacks are added as well."""
    attackers: dict = {a: set() for a in arguments}
    for attacker, target in attacks:
        attackers.setdefault(attacker, set())
        attackers.setdefault(target, set()).add(attacker)
    return attackers


def grounded_labelling(arguments: Iterable[Hashable],
                       attacks: Iterable[tuple[Hashable, Hashable]]) -> dict:
    attackers = build_attackers(arguments, attacks)
    label: dict = {}
    changed = True
    while changed:
        changed = False
        for arg, atts in attackers.items():
            if arg in label:
                continue
            if all(label.get(b) == OUT for b in atts):
                label[arg] = IN
                changed = True
            elif any(label.get(b) == IN for b in atts):
                label[arg] = OUT
                changed = True
    return {arg: label.get(arg, UNDEC) for arg in attackers}


def believed(arguments: Iterable[Hashable],
             attacks: Iterable[tuple[Hashable, Hashable]]) -> list:
    """Arguments labelled IN, in their original order."""
    labels = grounded_labelling(arguments, attacks)
    return [a for a, lab in labels.items() if lab == IN]


def answer_binary(arguments: Iterable[Hashable],
                  attacks: Iterable[tuple[Hashable, Hashable]],
                  queried: Hashable) -> str:
    """Task 1: "yes" if the witness who made the queried statement is believed."""
    labels = grounded_labelling(arguments, attacks)
    return "yes" if labels.get(queried) == IN else "no"


def answer_multi_label(arguments: Iterable[Hashable],
                       attacks: Iterable[tuple[Hashable, Hashable]]) -> list:
    """Task 2: every believed witness."""
    return believed(arguments, attacks)
