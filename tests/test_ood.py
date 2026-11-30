import random

from argpart.llm_extract import segment
from argpart.ood import AXES, make_axis
from argpart.solver import answer_multi_label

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
            assert sorted(r["multi_label"]) == sorted(answer_multi_label(g["witnesses"], [tuple(a) for a in g["attacks"]]))
            assert r["binary"] in ("yes", "no")


def test_axes_change_the_surface():
    steg = make_axis("steging", [ROW], n=1)[0]["multi_label_prompt"]
    assert "witness Grayson is lying." in steg and "Question:" in steg
    names = make_axis("names", [ROW], n=1)[0]
    assert set(names["gold"]["witnesses"]).isdisjoint({"Sophia", "Grayson", "Aria", "Aidan"}) or \
        any(" " in w for w in names["gold"]["witnesses"])
