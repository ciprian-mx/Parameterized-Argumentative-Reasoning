<div align="center">

# Archeology at PART 2027

**Decoupling Local Testimony Extraction from Grounded Argumentation Semantics**

*Neuro-symbolic system for the [PART 2027 Shared Task](https://argpart.github.io/) at ArgMining 2027 (co-located with EACL 2027)*

[![Task 2 Rank](https://img.shields.io/badge/Task%202%20Set%203-%235%20%2F%2045%20(0.828%20%7C%20%233%20F1%200.960)-009E73?style=flat-square)](https://argpart.github.io/leaderboard.html)
[![Task 1 Rank](https://img.shields.io/badge/Task%201%20Set%203-%2311%20%2F%2045%20(0.874%20F1)-0072B2?style=flat-square)](https://argpart.github.io/leaderboard.html)
[![Model](https://img.shields.io/badge/Model-Qwen3.5--4B%20(4.66B%2C%200--shot)-D55E00?style=flat-square)](https://huggingface.co/Qwen/Qwen3.5-4B)
[![Submission Commit](https://img.shields.io/badge/Frozen%20Run%201-917843e-0B2545?style=flat-square)](https://github.com/ciprian-mx/Parameterized-Argumentative-Reasoning/tree/917843e)
[![Tests](https://img.shields.io/badge/pytest-136%20passed-2EA44F?style=flat-square)](tests/)
[![Dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Data-michiel%2Fargpart-F5B800?style=flat-square)](https://huggingface.co/datasets/michiel/argpart)
[![License](https://img.shields.io/badge/License-Apache%202.0-555555?style=flat-square)](LICENSE)

<p>
  <a href="#official-part-2027-results">Results</a> &nbsp;&bull;&nbsp;
  <a href="#architecture">Architecture</a> &nbsp;&bull;&nbsp;
  <a href="#pre-test--post-submission-ablations">Ablations</a> &nbsp;&bull;&nbsp;
  <a href="#system-paper">Paper</a> &nbsp;&bull;&nbsp;
  <a href="#quickstart--reproducibility">Reproducibility</a> &nbsp;&bull;&nbsp;
  <a href="#repository-structure">Structure</a> &nbsp;&bull;&nbsp;
  <a href="#citation">Citation</a>
</p>

</div>

---

> [!IMPORTANT]
> **Core idea.** Instead of prompting a small open-weight LLM (≤ 8B parameters) to track deep multi-hop defeat chains end-to-end, **Archeology** assigns the LLM only what requires linguistic generalization—extracting one local `(speaker, attacks)` edge per testimony—and delegates global deduction to an exact fixed-point solver for **Dung's grounded semantics** (1995). Executed strictly from frozen pre-test commit [`917843e`](https://github.com/ciprian-mx/Parameterized-Argumentative-Reasoning/tree/917843e) with **zero fine-tuning** and **zero test-set tuning**, Archeology ranked **#5 of 45 compliant runs** on Task 2 Set 3 (**#3** in Mean Item F1 at **0.960**, outperforming all 10 unranked oversized-model runs).

---

## Official PART 2027 Results

Official evaluation across **3,000 test puzzles** (Sets 1–3, 1,000 each; **27 teams, 59 submitted runs** = 45 compliant ranked runs from 22 teams + 14 non-compliant unranked runs). Official rankings are ordered by Set 3 primary metrics ([leaderboard](https://argpart.github.io/leaderboard.html)).

| System / Summary | T1 Rank | T1 Set 1 | T1 Set 2 | T1 Set 3 F1 (Acc.) | T1 All | T2 Rank | T2 Set 1 | T2 Set 2 | T2 Set 3 Strict (Mean F1) | T2 All |
|---|:---:|---:|---:|---:|---:|:---:|---:|---:|---:|---:|
| **Archeology (Run 1, `917843e`)** | **11 / 45** *(9 / 22 teams)* | **1.000** | 0.983 | 0.874 *(0.909)* | 0.956 | **5 / 45** *(5 / 22 teams)* | **1.000** | 0.961 | **0.828** *(**0.960**, #3)* | 0.930 |
| `#1` `spIRIT` (Run 1) | 1 / 45 | 1.000 | 1.000 | 0.985 *(0.989)* | 0.995 | 1 / 45 | 1.000 | 0.999 | 0.978 *(0.995)* | 0.992 |
| `#2` `SampleSizeOne` (Run 1) | 2 / 45 | 1.000 | 1.000 | 0.967 *(0.975)* | 0.989 | 2 / 45 | 1.000 | 1.000 | 0.934 *(0.982)* | 0.978 |
| **Ranked median** *(45 runs)* | — | 1.000 | 0.969 | 0.723 *(0.792)* | 0.890 | — | 1.000 | 0.908 | 0.357 *(0.738)* | 0.757 |

<p align="center">
  <img src="paper/figures/fig2_leaderboard.png" alt="Official PART 2027 leaderboard frontier and robustness across Sets 1 to 3" width="96%">
  <br>
  <sub><b>Official PART 2027 Leaderboard.</b> (a) Task 2 Set 3 frontier across all 59 runs: Archeology sits at #5 strict accuracy and #3 Mean Item F1 among compliant runs, exceeding every oversized-model run on Mean F1 (max 0.950). (b) Graceful degradation across Set 1 → Set 2 (4.4× scale, 99% unseen names) → Set 3 (extreme shift) compared to ranked medians and Task 2 IQR.</sub>
</p>

### Official Run 1 Error Diagnostics (`917843e`)

Across all 3,000 puzzles (**471,866 cached calls** = 471,813 Stage-1 + 53 Stage-2 on 1× NVIDIA A100-SXM4-80GB in 191.5 min), the pipeline logged **0 crashes, 0 segmentation errors, and 0 solver errors**:

| Split (n = 1,000) | Predicted `"yes"` | `name_aligned` | `target_not_witness` | `speaker_not_in_line` | `query_uncertain` | `query_not_found` | Primary Takeaway |
|---|---:|---:|---:|---:|---:|---:|---|
| **Set 1** | 0.376 | 7 | 500 | 0 | 0 | 0 | Exact match with training distribution (**1.000 / 1.000**) |
| **Set 2** | 0.140 | 214 | 513 | 50 | 0 | 1 | Aligner rescued 214 puzzles; 1 `Q-Miss` via dropped speaker |
| **Set 3** | 0.218 | 437 | 614 | 163 | 200 | 147 | 147/200 Block B4 nonce prompts overflowed 4,096-token window (Task 1 only) |

---

## Architecture

<p align="center">
  <img src="paper/figures/fig1_architecture.png" alt="Team Archeology five-stage neuro-symbolic architecture (commit 917843e)" width="96%">
  <br>
  <sub><b>Five-Stage Neuro-Symbolic Pipeline (frozen submission commit <code>917843e</code>, <code>--mode llm</code>).</b> Local extraction isolates linguistic variability; exact fixed-point solving guarantees invariance to graph depth.</sub>
</p>

1. **Layout-Agnostic Segmentation (`segment()`):** Separates rule, testimony lines, and final question without hardcoding `"Witness X says that"`, deduplicating unique lines across `binary_prompt` and `multi_label_prompt`.
2. **Per-Testimony Constrained JSON Extraction:** Prompts unmodified **`Qwen/Qwen3.5-4B`** (4.66B total params, `temperature=0.0`, `enable_thinking=False`) with 6 synthetic few-shot examples. Constrains **only JSON structure**, not name enums (`{"speaker": string, "attacks": string|null}`), eliminating enum-forced hallucinations on non-witness distractors.
3. **Edit-Distance Name Alignment & Grounding (`align_to_line()`):** Snaps rare-name normalizations (e.g., *Janiah* → *Janiyah*) back to exact surface spans within Levenshtein distance ≤ `max(1, len(s) // 4)`. Witnesses are defined as distinct grounded speakers; non-witness targets become non-attacks.
4. **Fixed-Point Grounded Solver (`solver.py`):** Iteratively labels arguments `IN` (all attackers `OUT`) and `OUT` (any attacker `IN`) until convergence (`UNDEC` on cycles), solving arbitrary chain depths exactly.
5. **Task 1 Query Resolution (`query.py`):** Matches the queried statement via token containment (`|S| ≥ 2`) and returns `"yes"` iff *any* asserting speaker is `IN`, falling back to Stage-2 LLM line selection within a character budget when uncertain.

<details>
<summary><b>Example PART puzzle &amp; argumentation graph walkthrough</b></summary>

<br>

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

| Subtask | Output | Primary Metric | Example Answer |
|---|---|---|---|
| **Task 1 (Binary)** | `"yes"` / `"no"` for the queried statement | Macro-F1 *(Acc.)* | `"no"` |
| **Task 2 (Multi-label)** | Set of all believable witnesses | Strict exact-set accuracy *(Mean F1)* | `["Aria", "Brooklyn", "Sophia"]` |

Graph: `Aria → Aidan → Sophia → Grayson ← Brooklyn`  
Grounded labels: `Aria, Brooklyn (IN)` → `Aidan (OUT)` → `Sophia (IN)` → `Grayson (OUT)`.

</details>

---

## Pre-Test & Post-Submission Ablations

<p align="center">
  <img src="paper/figures/fig3_robustness.png" alt="Pre-test dual-suite diagnostics and post-submission 7-axis dev ablation" width="96%">
  <br>
  <sub><b>(a) Pre-Test Dual-Suite Diagnostics:</b> Exact depth invariance up to 987 witnesses (<code>huge</code>: 1.000/1.000), while comparing independent generators exposes wording gaps (*). <b>(b) Post-Submission Dev Ablation (350 puzzles, 103,760 calls):</b> 4-field extraction reaches 1.000 on <code>multiphrase</code>; LLM sentence rewriting reaches 300/300 (1.000) across all 6 other axes.</sub>
</p>

### 1. Pre-Test Development & Model Selection *(before test release)*

| Stage / Experiment | Probes | Perfect Graphs | Task 1 Macro-F1 | Task 2 Strict Acc. |
|---|---:|---:|---:|---:|
| *Bake-off (30 dev puzzles + 25 probes, v0 enum):* `Qwen3.5-2B` (2.27B) | 0.72 *(0/4 neg)* | 0.433 | 0.824 | 0.600 |
| *Bake-off:* `Qwen3-4B-Instruct-2507` (4.02B) | 0.84 *(1/4 neg)* | 0.433 | 0.824 | 0.600 |
| *Bake-off:* **`Qwen3.5-4B` (4.66B)** | **1.00** *(4/4 neg)* | **0.867** | **0.966** | **0.900** |
| *Name alignment offline re-score (`dev`, 298):* No align → **+ Align** | — | 0.987 → **1.000** | 0.996 → **1.000** | 0.990 → **1.000** |
| *Name alignment offline re-score (`large`, 200):* No align → **+ Align** | — | 0.945 → **0.995** | 0.976 → **1.000** | 0.955 → **0.995** |
| *End-to-end dev + 6 OOD sets (1,498 puzzles, no witness list):* Regex baseline | — | — | 0.381–1.000 | 0.000–1.000 |
| *End-to-end dev + 6 OOD sets (1,498 puzzles):* **LLM + solver (ours)** | — | **1.000** | **1.000** | **1.000** |

Pre-test validation also audited **4,423 puzzles** across paired 19-axis text-edit stress (`1,820`) and graph-first synthetic (`2,603`) suites using a characteristic-function solver and **14 injected mutation bug types** (100% caught).

### 2. Post-Submission Dev-Derived Ablation *(`HEAD`, after freezing `917843e`)*

> [!NOTE]
> These experiments ran strictly **after** freezing commit `917843e` on a 7-axis dev-derived suite (350 puzzles, 20,752 testimonies/strategy, **103,760 calls**; official scores unchanged). Across all 103,760 calls, every strategy produced **0 hallucinated edges** (`edge_precision = 1.000`) and scored **1.000** on `dev_clean`, `quoted`, `trivia_dup`, and `trust`.

| Strategy (`HEAD`) | `multiphrase` | `nonce_all` | `hard_names_scale` | 7-Axis Mean T2 | 6-Axis Mean T2 *(excl. multi.)* |
|---|---:|---:|---:|---:|---:|
| 2-field baseline (`917843e` prompt) | 0.960 | 0.980 | 0.960 | 0.986 | 0.990 |
| 4-field `few_shot` (`speaker, verb, attacks, phrase`) | **1.000** | 0.960 | 0.960 | **0.989** | 0.987 |
| 4-field `rules` *(0-shot)* | **1.000** | 0.940 | 0.940 | 0.983 | 0.980 |
| 4-field `few_shot_rules` | **1.000** | 0.940 | 0.940 | 0.983 | 0.980 |
| **LLM `rewriter`** *(canonical rewrite → parser)* | 0.560 | **1.000** | **1.000** | 0.937 | **1.000** *(300/300)* |

Post-hoc fixes on `HEAD` add **Unicode NFKD diacritic folding** (fixing 100% of 4-field `hard_names_scale` errors), **Damerau-Levenshtein transposition alignment**, **single-token exact query matching** (eliminating the 147-puzzle Set 3 overflow), and **multi-phrase header preservation** for `rewriter`.

---

## System Paper

The complete, Overleaf-ready 4-page ACL system description paper lives in [`paper/`](paper/):

| File | Description |
|---|---|
| [`paper/main.tex`](paper/main.tex) | Non-anonymous ACL 11pt manuscript (~1,741 body words, ~3.91 pages before References) |
| [`paper/custom.bib`](paper/custom.bib) | Pure-ASCII BibTeX (7 entries with DOIs/URLs + required PART 2027 placeholder citation) |
| [`paper/generate_figures.py`](paper/generate_figures.py) | Reproducible script regenerating all 3 vector `.pdf` and 300-DPI `.png` figures |
| [`paper/README.md`](paper/README.md) | Step-by-step Overleaf `pdfLaTeX` upload and compilation instructions |
| [`paper/AUDIT_REPORT.md`](paper/AUDIT_REPORT.md) | 3-round academic verification log (34/34 automated checks passed, 0 errors) |

---

## Quickstart & Reproducibility

### 1. Local Setup (Python 3.10+)

```bash
git clone https://github.com/ciprian-mx/Parameterized-Argumentative-Reasoning.git
cd Parameterized-Argumentative-Reasoning
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pip install -e .
pytest                             # 136 tests pass on CPU
```

For GPU inference with vLLM (`Qwen/Qwen3.5-4B`):

```bash
python -m pip install -r requirements-gpu.txt
```

### 2. Reproduce Official Run 1 (Frozen Commit `917843e`)

```bash
git checkout 917843e
python -u scripts/run_system.py \
  --mode llm \
  --model Qwen/Qwen3.5-4B \
  --max-num-seqs 512 \
  --cache runs/cache_official_917843e.jsonl \
  --out runs/submission_917843e \
  --data \
    test1=data/raw/part_test_set_1_1k.jsonl \
    test2=data/raw/part_test_set_2_1k.jsonl \
    test3=data/raw/part_test_set_3_1k.jsonl
```

<details>
<summary><b>Official submission verification metadata (<code>Archeology_1.jsonl</code>)</b></summary>

- **Commit:** `917843e` (`--mode llm`, `vLLM 0.34.0`, `seed=0`, `temperature=0.0`, `max_model_len=4096`, `max_tokens=64`, `language_model_only=True`)
- **Hardware / Runtime:** 1× NVIDIA A100-SXM4-80GB · 191.5 minutes · 471,866 cached calls (~48–52 prompts/s)
- **Validation:** 3,000 lines, 0 errors, 0 warnings (`scripts/validate_submission.py`)
- **SHA-256:** `d2858ecd67fc6207299fa8f26731da15b1edfe8ef922e18ee9d4e2a4b3fbf38e`

</details>

### 3. Run Dev Experiments & Post-Submission Ablations (`HEAD`)

```bash
# Download public training & sample test data (CC BY-SA 4.0)
python -c "import os; from datasets import load_dataset; os.makedirs('data/raw', exist_ok=True); \
  load_dataset('michiel/argpart', 'default', split='train').to_json('data/raw/train.jsonl'); \
  load_dataset('michiel/argpart', 'sample_test', split='test').to_json('data/raw/sample_test.jsonl')"

# Rebuild stratified 298-puzzle dev split and 7-axis validation suite (350 puzzles)
python scripts/make_splits.py --check
python scripts/make_eval_suite.py --n 50

# Dry-run 5-strategy ablation on CPU, or execute on GPU
python scripts/run_ablation.py --fake-engine --n 5 --out runs/ablation_dry
python scripts/run_ablation.py --model Qwen/Qwen3.5-4B --out runs/ablation/Qwen3.5-4B --cache runs/cache.jsonl

# Regenerate all paper figures
python paper/generate_figures.py
```

---

## Repository Structure

<details>
<summary><b>Click to expand full repository layout</b></summary>

```text
├── paper/                     # 4-page ACL system paper (main.tex, custom.bib, figures/*.pdf|.png, AUDIT_REPORT.md)
├── src/argpart/
│   ├── solver.py              # Fixed-point grounded-semantics solver (Dung, 1995)
│   ├── llm_extract.py         # 2-field & 4-field LLM extractors, layout-agnostic segmentation, name alignment
│   ├── rewriter.py            # Post-submission LLM sentence rewriter -> parser.py + solver
│   ├── query.py               # Task 1 token-containment matcher + Stage-2 budgeted LLM fallback
│   ├── engine.py              # vLLM wrapper + resumable SHA-256-keyed JSONL cache
│   ├── system.py              # End-to-end orchestration (llm / rewriter / parser)
│   ├── parser.py              # Reference deterministic regex parser (offline verification + rewriter backend)
│   ├── verify.py              # Offline LLM-vs-regex verification & label-free Test 3 cross-block checks
│   ├── evaluate.py            # Official metrics (Task 1 macro-F1/acc, Task 2 strict acc/mean item F1)
│   ├── submission.py          # Official JSONL schema, UTF-8, ID-coverage, and name-grounding validator
│   ├── data.py, metadata.py, pipeline.py
│   └── ood.py, stress.py, synth.py, eval_suite.py, audit.py
├── scripts/                   # CLI entrypoints: run_system, run_ablation, llm_bakeoff, compare_suites, audit/mutation tests
├── notebooks/                 # 9 GPU notebooks (01 bake-off -> 05 ablation -> 06/06a-c official submission)
├── tests/                     # 136 unit & integration tests (pytest)
├── configs/                   # Versioned dev_ids.txt + 35 hard testimony probes
└── notes/                     # decisions.md, data.md, results.md, test_sets.md, journal.md
```

</details>

---

## Rules Compliance & Project Status

- **Strict PART 2027 compliance:** Single unmodified open-weight model (`Qwen/Qwen3.5-4B`, 4.66B total parameters ≤ 8B, Apache 2.0), no ensemble, no closed commercial APIs at any stage, zero test-set peeking or post-release solver changes (official Run 1 executed strictly on pre-test commit `917843e`).
- **Milestones:**
  - [x] Exact grounded solver, data analysis, stratified dev split, and official metrics
  - [x] Pre-test OOD suites (6 OOD axes + paired 19-axis stress/synthetic suites, 4,423 audited puzzles, 14 mutation checks)
  - [x] Official Run 1 submission (`917843e`) → **#5/45** Task 2 Set 3 (**#3** Mean F1: **0.960**), **#11/45** Task 1 Set 3
  - [x] Post-submission 5-strategy ablation (4-field prompts + LLM rewriter, 103,760 calls) & 136 passing unit tests
  - [x] Audited 4-page ACL system description paper & vector figures (`paper/`)
  - [ ] Direct-LLM depth-scaling baselines (zero-shot / chain-of-thought) for future extended study

---

## Citation

If you use this codebase or findings, please cite the PART 2027 system paper (placeholder reference until workshop proceedings are published):

```bibtex
@inproceedings{mitoceanu2027archeology,
  title     = {Archeology at {PART} 2027: Decoupling Local Testimony Extraction from Grounded Argumentation Semantics},
  author    = {Mitoceanu, Ciprian-Minodor},
  booktitle = {Proceedings of the 14th Workshop on Argument Mining (ArgMining 2027)},
  year      = {2027},
  publisher = {Association for Computational Linguistics}
}
```

## Acknowledgements & License

Supervised by **Sergiu Nisioi** (University of Bucharest). The shared task and benchmark are created by the [PART 2027 organizers](https://argpart.github.io/), building on Steging, Renooij & Verheij (2025), *Parameterized Argumentation-based Reasoning Tasks for Benchmarking Generative Language Models* (ICAIL 2025).

**License:** Code is released under [Apache 2.0](LICENSE). The PART datasets are distributed by the organizers under CC BY-SA 4.0 and are not included in this repository.
