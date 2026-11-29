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

## Planned

| System | Set | Status |
|---|---|---|
| direct LLM, zero-shot | dev | Nov 30 |
| direct LLM, chain-of-thought | dev | Nov 30 |
| parser + solver | OOD dev sets | after the generator (A5) |
| LLM extractor + solver | dev + OOD dev sets | A4 |
