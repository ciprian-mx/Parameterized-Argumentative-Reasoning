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


def test_edge_cases(tmp_path):
    assert any("no predictions" in e for e in validate(write(tmp_path, "team_1.jsonl", []), ROWS).errors)
    assert any("cannot read" in e for e in validate(tmp_path / "team_2.jsonl", ROWS).errors)
    rep = validate(write(tmp_path, "team_3.jsonl", [{"id": 7, "binary": "no"}, {"id": "", "binary": "no"}]), ROWS)
    assert sum("non-empty string 'id'" in e for e in rep.errors) == 2
    rep = validate(write(tmp_path, "team_1.jsonl", [{"id": "t-1", "binary": "no", "multi_label": [" ", "Ana"]},
                                                    {"id": "t-2", "binary": "no", "multi_label": "Cy"}]), ROWS)
    assert any("empty name" in e for e in rep.errors) and any("list of strings" in e for e in rep.errors)
    p = tmp_path / "team_2.jsonl"
    p.write_bytes(b'{"id": "t-1", "binary": "no", "multi_label": ["Ana\xff"]}\n')
    assert any("UTF-8" in e for e in validate(p, ROWS).errors)


def test_name_check_matches_whole_names_only(tmp_path):
    rows = [{"id": "t-1", "binary_prompt": "Witness Alice says that the car is red",
             "multi_label_prompt": "Witness O'Neil says that Alice is lying"}]
    rep = validate(write(tmp_path, "team_1.jsonl", [{"id": "t-1", "binary": "no",
                                                     "multi_label": ["Al", "alice", "O'Neil", "Neil", "O"]}]), rows)
    warning = next(w for w in rep.warnings if "not found" in w)
    assert "Al" in warning and "Neil" in warning and "'O'" in warning
    assert "alice" not in warning and "O'Neil" not in warning
    # whitespace-only id rejected; extra-space duplicate name warned
    rep_ws = validate(write(tmp_path, "team_1.jsonl", [{"id": "   ", "binary": "no", "multi_label": []}]), rows)
    assert any("non-empty string 'id'" in e for e in rep_ws.errors)
    rows_sp = [{"id": "t-1", "binary_prompt": "Witness Ana Pop says that the car is red",
                "multi_label_prompt": "Witness Ana Pop says that the car is red"}]
    rep_dup = validate(write(tmp_path, "team_1.jsonl", [{"id": "t-1", "binary": "no",
                                                         "multi_label": ["Ana Pop", "Ana  Pop"]}]), rows_sp)
    assert any("repeated name" in w for w in rep_dup.warnings)
