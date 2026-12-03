import json

from argpart.submission import validate

ROWS = [{"id": "t-1", "binary_prompt": "Witness Ana says ...", "multi_label_prompt": "Witness Bob says ..."},
        {"id": "t-2", "binary_prompt": "Witness Cy says ...", "multi_label_prompt": "Witness Cy says ..."}]


def write(tmp_path, name, lines):
    p = tmp_path / name
    p.write_text("\n".join(json.dumps(x) if not isinstance(x, str) else x for x in lines), encoding="utf-8")
    return p


def test_valid_file(tmp_path):
    p = write(tmp_path, "team_1.jsonl", [{"id": "t-1", "binary": "yes", "multi_label": ["Ana", "bob"]},
                                         {"id": "t-2", "binary": "no", "multi_label": []}])
    rep = validate(p, ROWS)
    assert rep.ok and rep.warnings == []


def test_errors_and_warnings(tmp_path):
    p = write(tmp_path, "team run.jsonl", [{"id": "t-1", "binary": "Yes", "multi_label": ["Zed"]},
                                           {"id": "t-1", "binary": "no", "multi_label": []},
                                           {"id": "t-9", "binary": "no"}, "{broken"])
    rep = validate(p, ROWS)
    text = " ".join(rep.errors)
    assert "file name" in text and "duplicate" in text and "unknown" in text and "invalid JSON" in text
    assert "binary must be" in text
    assert any("Zed" in w for w in rep.warnings) and any("missing" in w for w in rep.warnings)
