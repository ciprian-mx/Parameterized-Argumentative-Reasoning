"""Loading the fixed dev split, locally or (e.g. on Colab, where data/ is not in git)
rebuilt from Hugging Face (michiel/argpart) and configs/splits/dev_ids.txt."""
from __future__ import annotations

import json
from pathlib import Path


def load_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


from . import PROJECT_ROOT

DEV_PATH = PROJECT_ROOT / "data" / "splits" / "dev.jsonl"
DEV_IDS = PROJECT_ROOT / "configs" / "splits" / "dev_ids.txt"


def load_dev(path: str | Path = DEV_PATH) -> list[dict]:
    p = Path(path)
    if p.exists():
        return load_jsonl(p)
    from datasets import load_dataset
    ids = set(DEV_IDS.read_text(encoding="utf-8").split())
    rows = [dict(r) for r in load_dataset("michiel/argpart", split="train") if r["id"] in ids]
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    return rows
