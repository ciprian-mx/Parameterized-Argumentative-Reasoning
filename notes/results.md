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

## LLM extractor (Qwen3.5-4B, v1) on dev + OOD sets (Nov 30, notebook 02)

Extraction with the witness list given (gold), per testimony; runs in `runs/llm/Qwen3.5-4B/<set>/`. The right-hand columns re-score the **same raw outputs** offline with name alignment (D13): no new GPU run.

| Set | Testimonies | Perfect graphs | T1 macro-F1 | T2 strict | → with alignment: perfect / T2 strict |
|---|---|---|---|---|---|
| dev | 9,649 | 0.987 | 0.996 | 0.990 | **1.000 / 1.000** |
| steging | 6,537 | 0.985 | 0.995 | 0.985 | **1.000 / 1.000** |
| verbs | 6,537 | 0.975 | 0.984 | 0.975 | **1.000 / 1.000** |
| synonyms | 7,395 | 0.975 | 0.984 | 0.975 | **1.000 / 1.000** |
| names (v1) | 6,537 | 0.990 | 1.000 | 1.000 | 0.990 / 1.000 (2 gold errors of the generator, D14) |
| mentions | 7,439 | 0.980 | 0.989 | 0.980 | **1.000 / 1.000** |
| large | 23,650 | 0.945 | 0.976 | 0.955 | 0.995 / 0.995 |

- 59 errors in 67,764 testimonies (99.91%). Almost all are **name copies, not reasoning**: the model normalizes rare names to frequent spellings (Janiah → Janiyah, Skya → Skye, Greyson → Grayson, Jessalyn → Jesselyn). One miscopied name breaks a whole graph, which is why `large` (most testimonies per puzzle) is lowest.
- Attack detection itself is near perfect on every axis: templates, synonyms, denials, new names, size. The only remaining model error after alignment: one missed attack in `large` ("Anna is not reliable").
- `target_not_witness`: 426 on dev, i.e. the attack-like distractors (429 found in the data) are copied and then discarded by the code, as designed (D9).
- Speed on an L4: 38–48 ms per testimony (76 ms on `large`, where the witness list in the prompt is long).

## Full system, end-to-end (Nov 30, notebook 03)

Qwen3.5-4B (4.66B), name alignment on, **no witness list** (witnesses = speakers), Task 1 query matched without the parser. One LLM pass, three modes. Runs: `runs/system_eval/runs/system/Qwen3.5-4B/<set>/<mode>/`.

| Set | parser T1 / T2 | LLM T1 / T2 | hybrid T1 / T2 |
|---|---|---|---|
| dev (298) | 1.000 / 1.000 | **1.000 / 1.000** | **1.000 / 1.000** |
| steging | 0.381 / 0.000 | **1.000 / 1.000** | **1.000 / 1.000** |
| verbs | 0.381 / 0.000 | **1.000 / 1.000** | **1.000 / 1.000** |
| synonyms | 0.518 / 0.005 | **1.000 / 1.000** | **1.000 / 1.000** |
| names (v2) | 0.536 / 0.000 | **1.000 / 1.000** | **1.000 / 1.000** |
| mentions | 1.000 / 1.000 | **1.000 / 1.000** | **1.000 / 1.000** |
| large | 1.000 / 1.000 | **1.000 / 1.000** | **1.000 / 1.000** |

- 1,498 puzzles, 0 errors for the LLM and hybrid modes; `sample_test`: 20 predictions in the official format.
- Name alignment fired on 9 puzzles (dev 2, names 2, large 5); `target_not_witness` on every puzzle with an attack-like distractor.
- **Caveat:** the OOD sets come from our own generator, so 100% means the system handles the shifts *we* imagined. The official sets 2 and 3 may shift in ways we did not model (the organizers' "unexpected distribution shift"); the next OOD axes should be harder and combined.
- Speed: about 0.1 s per testimony with `max_num_seqs=128` on an L4 (dev: 990 s for all three modes) → roughly 2.5–3 h for 3,000 test puzzles in `llm` mode; `hybrid` sends only flagged puzzles to the LLM.

## Stress suite vs synthetic suite: parser only (no GPU, Dec 3)

Parser + solver on both suites, Task 1 macro-F1 / Task 2 strict. Task 2: the two suites, built in different ways, give the parser the same score on 18 of 19 axes (near 0 everywhere, 1.00 on `questions` in both); `cycles` differs because the variations differ (stress: self-attacks the parser reads; synthetic: a witness also attacks back, which it cannot read). Task 1 differs by up to 0.2 on `layout`, `coref`, `questions`, `cycles`, `noise`: there the parser's answer rests on its fallback and on query matching, which depend on the wording. LLM and hybrid: notebook 04, `runs/full_eval/<model>/comparison.md`.

| axis | stress T1 / T2 | synth T1 / T2 |
|---|---|---|
| nonce | 0.36 / 0.00 | 0.36 / 0.00 |
| multiline | 0.36 / 0.00 | 0.36 / 0.00 |
| layout | 0.47 / 0.00 | 0.56 / 0.00 |
| multitarget | 0.71 / 0.10 | 0.65 / 0.08 |
| coref | 0.49 / 0.03 | 0.61 / 0.07 |
| negation | 1.00 / 0.04 | 1.00 / 0.02 |
| content | 0.30 / 0.00 | 0.30 / 0.00 |
| questions | 0.47 / 1.00 | 0.40 / 1.00 |
| cycles | 0.89 / 0.33 | 0.67 / 0.06 |
| huge | 0.46 / 0.00 | 0.44 / 0.00 |
| hardnames | 0.36 / 0.00 | 0.36 / 0.00 |
| vocabulary | 0.36 / 0.00 | 0.36 / 0.00 |
| combo | 0.47 / 0.00 | 0.40 / 0.00 |
| alien | 0.36 / 0.00 | 0.36 / 0.00 |
| reported | 0.36 / 0.00 | 0.42 / 0.00 |
| narrative | 0.36 / 0.00 | 0.36 / 0.00 |
| noise | 0.47 / 0.01 | 0.64 / 0.05 |
| decoys | 1.00 / 0.00 | 1.00 / 0.00 |
| mega | 0.39 / 0.00 | 0.37 / 0.00 |

Base graphs of the synthetic suite in the official template: parser 1.000 / 1.000 (calibration).

## Planned

| System | Set | Status |
|---|---|---|
| direct LLM, zero-shot | dev | Nov 30 |
| direct LLM, chain-of-thought | dev | Nov 30 |
| parser + solver | OOD dev sets | after the generator (A5) |
| LLM extractor + solver | dev + OOD dev sets | A4 |
