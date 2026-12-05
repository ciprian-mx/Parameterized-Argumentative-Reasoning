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

## Notebook 04, first part: regression + stress suite (Qwen3.5-4B, vLLM 0.34.0, Dec 4)

The Colab runtime disconnected inside the first synthetic set, after 51,124 of ~121,000 model calls. The cache on Drive holds every answer; replaying `run_system.py` on that cache with the same code and data (exactly what the notebook computes) gives the complete results below. The synthetic suite, `huge` and the comparison need the rest of the run.

| set | LLM T1 / T2 | parser T1 / T2 | | set | LLM T1 / T2 | parser T1 / T2 |
|---|---|---|---|---|---|---|
| regression (dev + 6 OOD) | **1.000 / 1.000** on all 7 | | | hardnames | 0.990 / 0.970 | 0.363 / 0.000 |
| nonce | 0.711 / **0.030** | 0.363 / 0.000 | | vocabulary | **1.000 / 1.000** | 0.363 / 0.000 |
| multiline | 0.399 / **0.000** | 0.363 / 0.000 | | combo | 0.619 / **0.220** | 0.473 / 0.000 |
| layout | 0.990 / **1.000** | 0.466 / 0.000 | | alien | 0.528 / **0.010** | 0.363 / 0.000 |
| multitarget | 0.710 / **0.110** | 0.714 / 0.100 | | reported | 0.979 / 0.980 | 0.363 / 0.000 |
| coref | 0.601 / **0.000** | 0.485 / 0.030 | | narrative | 0.320 / **0.000** | 0.363 / 0.000 |
| negation | 0.990 / 0.990 | 1.000 / 0.040 | | noise | **1.000** / 0.990 | 0.469 / 0.010 |
| content | 0.980 / 0.980 | 0.301 / 0.000 | | decoys | 0.990 / 0.990 | 1.000 / 0.000 |
| questions | 0.980 / **1.000** | 0.469 / 1.000 | | mega | 0.546 / **0.030** | 0.390 / 0.000 |
| cycles | 0.894 / **0.020** | 0.894 / 0.330 | | | | |

Hybrid = LLM on every stress axis (every stress puzzle is flagged, so it goes to the LLM).

**Correction (Dec 5).** The `layout` score above overstated robustness. On its 24 `question_first` puzzles the old `segment` never found the question, so Task 1 came from the fallback choosing a line for an empty question (right in 23 of 24 by luck); on its 18 `rule_after` puzzles the rule was read as a testimony and the model extracted the attacks without it. Fixed (D20); these prompts changed, so the real `layout` number comes from the next GPU run.

Failures, by cause (extracted graph vs gold graph, LLM route):
- **Invented verb glued to the speaker** (`nonce`, `alien`, part of `combo`/`mega`): "Witness Parker trindles that …" → speaker "Parker trindles", a phantom witness; name alignment keeps it, because the string does occur in the line. New fix **R8**: strip a trailing word that is followed by "that" from a speaker name.
- **Several testimonies in one line or paragraph** (`multiline`, `narrative`): only the first is extracted; 2,247 / 3,236 witnesses missing → **R1** (segmentation).
- **Several targets in one testimony** (`multitarget`; `cycles`, where a cycle member also attacks an existing witness): only one target kept → **R2** (`attacks` as a list).
- **Pronoun speakers** (`coref`, part of `mega`): "He also says …" → speaker "He" → **R3** (previous line as context).
- Robust already: layout, negation, content, questions, hard names, vocabulary, reported speech, noise, decoys (0.97–1.00).

## After the audit fixes: replay of the Dec 4 answers (Dec 5)

Same cached answers of Qwen3.5-4B, new code (D20). Only sets where every prompt was already in the cache are real-model numbers; `layout`, `nonce`, `alien`, `combo` and `mega` have new prompts or regenerated data and wait for the next GPU run.

| set | Dec 4, LLM T1 / T2 | Dec 5, LLM T1 / T2 | why |
|---|---|---|---|
| regression (dev + 6 OOD) | 1.000 / 1.000 | 1.000 / 1.000 | 0 new model calls: official prompts unchanged |
| questions | 0.980 / 1.000 | **1.000** / 1.000 | a statement made by several witnesses: yes if any is believed |
| cycles | 0.894 / 0.020 | 0.894 / **0.170** | real self-attacks are kept (15 puzzles) |
| the other 10 stress and crazy axes with no new call | | unchanged | |

Parser + solver after the fixes: train 3,000 / 3,000 and dev 298 / 298 on both tasks, no flag.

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

## Notebook 04, full run (Dec 5, code before the audit fixes)

All 46 sets with the code of Dec 4 (`2c38208`): `runs/Eval_notebook4/`, comparison in its `comparison.md`. Stress and crazy numbers equal Dec 4 (same cached answers). The data was regenerated with the old generators and gives back every score of the run exactly, so the run can be replayed with the fixed code (D20) on the same puzzles and the same model answers.

What the fixes change on this run (exact replay where the answers were in the Dec 4 cache; parser and routing need no model):

| fix | in this run (old code) | with the fixes |
|---|---|---|
| repeated speakers (C1) | `synth_plain`, official format: parser T2 0.720 with 175 wrong answers and no flag; hybrid T2 0.745 (LLM 0.955); hybrid on the twins of `multitarget` 11/100, `mega` 61/100, `cycles` 28/100 | parser 783/783 right; hybrid 0.991 / 0.955 (all 662 puzzles the parser keeps are right; the 121 flagged ones still carry the old LLM answers) |
| Task 1: several speakers, questions about a witness | `questions` T1 0.980 | 1.000 |
| self-attacks | `cycles` T2 0.020 | 0.170 |
| question and rule in any layout | `layout` T1 0.990, right by luck on the 24 puzzles whose question was never read | 1,481 new prompts: needs the GPU |
| phrase transform + gold audit | 48 `mega` puzzles with attacks written without the rule's phrase (gold contradicts the rule; 44 Task 2 answers) | the new audit finds exactly these 48 on the old data |
| scoring, cache, notebooks | no missing or invalid prediction, no crash | no change here (insurance) |

Synthetic suite with the fixed LLM code: needs the Dec 5 answers (Drive cache), not yet replayed.

On official-format puzzles the only flags left that hand a puzzle to the LLM are `cycle` (100 twins: parser right on 100, LLM on 65) and `query_ambiguous` (21 twins: parser 21, LLM 17).

Weaknesses seen only in the synthetic suite (other wordings of the same conventions):

- `content` 0.420 (stress 0.980): content attacks worded "Y's account is fabricated" or "nothing Y said is true" are missed (77 puzzles).
- `decoys` 0.870 (stress 0.990): "asks the court whether Y is ...", "once believed that ..., but not anymore" read as attacks (18 puzzles).
- `hardnames` 0.860 (stress 0.970): names with titles, initials and lower case lose their attacks (17 puzzles).

## Planned

| System | Set | Status |
|---|---|---|
| direct LLM, zero-shot | dev | Nov 30 |
| direct LLM, chain-of-thought | dev | Nov 30 |
| parser + solver | OOD dev sets | after the generator (A5) |
| LLM extractor + solver | dev + OOD dev sets | A4 |
