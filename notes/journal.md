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

## 2026-11-30 (Monday)

- Organizers' answers (Michiel, PART2027): a small LLM combined with a symbolic solver is allowed, but the test set "may have an unexpected distribution shift"; the LLM counts towards the parameter budget; parameters are counted in total, embeddings included, so Qwen3-8B is out; the gold labels will be released after the final evaluation.
- Consequences: the extractor must be ≤ 8B in total (default candidate: Qwen3-4B-Instruct-2507, 4.0B); the direct-LLM baseline no longer needs a submission run, since it can be scored on the released gold labels; robustness to shift becomes the main criterion, so the OOD dev sets (A5) become P0.
- Parser check on the template of the original generator (Steging et al., `LinearGraphGenerator.py`: "Witness X says that witness Y is lying."): 0 attacks extracted, every witness believed on the multi-label prompt, and **no flag** on that prompt (the binary answer was right only through the `query_not_found` fallback). A synonym of the attack phrase ("a liar" when the rule says "lying") is flagged (`other_is`) but answered wrong. The parser needs sanity flags so it never fails silently.
- Task page vs data: the page says every item has "a list of all witnesses", but the Hugging Face files have no `witnesses` column. To check on Dec 7.
- Parser sanity flags added (`no_attacks`, `fact_mentions_witness`): 0 flags on the 3,020 official puzzles, every OOD failure flagged.
- LLM extractor v0 (`src/argpart/llm_extract.py`): one call per testimony, rule + witness list + testimony → `{"speaker", "attacks"}`, 5 few-shot examples, JSON constrained to the witness list. Model bake-off (Qwen3.5-4B, Qwen3-4B-Instruct-2507, Qwen3.5-2B) running on Colab (L4): `notebooks/01_model_bakeoff.ipynb`.
- OOD dev sets (A5, moved forward): 6 axes × 200 puzzles from known dev graphs (`src/argpart/ood.py`, `scripts/make_ood.py`). Parser results in [results.md](results.md).
- Data finding: 429 facts in 137 of the 298 dev puzzles look like attacks but target someone who is not a witness ("Yara is not reliable"). They are distractors; the extractor must answer null for them (the JSON schema only allows witness names).
- Bake-off done (D8): Qwen3.5-4B chosen. Error analysis → v1 with free-text names (D9).
- End-to-end system without parser or gold dependencies: witnesses = speakers (D10), Task 1 query matching with LLM fallback (D11), `parser`/`llm`/`hybrid` modes and `scripts/run_system.py` (D12). vLLM code moved to `src/argpart/engine.py` (shared by both scripts); default paths built from `PROJECT_ROOT`.
- Tests: 51 (new: `test_query.py`, `test_system.py` with scripted engines, incl. broken model output). Oracle check: 100% everywhere.
- Next: `notebooks/03_system_eval.ipynb` on Colab (L4) → first real end-to-end table (parser / LLM / hybrid × dev + 6 OOD sets).
- Notebook 02 (Qwen3.5-4B, witness list given): 99.91% of 67,764 testimonies right on dev + 6 OOD sets; errors are miscopied rare names. Name alignment (D13) fixes them offline: perfect graphs 1.000 on 6 of 7 sets, 0.995 on `large`. LoRA dropped. Generator bug on the `names` axis fixed (D14).
- Next: `notebooks/03_system_eval.ipynb` (full system, no witness list, alignment on).
- Notebook 03 (full system, no witness list): **1.000 / 1.000 on T1 and T2 for LLM and hybrid on dev and all 6 OOD sets** (1,498 puzzles). Parser alone: 0.000 T2 on 4 axes. Caveat: our own OOD axes; next, harder and combined shifts.

## 2026-12-03 (Thursday)

