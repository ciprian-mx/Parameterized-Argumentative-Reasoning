# Open questions

## For the organizers

Answered by Michiel (PART2027) on Nov 30:

- [x] Is a symbolic solver (deterministic code, no learned parameters) allowed in the pipeline? **Yes**, a small LLM combined with a symbolic solver is allowed. Warning: "the test set may have an unexpected distribution shift". The LLM counts towards the total parameter budget (the parser and the solver have no parameters).
- [x] How are parameters counted for the 8B limit? **Total parameters, embeddings included**, so Qwen3-8B (8.2B) is too large.
- [x] Will the gold labels of the test sets be released? **Yes**, after the final evaluation, for our own analysis.
- [ ] No answer: can test sets 2 and 3 contain cycles or several attack phrases in the same puzzle? The submission example includes an empty list.
- [ ] New: will the test files contain a `witnesses` field? The task page says every item has "a list of all witnesses", but `train` and `sample_test` on Hugging Face have no such column. Check on Dec 7; the code should use the field when it is present.

## For the supervisor

- [ ] Team name; working alone or with other students?
- [ ] GPU: Kaggle or a faculty server?
- [ ] Both subtasks (the same graph answers both)?
- [ ] Strategy for the 3 runs: should one of them be the direct LLM, to get the official comparison for the paper?
- [ ] Paper authorship; attending the workshop (Mar 9–14) and the registration fee.

## Technical

- [ ] Extractor model (Qwen3-8B is excluded). Default: Qwen3-4B-Instruct-2507 (4.0B total, Apache 2.0, non-thinking). Alternatives: Qwen2.5-7B-Instruct (7.6B, needs both T4s), Qwen3.5-4B (5B total with the vision encoder, hybrid Gated DeltaNet architecture, needs vLLM nightly). To confirm on Kaggle.
- [ ] Extraction over the whole prompt vs one sentence at a time: which is more robust to variations? (v1 = one testimony at a time; ablation pending)
- [ ] Is the hybrid better than LLM-only on the OOD sets, or do parser false negatives (confident but wrong, no flag) appear on some axis? → `notebooks/03_system_eval.ipynb`
