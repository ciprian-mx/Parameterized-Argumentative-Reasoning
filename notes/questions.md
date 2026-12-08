# Open questions

## For the organizers

Answered by Michiel (PART2027) on Nov 30:

- [x] Is a symbolic solver (deterministic code, no learned parameters) allowed in the pipeline? **Yes**, a small LLM combined with a symbolic solver is allowed. Warning: "the test set may have an unexpected distribution shift". The LLM counts towards the total parameter budget (the parser and the solver have no parameters).
- [x] How are parameters counted for the 8B limit? **Total parameters, embeddings included**, so Qwen3-8B (8.2B) is too large.
- [x] Will the gold labels of the test sets be released? **Yes**, after the final evaluation, for our own analysis.
- [x] No answer: can test sets 2 and 3 contain cycles or several attack phrases in the same puzzle? The submission example includes an empty list. **Seen in the test inputs (Dec 8):** no cycles or self-attacks in any set; several phrases per rule in test 3, block B2 (`notes/test_sets.md`).
- [x] New: will the test files contain a `witnesses` field? The task page says every item has "a list of all witnesses", but `train` and `sample_test` on Hugging Face have no such column. **No** (Dec 8): the test files have only `id`, `binary_prompt` and `multi_label_prompt`.
- [ ] Dec 8, to send: when the rule lists phrases ("… that they are a faker, not believable") and a testimony uses a phrase it does not list ("X is mendacious"), is that an attack? It decides 46 binary and 185 multi-label answers in test 3, block B2 (`notes/test_sets.md`, section 5).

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
