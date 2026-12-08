
from argpart.audit import grounded_by_characteristic_function
from argpart.llm_extract import segment
from argpart.ood import AXES, make_axis

LINES = ["Witness Sophia says that Grayson is a spy", "Witness Grayson says that the account was hacked",
         "Witness Aria says that Sophia is a spy", "Witness Aidan says that the car is red"]
HEAD = ("The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless there is believable testimony that they are a spy. Now consider the\nfollowing facts:\n\n")
ROW = {"id": "train-9999",
       "binary_prompt": HEAD + "\n".join(LINES) + "\n\nFinal question: can we believe that the account was hacked?",
       "multi_label_prompt": HEAD + "\n".join(LINES) + "\n\nFinal question: which witnesses can be believed?"}


def test_every_axis_is_consistent():
    for axis in [a for a in AXES if a != "large"]:  # "large" needs a real pool of names
        rows = make_axis(axis, [ROW] * 3, n=3)
        for r in rows:
            g = r["gold"]
            for key, gl in (("binary_prompt", "lines_binary"), ("multi_label_prompt", "lines_multi")):
                assert len(segment(r[key]).testimonies) == len(g[gl])
            # gold vs a second, independent solver (the generator itself uses solver.py)
            ins = grounded_by_characteristic_function(g["witnesses"], [tuple(a) for a in g["attacks"]])
            assert set(r["multi_label"]) == ins and len(r["multi_label"]) == len(ins), (axis, r["id"])
            assert r["binary"] == ("yes" if g["queried"] in ins else "no"), (axis, r["id"])


def test_axes_change_the_surface():
    steg = make_axis("steging", [ROW], n=1)[0]["multi_label_prompt"]
    assert "witness Grayson is lying." in steg and "Question:" in steg
    names = make_axis("names", [ROW], n=1)[0]
    assert set(names["gold"]["witnesses"]).isdisjoint({"Sophia", "Grayson", "Aria", "Aidan"}) or \
        any(" " in w for w in names["gold"]["witnesses"])


def test_large_case_builds_valid_graph():
    import random
    from argpart.ood import large_case
    names = [f"Witness{i}" for i in range(160)]
    facts = [f"the item {i} was moved" for i in range(20)]
    c = large_case(random.Random(0), names, facts, ["lying"])
    assert 80 <= len(c.witnesses) <= 150
    ins = grounded_by_characteristic_function(c.witnesses, c.attacks)
    assert c.queried in c.facts and len(ins) > 0
