# Open questions

## For the organizers (draft under review by the supervisor)

- [ ] Is a symbolic solver (deterministic code, no learned parameters) allowed in the pipeline?
- [ ] How are parameters counted for the 8B limit? Qwen3-8B has 8.2B total parameters (6.95B without embeddings).
- [ ] Will the gold labels of the test sets be released after Dec 15, for the error analysis?
- [ ] (possible addition) Can test sets 2 and 3 contain cycles or several attack phrases in the same puzzle? The submission example includes an empty list.

## For the supervisor

- [ ] Team name; working alone or with other students?
- [ ] GPU: Kaggle or a faculty server?
- [ ] Both subtasks (the same graph answers both)?
- [ ] Strategy for the 3 runs: should one of them be the direct LLM, to get the official comparison for the paper?
- [ ] Paper authorship; attending the workshop (Mar 9–14) and the registration fee.

## Technical

- [ ] Which ≤ 8B LLM runs well on a T4 (Kaggle) with vLLM: Qwen3-4B vs Qwen2.5-7B-Instruct?
- [ ] Extraction over the whole prompt vs one sentence at a time: which is more robust to variations?
