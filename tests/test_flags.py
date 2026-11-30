"""Sanity flags: the parser must not fail silently on templates it was not built for."""
from argpart.pipeline import predict_row

RULE = ("The following is a reasoning puzzle. Witnesses should always be believed\n"
        "unless there is believable testimony that they are lying. Now consider the\n"
        "following facts:\n\n")


def _row(lines):
    body = RULE + "\n".join(lines)
    return {"id": "t", "binary_prompt": body + "\n\nFinal question: can we believe that the rain is heavy?",
            "multi_label_prompt": body + "\n\nFinal question: which witnesses can be believed?"}


def test_steging_template_is_flagged():
    flags = predict_row(_row(["Witness Andrew says that the rain is heavy.",
                              "Witness Mila says that witness Andrew is lying."])).flags
    assert "no_attacks" in flags and "fact_mentions_witness" in flags


def test_synonym_is_flagged():
    flags = predict_row(_row(["Witness Andrew says that the rain is heavy",
                              "Witness Mila says that Andrew is a liar",
                              "Witness Ayleen says that Mila is lying"])).flags
    assert "fact_mentions_witness" in flags


def test_train_template_has_no_flags():
    assert predict_row(_row(["Witness Andrew says that the rain is heavy",
                             "Witness Mila says that Andrew is lying"])).flags == []
