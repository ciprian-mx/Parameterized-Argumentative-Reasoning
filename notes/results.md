# Results

Dev = 298 fixed puzzles (`configs/splits/dev_ids.txt`). Primary metrics: macro-F1 (Task 1) and strict accuracy (Task 2).

| System | Set | T1 macro-F1 | T1 acc. | T2 strict acc. | T2 item F1 | Run | Date |
|---|---|---|---|---|---|---|---|
| always "yes" + all witnesses | train (3,000) | 0.273 | 0.375 | 0.000 | 0.710 | `runs/baseline_trivial` | Nov 28 |
| always "yes" + all witnesses | dev | 0.271 | 0.372 | 0.000 | 0.710 | `runs/baseline_trivial_dev` | Nov 29 |
| always "no" (computed) | dev | ≈0.386 | 0.628 | — | — | — | Nov 29 |
| parser + solver | dev | **1.000** | 1.000 | **1.000** | 1.000 | `runs/parser_solver_dev` | Nov 29 |
| parser + solver | sample_test | no gold; 0 flags | | | | `runs/parser_solver_sample` | Nov 29 |

Commands:
```bash
python scripts/baseline_trivial.py --data data/splits/dev.jsonl --out runs/baseline_trivial_dev
python scripts/run_parser_solver.py --data data/splits/dev.jsonl --out runs/parser_solver_dev
```

## Parser + solver on the OOD dev sets (Nov 30)

OOD sets: `python scripts/make_ood.py` → `data/ood/<axis>.jsonl` (200 each, built from dev graphs, seed 13; see `src/argpart/ood.py`).

| Set | T1 macro-F1 | T2 strict acc. | Flagged |
|---|---|---|---|
| dev | 1.000 | 1.000 | 0/298 |
| steging (template of the original generator) | 0.381 | 0.000 | 200/200 |
| verbs ("claims", "According to …") | 0.381 | 0.000 | 200/200 |
| synonyms + denials | 0.518 | 0.005 | 200/200 |
| names (two-word names, word-names) | 0.493 | 0.000 | 200/200 |
| mentions (facts naming witnesses) | 1.000 | 1.000 | 198/200 (false alarms) |
| large (80–150 witnesses) | 1.000 | 1.000 | 0/200 |

The parser collapses on 4 of 6 axes, but never silently: every failing puzzle is flagged (`no_attacks`, `fact_mentions_witness`, `other_is`, `unparsed_lines`, …).

## LLM extractor · model bake-off (v0, enum names; Nov 30)

30 dev puzzles + 25 probes; details and decision in [decisions.md](decisions.md) (D8, D9). Runs: `runs/bakeoff/<model>/`.

| Model | Probes | Perfect graphs | T1 macro-F1 | T2 strict |
|---|---|---|---|---|
| Qwen3.5-4B | 1.00 | 0.867 | 0.966 | 0.900 |
| Qwen3-4B-Instruct-2507 | 0.84 | 0.433 | 0.824 | 0.600 |
| Qwen3.5-2B | 0.72 | 0.433 | 0.824 | 0.600 |

## Planned

| System | Set | Status |
|---|---|---|
| direct LLM, zero-shot | dev | Nov 30 |
| direct LLM, chain-of-thought | dev | Nov 30 |
| parser + solver | OOD dev sets | after the generator (A5) |
| LLM extractor + solver | dev + OOD dev sets | A4 |
