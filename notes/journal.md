# Journal

## 2026-11-28 (Saturday)

- Topic settled with Sergiu Nisioi: the PART shared task (ArgMining 2027, EACL). Approach: an LLM with at most 8B parameters extracts the attack graph, a deterministic solver computes the answer; compared against an LLM that answers directly.
- Read the task description on argpart.github.io and the `michiel/argpart` dataset card.
- Created the repository and the environment (`.venv`, `requirements.txt`, `pyproject.toml`, `pip install -e .`).
- Downloaded the data into `data/raw/`: `train.jsonl` (3,000) and `sample_test.jsonl` (20).
- Wrote `src/argpart/evaluate.py` (macro-F1, strict accuracy, item F1) with tests.
- Trivial baseline ("always yes" + "all witnesses") on train: macro-F1 0.273, strict accuracy 0.000. Output: `runs/baseline_trivial/`.
- Accounts created: Hugging Face, OpenReview, Kaggle (LLM experiments will run on Kaggle GPUs; the laptop cannot run models locally).

## 2026-11-29 (Sunday)

- Studied abstract argumentation frameworks (Dung) and grounded semantics (videos + Baroni et al. 2011).
- **A2 closed:** `src/argpart/solver.py`, grounded semantics computed as a fixed point (no recursion; terminates on cyclic graphs); 10 tests (official example, parity on chains and stars, distractors, cycles, self-attack, a 2,001-witness chain).
- **A3 closed:**
  - `src/argpart/parser.py`: regex parser; the attack phrase is read from the rule, not from a fixed lexicon;
  - `src/argpart/metadata.py`: depth, shape (chain / star / tree / cyclic), degrees, components;
  - `src/argpart/pipeline.py`: parser + solver, with flags for unclear cases and a fallback;
  - `scripts/analyze_data.py`: report in `runs/data_analysis/report.md` (findings summarized in [data.md](data.md));
  - `scripts/make_splits.py`: fixed train/dev split 2,702 / 298, stratified by shape × depth bucket × label; dev ids in `configs/splits/dev_ids.txt`;
  - `tests/test_parser.py`: 7 tests for the parser, the pipeline and the metadata.
- **Parser + solver reproduce 100% of the gold answers** (train and dev, both tasks) with no flags. No flags on `sample_test` either.
- Evaluator aligned with the official rules: names are compared case-insensitively; unknown or duplicate ids reject the file.
- Total tests: 26, all passing.
- Draft email to the organizers sent to the supervisor for review first.

### Next steps
- Nov 30: first LLM on Kaggle; direct-LLM baseline (zero-shot + CoT) on dev, stratified by depth.
- Dec 1: variation generator (A5) and the OOD dev sets, on which the parser is expected to break.
