"""Checks a submission file against the official format before it is emailed.

Official rules (task page): one UTF-8 JSONL file per run, named `<team>_<run>.jsonl`;
every line has `id` and `binary` and/or `multi_label`; all test items in one file;
unknown or duplicate ids reject the file. Our own extra checks (warnings, not errors):
every name in `multi_label` occurs in the puzzle text, and no item is missing.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

FILENAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]*_[123]\.jsonl$")


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)     # the file would be rejected or scored 0
    warnings: list[str] = field(default_factory=list)   # suspicious, worth a look

    @property
    def ok(self) -> bool:
        return not self.errors


def validate(pred_path: str | Path, test_rows: list[dict], require_both: bool = True) -> Report:
    rep = Report()
    path = Path(pred_path)
    if not FILENAME_RE.match(path.name):
        rep.errors.append(f"file name {path.name!r} is not <team>_<1|2|3>.jsonl")
    try:
        raw = path.read_bytes().decode("utf-8")
    except OSError as e:
        rep.errors.append(f"cannot read the file: {e}")
        return rep
    except UnicodeDecodeError:
        rep.errors.append("file is not valid UTF-8")
        return rep
    preds = []
    for n, line in enumerate(raw.splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as e:
            rep.errors.append(f"line {n}: invalid JSON ({e.msg})")
            continue
        if not isinstance(obj, dict) or not isinstance(obj.get("id"), str) or not obj["id"].strip():
            rep.errors.append(f"line {n}: not an object with a non-empty string 'id'")
            continue
        preds.append(obj)
    if not preds:
        rep.errors.append("the file contains no predictions")

    prompts = {r["id"]: (r.get("binary_prompt") or "") + "\n" + (r.get("multi_label_prompt") or "")
               for r in test_rows}
    counts = Counter(p["id"] for p in preds)
    dup = sorted(i for i, c in counts.items() if c > 1)
    unknown = sorted(set(counts) - set(prompts))
    missing = sorted(set(prompts) - set(counts))
    if dup:
        rep.errors.append(f"{len(dup)} duplicate ids, e.g. {dup[:3]}")
    if unknown:
        rep.errors.append(f"{len(unknown)} unknown ids, e.g. {unknown[:3]}")
    if missing:
        rep.warnings.append(f"{len(missing)} test items missing (scored as wrong), e.g. {missing[:3]}")

    for p in preds:
        has_b, has_m = "binary" in p, "multi_label" in p
        if require_both and not (has_b and has_m):
            rep.warnings.append(f"{p['id']}: only one subtask answered")
        if not (has_b or has_m):
            rep.errors.append(f"{p['id']}: neither 'binary' nor 'multi_label'")
        if has_b and p["binary"] not in ("yes", "no"):
            rep.errors.append(f"{p['id']}: binary must be 'yes' or 'no', got {p['binary']!r}")
        if has_m:
            ml = p["multi_label"]
            if not isinstance(ml, list) or not all(isinstance(x, str) for x in ml):
                rep.errors.append(f"{p['id']}: multi_label must be a list of strings")
                continue
            if any(not x.strip() for x in ml):
                rep.errors.append(f"{p['id']}: empty name in multi_label")
                continue
            low = [" ".join(x.split()).lower() for x in ml]
            if len(set(low)) != len(low):
                rep.warnings.append(f"{p['id']}: repeated name in multi_label")
            text = prompts.get(p["id"], "")
            # a whole name, not a piece of a word ("Al" must not match "Alice", "O" not "O'Neil")
            absent = [x for x in ml if not re.search(
                rf"(?<![\w'\u2019-]){re.escape(x.strip())}(?![\w-])(?!['\u2019](?!s(?![\w-])))",
                text, re.IGNORECASE)]
            if absent:
                rep.warnings.append(f"{p['id']}: names not found in the puzzle: {absent[:3]}")
    return rep
