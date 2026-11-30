"""Loading the fixed dev split, locally or (e.g. on Colab, where data/ is not in git)
rebuilt from Hugging Face (michiel/argpart) and configs/splits/dev_ids.txt."""
from __future__ import annotations

import json
from pathlib import Path



def load_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_dev(path: str | Path = "data/splits/dev.jsonl") -> list[dict]:
    p = Path(path)
    if p.exists():
        return load_jsonl(p)
    from datasets import load_dataset
    ids = set(Path("configs/splits/dev_ids.txt").read_text().split())
    rows = [dict(r) for r in load_dataset("michiel/argpart", split="train") if r["id"] in ids]
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return rows