- Read Sergiu's ideas (`notes/Ideas.md`): how small can the extractor be (size ladder, activation-based pruning), comparing activations across models (Plato's Key, Hazy Research, 2026-11-25), "crazy tests", the LLM alone on the whole prompt; OLMicro (Ai2, 275M–2.7B base models, all checkpoints released).
- Robustness plan until the test release (Roadmap, section A4b): Stage 0 safety net (pinned vLLM, on-disk cache / resumable runs, never-crash, format validator, Task 1 fallback tested on the real model) → Stage 1 stress suite S1–S13 (invented words, several testimonies per line, other layouts, several targets, pronouns, hard negations, attacks on content, hard questions, cycles, huge graphs, hard names, other vocabulary, combo) → Stage 2 fixes only where an axis fails (R1–R7) → Stage 3 direct-LLM baseline → Stage 4 freeze + test-day notebook. Research ideas after Dec 12 (Roadmap, section A9).
- Stage 0 done (D16): disk cache + resumable runs, per-puzzle crash isolation, bounded Task 1 fallback (enum schema), submission validator (sample_test predictions valid), vLLM version recorded.
- Stage 1: stress suite generator (`src/argpart/stress.py`, `scripts/make_stress.py`): 13 axes, 1,220 puzzles (incl. 20 with 533–987 witnesses); gold conventions D15. Parser: fails on every axis but flags every puzzle; with a fake model, no crash on any axis. 64 tests.
- Next: `notebooks/04_stress_eval.ipynb` on Colab (L4, cache on Drive).
- Crazy tier added (D17): 6 more axes, 600 puzzles. Notebook 04 is now one full evaluation: regression (50 dev + 30 per OOD set) → 12 stress axes → 6 crazy axes → huge; about 86,000 model calls (~2.5 h on an L4), cached on Google Drive.
- Gold audit (D18): second solver + text-vs-graph + rendering checks on all 1,820 stress puzzles; found and fixed 3 generator bugs (one flipped the meaning of denials in `mega`); now 0 problems. Hand-review file: `notes/stress_review.md`.
- Is the audit itself trustworthy? Mutation test of the audit (10 kinds of injected gold bugs). It exposed a blind spot (who a pronoun sentence belongs to); closing it found a real generator bug: the binary prompt was shuffled sentence by sentence, so "He also says ..." followed the wrong witness in all 203 puzzles with pronouns (coref, combo, mega). Fixed (pronoun sentence moves with its antecedent; display order recorded and audited). Audit: 0 problems; mutation test: 1.000 on every mutation. Tests: 71 (`tests/test_audit.py` new). Details in D18.
- Next: run `notebooks/04_stress_eval.ipynb`; read every failure before trusting the numbers.
- Second generator, graph first (Steging-style, D19): `src/argpart/synth.py`, same 19 axes, new wordings, puzzle k copies the shape of dev puzzle k; plain twin per puzzle. Gold = solver = second solver = closed form; audit 0 problems on 2,582 puzzles; mutation test 1.000; parser 100% on the base graphs (official template confirmed). Parser on both suites (no GPU): same Task 2 score on 18 of 19 axes; Task 1 differs by up to 0.2 on 5 axes (results.md). Tests: 77.
- Notebook 04 now runs regression → stress → crazy → synthetic → plain twins → huge (both), ~121,000 model calls (~3.5–4 h on an L4), then `compare_suites.py`.
- Full check before the GPU run: dry run of notebook 04 on a fresh GitHub clone with a fake vLLM — every cell passes, resume gives identical outputs with 0 new calls. Found and fixed one bug (synthetic `questions` never produced the duplicate-statement case). Independent property check of all 4,423 gold answers: all hold. 78 tests.

## 2026-12-04 (Friday)

- Notebook 04 (L4): the runtime disconnected inside the first synthetic set (51,124 of ~121,000 calls, all saved on Drive). Replaying the cache in the container gives the complete regression + stress results (results.md): regression 1.000 everywhere; 9 axes robust (0.97–1.00); 9 fail, with 4 causes: invented verb glued to the speaker (nonce, alien) → new R8; several testimonies per line (multiline, narrative) → R1; several targets (multitarget, cycles) → R2; pronoun speakers (coref) → R3.
- vLLM 0.34.0 (the run's version) pinned in notebook 04 and `requirements-gpu.txt`: the cache keys include it, so a newer vLLM would ignore the 51,124 saved answers.
- Next: rerun notebook 04 (resumes from the cache, ~70,000 calls left, ~2 h) for the synthetic suite + comparison; meanwhile Stage 2 fixes R8, R1, R2, R3.

## 2026-12-05 (Saturday)

- External code audit (`audit.md`): checked every claim against code and data, then fixed all that held (D20): parser reads every line of a repeated speaker; `segment` finds the question and rule in any layout; Task 1 handles questions about a witness, several speakers (any believed, D15) and denials; self-attacks kept when real; one bad puzzle or an over-long prompt no longer fails a run; scoring and validator edge cases; phrase transform fixed (48 `mega` puzzles had attacks written without the rule's phrase); 4 more gold-audit checks and 3 more mutations; notebooks pinned, streamed, fail loudly. 116 tests.
- Correction to Dec 4: `layout` 0.990 was partly luck (24 `question_first` puzzles were answered without reading the question). Replay of the real answers after the fixes: regression still 1.000; `questions` 1.000; `cycles` T2 0.170 (was 0.020).
- Checks: parser 100% on train (3,000) and dev with no flag; notebook 04 dry run with a fake vLLM passes every cell, and a resume makes 0 new calls.
- Next: rerun notebook 04 for the synthetic suite + the comparison; Stage 2 fixes R8, R1, R2, R3.
- Notebook 04 ran to the end with the code from before the audit fixes (all 46 sets, `runs/Eval_notebook4`). Replaying its answers with the fixed code (results.md): the repeated-speaker parser fix is the one that matters most (official-format synthetic puzzles: hybrid T2 0.745 → 0.955, 175 silent wrong answers → 0); `questions` and `cycles` improve as on Dec 4; the new gold audit finds 48 `mega` puzzles whose gold contradicted the rule (D20 corrected: the 52 `nonce` puzzles only had distractors with the English phrase). New weaknesses seen only in the synthetic suite: content attacks worded differently ("Y's account is fabricated": `content` 0.42), decoys worded differently ("asks the court whether"), names with titles. On official-format puzzles the flags `cycle` and `query_ambiguous` send to the LLM puzzles the parser gets right (100/100, 21/21 vs 65, 17).
