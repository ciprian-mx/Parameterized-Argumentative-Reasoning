from argpart.audit import PRONOUN_START, audit_row, grounded_by_characteristic_function
from argpart.llm_extract import segment
from argpart.ood import case_from_row
from argpart.stress import AXES, base, make_axis, t_cycles, t_multitarget

HEAD = ("The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless there is believable testimony that they are a spy. Now consider the\nfollowing facts:\n\n")
LINES = ["Witness Sophia says that Grayson is a spy", "Witness Grayson says that the account was hacked",
         "Witness Aria says that Sophia is a spy", "Witness Aidan says that the car is red",
         "Witness Mia says that Aria is a spy", "Witness Leo says that the door was open"]
ROW = {"id": "train-9999",
       "binary_prompt": HEAD + "\n".join(LINES) + "\n\nFinal question: can we believe that the account was hacked?",
       "multi_label_prompt": HEAD + "\n".join(LINES) + "\n\nFinal question: which witnesses can be believed?"}


def test_every_axis_is_consistent():
    for axis in [a for a in AXES if a != "huge"]:          # "huge" needs hundreds of names
        for r in make_axis(axis, [ROW] * 4, n=4):
            g = r["gold"]
            # gold vs a second, independent solver (the generator itself uses solver.py)
            ins = grounded_by_characteristic_function(g["witnesses"], [tuple(a) for a in g["attacks"]])
            assert set(r["multi_label"]) == ins and len(r["multi_label"]) == len(ins), (axis, r["id"])
            text = r["multi_label_prompt"].lower()
            assert all(w.lower() in text for w in g["witnesses"]), (axis, r["id"])
            assert not audit_row(r), (axis, r["id"], audit_row(r))


def test_multitarget_never_creates_a_cycle_and_cycles_do():
    import random
    sp = t_multitarget(base(case_from_row(ROW)), random.Random(0))
    assert len(sp.attacks) > 3
    from argpart.metadata import build_attackers, has_cycle
    assert not has_cycle(build_attackers(sp.witnesses, sp.attacks))
    sp = t_cycles(base(case_from_row(ROW)), random.Random(1))
    assert has_cycle(build_attackers(sp.witnesses, sp.attacks))


def test_layouts_are_rendered():
    rows = make_axis("layout", [ROW] * 30, n=30)
    layouts = {r["gold"]["layout"] for r in rows}
    assert {"numbered", "bullets", "no_colon", "question_first", "rule_after"} <= layouts
    numbered = next(r for r in rows if r["gold"]["layout"] == "numbered")
    assert segment(numbered["multi_label_prompt"]).testimonies[0].startswith("1. Witness")


def test_pronoun_sentences_stay_with_their_speaker():
    """Regression (Dec 3): the binary prompt was shuffled line by line, so "He also says
    that X is a spy" landed after another witness's sentence and changed who attacks X."""
    seen = 0
    for axis in ("coref", "combo", "mega"):
        for r in make_axis(axis, [ROW] * 30, n=30):
            g = r["gold"]
            utts = g["utterances"]
            for okey in ("order_binary", "order_multi"):
                order = g[okey]
                for k, i in enumerate(order):
                    sp, u = utts[i]
                    if sp and PRONOUN_START.match(u.strip()):
                        seen += 1
                        assert k > 0 and utts[order[k - 1]][0] == sp, (axis, r["id"], okey)
    assert seen > 50


def test_huge_case_and_generator_hygiene():
    import random
    from argpart.stress import huge_case, t_content, t_vocabulary
    names = [f"Name{i} Smith" for i in range(1050)]
    facts = [f"the door {i} was locked" for i in range(30)]
    c = huge_case(random.Random(0), names, facts, ["lying"])
    assert 500 <= len(c.witnesses) <= 1000
    # t_content updates lookalike distractors to the new rule phrase "lying"
    r_look = dict(ROW)
    r_look["binary_prompt"] = r_look["binary_prompt"].replace("the car is red", "Yara is a spy")
    r_look["multi_label_prompt"] = r_look["multi_label_prompt"].replace("the car is red", "Yara is a spy")
    sp_c = t_content(base(case_from_row(r_look)), random.Random(0))
    assert any("Yara is lying" in u for _, u in sp_c.utts)
    # t_vocabulary updates "The same witness" in coref sentences to match the puzzle noun
    sp_v = base(case_from_row(ROW))
    sp_v.utts.append(("Sophia", "The same witness also says that Grayson is a spy"))
    sp_v = t_vocabulary(sp_v, random.Random(0))
    assert not any("The same witness" in u for _, u in sp_v.utts)
