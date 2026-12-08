# Parameterized Argumentative Reasoning

[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Shared task: PART 2027](https://img.shields.io/badge/shared%20task-PART%202027-8a2be2.svg)](https://argpart.github.io/)
[![Data: michiel/argpart](https://img.shields.io/badge/%F0%9F%A4%97%20data-michiel%2Fargpart-yellow.svg)](https://huggingface.co/datasets/michiel/argpart)

A neuro-symbolic system for the **PART shared task** (Parameterized Argumentative Reasoning Tasks) at the [ArgMining 2027](https://argpart.github.io/) workshop, co-located with EACL 2027.

Given a synthetic case in natural language, the system decides **whether a testimony can be believed** (Task 1) and **which witnesses can be believed** (Task 2). Testimonies attack each other ("Witness X says that Y is a spy"), so believability follows from an argumentation graph hidden in the text.

> **Approach.** A small open-weight language model (≤ 8B parameters) only has to *extract* the attack graph, one local decision at a time. The answer is then *computed* by a deterministic solver for grounded semantics, so it does not degrade as the graph gets deeper.

---

## Contents

- [The task](#the-task)
- [Approach](#approach)
- [Results](#results)
- [Repository structure](#repository-structure)
- [Setup](#setup)
- [Usage](#usage)
- [Status](#status)
- [Rules compliance](#rules-compliance)
- [Acknowledgements](#acknowledgements)
- [License](#license)

---

## The task

Every puzzle states a rule, lists the testimonies and asks a question:

```text
The following is a reasoning puzzle. Witnesses should always be believed
unless there is believable testimony that they are a spy. Now consider the
following facts:

Witness Sophia says that Grayson is a spy
Witness Brooklyn says that Grayson is a spy
Witness Aidan says that Sophia is a spy
Witness Grayson says that the account was hacked
Witness Aria says that Aidan is a spy

Final question: can we believe that the account was hacked?
```

| Subtask | Output | Primary metric |
|---|---|---|
| Task 1 · binary | `"yes"` / `"no"` for the queried statement | macro-F1 |
| Task 2 · multi-label | list of believable witnesses | strict accuracy (exact set) |

The example above corresponds to the graph `Aria → Aidan → Sophia → Grayson ← Brooklyn`: Aria and Brooklyn are unattacked and therefore believed, Aidan is defeated by Aria, Sophia is defended, and Grayson is defeated. Answers: **no** and **[Aria, Brooklyn, Sophia]**.

The training set has 3,000 puzzles with 5–73 witnesses and attack chains up to 49 steps deep. The three test sets (1,000 puzzles each) move progressively away from the training distribution: graph size and shape, testimony order, distractors, attack phrasings, names and prompt templates may all change.

## Approach

```mermaid
flowchart LR
    P["Puzzle text"] --> E["LLM extraction or rewriter (Qwen3.5-4B)"]
    E --> G["Attack graph (witnesses + attacks)"]
    G --> S["Grounded solver (fixed point)"]
    S --> T1["Task 1: yes / no"]
    S --> T2["Task 2: believed witnesses"]
    P -. "offline verification" .-> R["Reference regex parser (verify.py)"]
```

1. **Extraction (`llm` primary, `rewriter` alternative).** Qwen3.5-4B (4.66B total parameters) reads each testimony with constrained JSON decoding and extracts four fields (`speaker`, `verb`, `attacks`, `accusation_phrase`), with name alignment back to exact spellings in the text and optional rule-phrase filtering. Four prompt styles (`baseline_2field`, `few_shot`, `rules`, `few_shot_rules`) are evaluated alongside an alternative **LLM sentence rewriter** (`src/argpart/rewriter.py`) that rewrites each testimony into canonical simple form while keeping names verbatim so the deterministic parser can parse it. `src/argpart/system.py` runs three modes: `llm`, `rewriter`, and `parser` (`hybrid` routing has been removed).
2. **Solving.** Grounded semantics (Dung, 1995), computed as a fixed point: a witness is believed iff every attacker is defeated. The solver needs no recursion and terminates on cyclic graphs (cycles are left undecided and treated as not believed). Task 1 matches the queried statement against extracted facts (including single-token nonce exact matches) with a size-budgeted LLM fallback (`src/argpart/query.py`).
3. **Verification & Comparison.** The deterministic regex parser (`src/argpart/parser.py`) is retained as an independent reference tool for offline LLM-vs-regex agreement checks and label-free Test 3 cross-block consistency (`src/argpart/verify.py`), as well as the parser backend for `rewriter` mode. We also compare against direct-LLM baselines (zero-shot and chain-of-thought) as a function of graph depth.

Design decisions and their rationale are documented in [`notes/decisions.md`](notes/decisions.md); data findings in [`notes/data.md`](notes/data.md); official test-set input analysis in [`notes/test_sets.md`](notes/test_sets.md).

## Results

Development set: 298 fixed puzzles ([`configs/splits/dev_ids.txt`](configs/splits/dev_ids.txt)), stratified by graph shape, depth and label.

| System | Task 1 macro-F1 | Task 1 acc. | Task 2 strict acc. | Task 2 item F1 |
|---|---:|---:|---:|---:|
| always "yes" + all witnesses | 0.271 | 0.372 | 0.000 | 0.710 |
| reference parser + grounded solver | **1.000** | **1.000** | **1.000** | **1.000** |
| LLM extractor (Qwen3.5-4B) + grounded solver | **1.000** | **1.000** | **1.000** | **1.000** |
| LLM 4-field prompts & rewriter (7-axis dev suite) | *in progress* | | | |
| direct LLM (zero-shot / CoT) | *in progress* | | | |

`Qwen3.5-4B` reached `1.000 / 1.000` on dev and all 6 original OOD sets (`notebooks/03_system_eval.ipynb`), while the 19-axis stress evaluation (`notebooks/04_stress_eval.ipynb`) exposed shift failure modes (nonce vocabularies, hard names, scale, cycles), motivating the current 4-field prompt ablation and sentence-rewriter evaluation across the 7-axis dev validation suite (`notebooks/05_llm_prompt_and_rewriter_eval.ipynb`). All results, with the run that produced each number, are tracked in [`notes/results.md`](notes/results.md).

## Repository structure

```text
├── src/argpart/
│   ├── data.py            # fixed dev split, rebuilt from Hugging Face when data/ is absent
│   ├── evaluate.py        # official metrics (macro-F1, strict accuracy, item F1)
│   ├── solver.py          # grounded semantics, fixed-point labelling
│   ├── parser.py          # reference regex parser (standard, quoted, trust lines, multi-phrase rules, "can it be believed that")
│   ├── metadata.py        # graph depth, shape, degrees, cycles
│   ├── pipeline.py        # reference parser + solver with diagnostic flags
│   ├── llm_extract.py     # 2-field & 4-field LLM extractor, 4 prompt styles, segmentation, name alignment
│   ├── rewriter.py        # LLM sentence rewriter -> parser.py + grounded solver
│   ├── query.py           # Task 1 statement matching + single-token nonce match + size-budgeted LLM fallback
│   ├── engine.py          # vLLM wrapper (with optional logprobs) + resumable JSONL cache
│   ├── system.py          # full system: llm / parser / rewriter
│   ├── verify.py          # offline LLM-vs-regex verification + label-free Test 3 cross-block consistency
│   ├── submission.py      # checks a submission file against the official format
│   ├── eval_suite.py      # 7-axis dev validation suite (dev_clean, quoted, multiphrase, trivia_dup, nonce_all, trust, hard_names_scale)
│   ├── ood.py             # 6 shifted dev sets (template, verbs, synonyms, names, mentions, size)
│   ├── stress.py          # stress suite: 19 axes, edits of the official text
│   ├── synth.py           # synthetic suite: the same 19 axes, graph first (Steging et al.)
│   └── audit.py           # gold audit: second solver, text vs graph, rendering
├── scripts/
│   ├── analyze_data.py    # exploratory data report
│   ├── make_splits.py     # fixed train/dev split
│   ├── make_eval_suite.py # 7-axis dev validation suite generator
│   ├── make_ood.py, make_stress.py, make_synth.py            # generated dev sets
│   ├── audit_stress.py, mutation_test_audit.py, validate_synth.py   # checks of their gold answers
│   ├── baseline_trivial.py
│   ├── run_parser_solver.py
│   ├── llm_bakeoff.py     # extractor bake-off (notebooks 01-02)
│   ├── run_system.py      # full system (llm / parser / rewriter / all, cached, --verify)
│   ├── run_ablation.py    # 5-strategy ablation across probes + 7 dev axes (supports --fake-engine)
│   ├── compare_suites.py  # stress vs synthetic comparison with pass/fail + CI agreement
│   └── validate_submission.py
├── notebooks/             # 5 Colab notebooks (GPU): bake-off, OOD sets, full system, stress + synth, 4-field prompt & rewriter ablation
├── tests/                 # 134 unit & integration tests (pytest)
├── configs/               # fixed dev_ids.txt (versioned) and 35 hard probe testimonies (probes/hard_testimonies.jsonl)
├── notes/                 # research log, data findings, decisions, results, official test-set input analysis (test_sets.md)
├── data/                  # not versioned; created by the scripts
└── runs/                  # not versioned; one folder per experiment
```

## Setup

Requires Python 3.10+.

```bash
git clone https://github.com/ciprian-mx/Parameterized-Argumentative-Reasoning.git
cd Parameterized-Argumentative-Reasoning
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pip install -e .
pytest                             # all tests should pass
```

GPU experiments (LLM extraction, direct-LLM baselines) additionally need:

```bash
python -m pip install -r requirements-gpu.txt
```

## Usage

```bash
# 1. Download the data (CC BY-SA 4.0) into data/raw/
python -c "import os; from datasets import load_dataset; os.makedirs('data/raw', exist_ok=True); \
  load_dataset('michiel/argpart', 'default', split='train').to_json('data/raw/train.jsonl'); \
  load_dataset('michiel/argpart', 'sample_test', split='test').to_json('data/raw/sample_test.jsonl')"

# 2. Rebuild the fixed train/dev split from the versioned ids
python scripts/make_splits.py --check

# 3. Explore the data (report in runs/data_analysis/report.md)
python scripts/analyze_data.py

# 4. Build the 7-axis dev validation suite (350 puzzles)
python scripts/make_eval_suite.py --n 50

# 5. Dry-run the 5-strategy ablation locally (no GPU) or run on GPU
python scripts/run_ablation.py --fake-engine --n 5 --out runs/ablation_dry
python scripts/run_ablation.py --model Qwen/Qwen3.5-4B --out runs/ablation/Qwen3.5-4B --cache runs/cache.jsonl

# 6. Run the primary LLM system with offline regex verification (or reference parser on CPU)
python scripts/run_system.py --mode llm --prompt-style few_shot_rules --verify --model Qwen/Qwen3.5-4B --data dev=data/splits/dev.jsonl --out runs/system
python scripts/run_parser_solver.py --data data/splits/dev.jsonl --out runs/parser_solver_dev

# 7. Evaluate predictions or validate a submission against test inputs
python -m argpart.evaluate --gold data/splits/dev.jsonl --pred runs/parser_solver_dev/predictions.jsonl
python scripts/validate_submission.py --test data/raw/sample_test.jsonl runs/system/dev/llm/predictions.jsonl
```

Predictions follow the official submission format, one JSON object per line:

```json
{"id": "test-0001", "binary": "no", "multi_label": ["Melody"]}
```

## Status

- [x] Evaluation aligned with the official rules
- [x] Grounded solver, reference regex parser, graph metadata, and data analysis
- [x] Fixed, stratified dev split (`configs/splits/dev_ids.txt`)
- [x] Synthetic out-of-distribution dev sets (6 OOD sets, 19-axis stress + graph-first synthetic suites, and 7-axis dev validation suite with 35 hard probes)
- [x] Official test-set input analysis (`notes/test_sets.md`)
- [x] LLM-first 4-field graph extractor (`baseline_2field`, `few_shot`, `rules`, `few_shot_rules`), LLM sentence rewriter (`rewriter.py`), and offline regex verification (`verify.py`) — 134 passing tests
- [ ] Prompt & rewriter ablation on Colab L4 (`notebooks/05_llm_prompt_and_rewriter_eval.ipynb`) and conditional LoRA / logprob verification
- [ ] Direct-LLM baselines (zero-shot, chain-of-thought)
- [ ] Official submission (deadline: Dec 11, 2026, AoE)
- [ ] System description paper (Dec 31, 2026)

## Rules compliance

The system is designed to follow the [PART rules](https://argpart.github.io/): only open-weight models with at most 8B total parameters, no closed commercial APIs at any stage (including data generation), and model weights releasable under a permissive license. The official test data is never used for training, data generation, or model selection.

## Acknowledgements

Supervised by Sergiu Nisioi (University of Bucharest). The task and data are by the PART 2027 organizers; the benchmark builds on Steging, Renooij & Verheij (2025), *Parameterized Argumentation-based Reasoning Tasks for Benchmarking Generative Language Models* (ICAIL 2025).

## License

Code: [Apache 2.0](LICENSE). The PART data is distributed under CC BY-SA 4.0 and is not included in this repository.
