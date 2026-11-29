from argpart.solver import (IN, OUT, UNDEC, answer_binary, answer_multi_label,
                            grounded_labelling)


def chain(n):
    """W1 <- W2 <- ... <- Wn (each witness attacks the previous one)."""
    ws = [f"W{i}" for i in range(1, n + 1)]
    return ws, [(ws[i], ws[i - 1]) for i in range(1, n)]


def test_official_example():
    # Bob and Charlie attack Alice, Dan attacks Charlie.
    ws = ["Alice", "Bob", "Charlie", "Dan"]
    att = [("Bob", "Alice"), ("Charlie", "Alice"), ("Dan", "Charlie")]
    assert answer_binary(ws, att, "Alice") == "no"
    assert sorted(answer_multi_label(ws, att)) == ["Bob", "Dan"]


def test_single_witness_is_believed():
    assert answer_binary(["A"], [], "A") == "yes"


def test_chain_parity():
    # The first argument of a chain of n arguments is IN iff n is odd.
    for n in range(1, 12):
        ws, att = chain(n)
        expected = "yes" if n % 2 == 1 else "no"
        assert answer_binary(ws, att, "W1") == expected, n


def test_star_parity():
    # The centre is IN iff every attached chain has even length.
    def star(lengths):
        ws, att = ["C"], []
        for k, length in enumerate(lengths):
            prev = "C"
            for j in range(length):
                w = f"B{k}_{j}"
                ws.append(w)
                att.append((w, prev))
                prev = w
        return ws, att

    assert answer_binary(*star([2, 2]), "C") == "yes"
    assert answer_binary(*star([2, 1]), "C") == "no"
    assert answer_binary(*star([1, 2]), "C") == "no"
    assert answer_binary(*star([4, 2, 6]), "C") == "yes"


def test_distractors_are_believed():
    ws = ["A", "B", "X", "Y"]
    att = [("B", "A")]
    labels = grounded_labelling(ws, att)
    assert labels == {"A": OUT, "B": IN, "X": IN, "Y": IN}


def test_cycle_terminates_and_is_undecided():
    # Graph from the lecture: no unattacked argument, so everything is UNDEC.
    ws = ["cook", "order_food", "pizza", "taiwanese", "cheese"]
    att = [("cook", "order_food"), ("order_food", "cook"), ("cook", "pizza"),
           ("cook", "taiwanese"), ("pizza", "taiwanese"), ("taiwanese", "pizza"),
           ("taiwanese", "cheese")]
    labels = grounded_labelling(ws, att)
    assert set(labels.values()) == {UNDEC}
    assert answer_multi_label(ws, att) == []


def test_cycle_with_attacker_from_outside():
    # A <-> B, C attacks A: C IN, A OUT, B IN.
    labels = grounded_labelling(["A", "B", "C"], [("A", "B"), ("B", "A"), ("C", "A")])
    assert labels == {"A": OUT, "B": IN, "C": IN}


def test_self_attack_is_undecided():
    assert grounded_labelling(["A"], [("A", "A")]) == {"A": UNDEC}


def test_unknown_names_in_attacks_are_added():
    labels = grounded_labelling(["A"], [("Z", "A")])
    assert labels == {"A": OUT, "Z": IN}


def test_long_chain_no_recursion_limit():
    ws, att = chain(2001)
    assert answer_binary(ws, att, "W1") == "yes"
    assert labels_count(ws, att) == 1001


def labels_count(ws, att):
    return sum(1 for v in grounded_labelling(ws, att).values() if v == IN)
