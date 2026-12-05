# Design decisions

Each decision comes with its rationale; the text is meant for the *System description* section of the paper.

## D1 · Semantics: grounded, computed as a fixed point

- Witnesses are arguments; "X says that Y is ⟨phrase⟩" is an attack X → Y (Dung, 1995).
- Labelling: IN if every attacker is OUT; OUT if at least one attacker is IN; UNDEC otherwise.
- Computed iteratively until a fixed point is reached, without recursion: independent of depth (tested on a 2,001-witness chain) and guaranteed to terminate on cyclic graphs.
- **Why grounded:** the PART graphs (chains and stars of chains, no cycles) have a single complete extension, so grounded, preferred and stable semantics coincide. Grounded is the cheapest to compute and the only one that stays unique on cyclic graphs.

## D2 · UNDEC means "not believed"

- The rule in the prompt: a witness is believed *unless* there is believable testimony against them. An undecided witness is not believed with certainty, so it is treated as not believed.
- UNDEC only occurs on cycles. The official data has no cycles, so a cycle signals an extraction error (flag `cycle`).

## D3 · The attack phrase is read from the rule

- The parser does not use a fixed lexicon of attack words. It extracts the phrase from the rule ("…testimony that they are ⟨phrase⟩") and treats as attacks exactly the testimonies "⟨witness⟩ is ⟨phrase⟩".
- Advantage: works with unseen phrases as long as the rule template stays the same.
- Limitation: breaks if the template changes or a puzzle uses several phrases. These cases raise flags (`no_rule_phrase`, `other_is`, `unparsed_lines`).

## D4 · Fallback when the queried witness cannot be identified

- No match: answer "no", the majority class in train (62.5%). Flag `query_not_found`.
- Several matches: "yes" only if every witness who made the statement is believed. Flag `query_ambiguous`.
- Neither case occurs in train or dev.

## D5 · Flags instead of errors

- The pipeline never stops on an unclear case: it produces an answer and marks the puzzle (`runs/<run>/flags.jsonl`).
- Flagged puzzles will be routed to the LLM extractor (A4) and counted separately in the error analysis.

## D6 · Evaluation follows the official rules

- Names are compared case-insensitively (official rule); repeated whitespace is normalized.
- A missing item or an invalid answer counts as wrong; unknown or duplicate ids reject the file.
- Task 1: macro-F1 over "yes"/"no" (scikit-learn, `average="macro"`). Task 2: strict accuracy on sets + item F1 averaged over items.

## D7 · Fixed, stratified dev split

- 298 puzzles (~10%), stratified by shape × depth bucket × label, seed 13. P(yes): 0.372 on dev, 0.375 on train.
- The ids are tracked in git (`configs/splits/dev_ids.txt`); the script refuses to regenerate the split if the file exists.

## D8 · Extractor model: Qwen3.5-4B

- Bake-off on Colab (L4), same prompt for every model: 30 dev puzzles (1,051 testimonies) + 25 hand-written hard testimonies (`runs/bakeoff/`, `notebooks/01_model_bakeoff.ipynb`).

| Model | Total params | Probes | Testimony acc. | Edge F1 | Perfect graphs | T2 strict | ms / testimony |
|---|---|---|---|---|---|---|---|
| **Qwen3.5-4B** | 4.66B | **25/25** | **0.994** | **0.996** | **0.867** | **0.900** | 54 |
| Qwen3-4B-Instruct-2507 | 4.02B | 21/25 | 0.956 | 0.977 | 0.433 | 0.600 | 18 |
| Qwen3.5-2B | 2.27B | 18/25 | 0.952 | 0.975 | 0.433 | 0.600 | 21 |

- **Why:** best on every metric, and the only one that handles negations ("Mila is not lying" → no attack: 4/4 vs 1/4 and 0/4). 4.66B total (checkpoint incl. vision encoder) leaves 3.3B of the 8B budget. Apache 2.0. Thinking disabled for extraction.
- Cost: ~3× slower than Qwen3-4B (54 vs 18 ms per testimony on an L4), affordable for 3,000 test puzzles.

## D9 · Free-text names instead of an enum of witnesses

- v0 constrained both names to an enum of the witnesses. Error analysis of the bake-off: 5 of the 6 errors of Qwen3.5-4B, and most errors of the other models, are **forced by the enum**. When a testimony accuses someone who is not a witness (an attack-like distractor, e.g. "Zaniyah is a turncoat" with no witness Zaniyah; 429 such facts in 137 of the 298 dev puzzles), the model cannot write the real name and picks the closest witness ("Liza" → "Lizbeth", "Kyla" → "Kailani"). With near-identical names ("Janiah" / "Janiyah") the enum also induces swaps.
- v1: the JSON format stays constrained, names are free strings copied from the testimony; a target that is not a witness becomes "no attack" (flag `target_not_witness`). A few-shot example shows such a case.

## D10 · Witnesses = speakers (no parser, no gold)

- In PART every witness gives exactly one testimony, so the witness list is the set of speakers, which the extractor reads anyway. An accused person who never speaks is not a witness (an attack-like distractor) and the testimony is no attack.
- The `witnesses` field (announced on the task page, absent from the released files) is used when present; otherwise the extractor gets no witness list and the speakers define it.
- A speaker name that does not occur in its own testimony is a copying error: flagged (`speaker_not_in_line`) and dropped, so it cannot add a phantom witness to the Task 2 answer.

## D11 · Task 1: matching the question to a testimony

- Bag-of-words containment between the queried statement (question scaffolding stripped) and each testimony; a unique line containing every token is a confident match. Robust to other question templates ("should it be believed that …"), question word order ("is the milk warm?") and punctuation.
- Confident and correct on 3,000/3,000 train puzzles, 20/20 sample_test, and 1,200/1,200 OOD puzzles. Uncertain matches (paraphrased questions) go to an LLM fallback that returns the testimony number.

## D12 · One system, three modes; hybrid computed offline

- `parser` / `llm` / `hybrid` (parser when it raises no flag, LLM otherwise) in `src/argpart/system.py`. `scripts/run_system.py --mode all` runs the LLM once on every puzzle and derives the hybrid answers from the parser and LLM runs (`combine_hybrid`, identical to the online hybrid by test), so the three modes cost one GPU pass.
- Glue check with an oracle extractor (perfect per-testimony answers): 100% on dev and on all 6 OOD sets, in all modes, with and without the `witnesses` field. Any error in real runs therefore comes from the model, not from the code around it.

## D13 · Align names to their spelling in the testimony

- Notebook 02 errors: almost all are names the model "autocorrects" towards frequent spellings. The true name is always written in the testimony, so after decoding each name is replaced by the closest word n-gram of the line (edit distance ≤ max(1, len // 4); unchanged when it already occurs verbatim). Flag `name_aligned`.
- Offline re-scoring of the 67,764 raw outputs: perfect graphs 0.945–0.987 → 0.995–1.000 on every set. On by default; `--no-align` reproduces the Nov 30 runs.
- This removes the motivation for LoRA (P1): the remaining errors are not something a fine-tuned extractor needs to learn.

## D14 · OOD `names` axis v2

- In v1 a word-name given to a witness ("Hunter") could coincide with the non-witness of an attack-like distractor in the same puzzle ("Hunter is a fraudster"), which then became a real attack with gold "no attack" (2 testimonies; the model was right). v2 skips word-names that occur in the puzzle's facts; 114 of 200 puzzles change (same seed, different draws). Results on `names` before Nov 30 15:40 are on v1.

## D15 · Stress-suite gold conventions (where the task statement is silent)

- A claim that someone lied, or that their testimony is false ("Y lied", "Y's testimony is false", "everything Y said is untrue") is an attack on Y: it is testimony that Y is lying.
- A statement made by several witnesses is believable if **any** of them is believed (Task 1). The parser's earlier convention ("all must be believed", D4) never fires on the official data; the system follows the new one only after the stress run shows the case matters.
- Self-attacks and cycles follow grounded semantics: their members are UNDEC = not believed (D2). The extractor currently drops self-attacks (`self_attack` flag) — a known mismatch the `cycles` axis measures.

## D16 · Safety net before the test (Roadmap A4b, stage 0)

- `CachedEngine`: every model answer appended to a JSONL cache (key = model + vLLM version + chat + schema), flushed per chunk of 2,000; on Colab the cache lives on Google Drive, so a disconnect loses nothing.
- Per-puzzle isolation: an exception in segmentation, post-processing or solving gives the parser's answer (or "no" + empty list) with a `crash_fallback` flag; the set never stops.
- Task 1 LLM fallback shows only the 40 most similar testimonies (bounded prompt on huge puzzles) and its schema is an explicit enum of line numbers.
- `scripts/validate_submission.py`: file name, UTF-8, JSON per line, duplicate / unknown / missing ids, yes/no, names present in the puzzle. Notebook 03's sample_test predictions: 0 errors, 0 warnings.
- The vLLM version is recorded in every `scores.json`; the version used for the stress run is pinned for test day.

## D17 · Crazy tier (Sergiu: "take the difficulty up a good notch")

- Six more stress axes: `alien` (invented names + attack word + verbs), `reported` (speaker after the sentence, quotes, passive), `narrative` (testimonies inside paragraphs with sentences that are not testimonies), `noise` (typos in verbs and attack phrases, never in names; shouting; extra spaces), `decoys`, `mega` (5 shifts at once, applied in a compatible order).
- Gold convention for `decoys`: mentioning an accusation without making it is **not** an attack — questions ("asks whether Y is lying"), conditionals ("if Y is lying, the case collapses"), retracted beliefs ("used to think that Y was lying, but no longer does"), wondering, hypothetical surprise.
- A typo inside the queried statement (`noise`, `mega`) is kept on purpose: it exercises the Task 1 LLM fallback.

## D18 · The stress gold is audited before any GPU run

- The gold answers come from code, not from a model: dev graphs (parser graph = official gold on all 3,000 train puzzles) → each transformation edits the text and the gold graph in the same step → the grounded solver. They can still be wrong through generator bugs or through our conventions (D15, D17).
- `scripts/audit_stress.py` checks every puzzle: (1) a second solver — least fixed point of the characteristic function, a different algorithm from `solver.py`; (2) text vs graph — every gold attack has a sentence by the attacker naming the target, every sentence naming another witness without being an attack is a known non-attack form, every witness speaks; (3) every sentence occurs in both prompts. `notes/stress_review.md`: the 2 smallest puzzles per axis, sentence by sentence with gold labels, for reading by hand.
- Bugs it found (fixed): nested names in `hardnames` ("José O'Neil" inside "María José O'Neil"); typos inside meaning-carrying words in `noise`/`mega` ("akss whether"); and a **meaning flip** in `mega`: the reported-speech rewrite dropped the verb, turning "X denies that Y is lying" into "It is claimed by X that Y is lying" while the gold kept "no attack". After the fixes: 0 problems on 1,820 puzzles. Notebook 04 refuses to run if the audit is not clean.
- **How good is the audit itself? Mutation testing** (`scripts/mutation_test_audit.py`): each clean puzzle gets one known bug at a time (drop / add an edge, attack written as a denial and back, wrong target, wrong answer, sentence missing from a prompt, wrong speaker, pronoun sentence moved, sentences out of order), with the answers recomputed from the wrong graph as a buggy generator would. First run: 94–100% caught per mutation; the misses showed two blind spots: (a) an edge carried only by a denial (closed: `EDGE_ON_NON_ATTACK`); (b) **who a pronoun sentence belongs to** ("He also says that X is lying").
- Closing (b) found a **real bug**: the binary prompt was shuffled sentence by sentence, so in all 203 puzzles with pronoun sentences (`coref` 100, `combo` 47, `mega` 56) "He also says ..." followed another witness in the binary prompt — a reader gives the attack to the wrong person, while the gold kept the right one. In 20 `combo`/`mega` puzzles the same happened in the multi-label prompt too (a later transformation inserted a sentence between the two). Fix: a pronoun sentence moves together with the sentence before it, insertions never split them, and the gold records the display order of both prompts (`order_binary`, `order_multi`); the audit checks the text against that order and the speaker of every pronoun sentence. The other axes are unchanged (same text, the order is only recorded).
- After the fix: 0 problems on 1,820 puzzles; every mutation caught (1.000 on 10 mutation types, 1,800 puzzles; `huge` skipped for speed). `tests/test_audit.py` + a regression test in `tests/test_stress.py` keep it so.
- What this does and does not prove: the audit catches every bug *of a kind we thought of*; a new kind of bug can still pass. Defences that do not depend on our imagination: (1) read every system failure on the stress suite before trusting a number — a failure is either a system error or a gold error, and the transcript says which; (2) hand review (`notes/stress_review.md`); 0 errors in n puzzles read by hand bounds the error rate at about 3/n with 95% confidence (rule of three); (3) the stress suite is diagnostic only — it never selects the model or tunes the system on test-like data, and the competition score comes from the official gold.

## D19 · A second, graph-first generator for the same 19 axes (Roadmap A4c)

- Why: the stress suite edits official text and its graph side by side; all 4 gold bugs found so far were the two drifting apart. `src/argpart/synth.py` follows Steging, Renooij & Verheij (2025) instead: sample the graph, then write the text from it. Each testimony is a unit (speaker, kind, targets) written in one pass from a template whose kind fixes the gold (`ATTACK_KINDS` attack, the others do not), so text and gold cannot drift apart by construction. Their code has no declared licence: reimplemented from the paper, nothing copied.
- Graphs: the official shapes (Steging's linear and non-linear graphs): the queried witness attacked by k disjoint chains, other fact witnesses heading chains or alone, attack-like distractors about non-witnesses. Puzzle k of every axis copies the profile of dev puzzle k (the one stress puzzle k is built from): same longest branch, number of branches, total size, number of distractors and Task 1 label; new branch lengths, names, facts, text. Measured: the same median size, median depth and P(yes) as the stress suite on 14 of 19 axes; on `multitarget`, `cycles`, `mega` and `huge` P(yes) differs by at most 0.09, because those variations (or the huge sampler) differ.
- New wordings for every kind (denials "disputes that", decoys "were Y lying, ...", pronouns "Moreover, she ...", reported "In X's words, ...", other nonce words, names, layouts), same conventions (D15, D17). The audit's non-attack and pronoun patterns now know both wordings.
- Gold checked three ways: grounded solver = second solver (audit) = Steging's closed form (parity of the chain lengths) wherever the graph keeps the official shape (2,119 of 2,603 puzzles: all but `multitarget`, `cycles`, part of `mega` and of the twins). Units vs graph checked in the generator and in the audit.
- Plain twin for every varied puzzle: the same final graph, base names, official template (783 distinct twins). Calibration: on the 100 untouched base graphs the parser (100% on the official gold) scores 100% / 100% with no flag, so the plain template is the official one. Twins: 1,800 pairs, same Task 2 gold in all.
- Checks: audit 0 problems on 2,603 synthetic puzzles; mutation test 1.000 on every mutation (also with the unit and closed-form checks switched off: the text checks alone catch all); byte-identical rebuild on Python 3.10 and 3.13; `tests/test_synth.py`.
- Use: `notebooks/04_stress_eval.ipynb` runs both suites in the same evaluation; `scripts/compare_suites.py` gives, per axis, both scores with 95% intervals, a verdict (robust / weakness in both / suites disagree → read the failures) and the paired test varied vs plain twin (McNemar). Diagnostic only, like the stress suite: never used to pick the model or tune on test-like data.
- Dry run before the GPU run (Dec 3): fresh clone from GitHub, every code cell of notebook 04 in order with a fake vLLM (same API) and a fresh cache: all cells pass, 121,385 model calls, outputs + table + comparison + zip written; a second run on the same cache makes 0 new calls and gives identical predictions (resume works). It found one bug: the synthetic `questions` axis never asked about a statement made by two witnesses, because in the official shape every other fact witness states a distractor and only plain facts were eligible. Fixed (21 duplicates now; P(yes) 0.53, as in the stress suite) + regression test. Independent check of all 4,423 stress + synthetic gold answers with a different property (acyclic: the answer is the unique stable extension; cyclic: it is complete): all hold.

## D20 · Fixes after an external code audit (Dec 4–5)

- An external review (`audit.md`, outside the repo: 5 critical, 7 high, 7 medium, 3 low findings) was checked claim by claim against the code and the data before anything was changed. Most findings held; some severities were overstated; its fix for the `nonce` generator (a variable-width look-behind) does not compile in Python and was written differently; it missed R8. Everything below is fixed and tested.
- **Parser (C1).** A witness who testifies twice was silently read as his last line only (175 wrong answers with no flag on `synth/plain`). Now every line is read (all attacks count; the queried statement is searched in every testimony), and two flags are added: `no_witnesses`, and `duplicate_speaker`, which is informational: the parse is exact on such puzzles (322/322 on `synth/plain` with this flag alone), so the hybrid keeps the parser's answer (`pipeline.INFO_FLAGS`). `_facts_block` no longer ends the facts at a question placed before them.
- **Segmentation (C2).** `segment()` finds the question and the rule wherever they are (question first, rule after the facts, "Testimonies:" headings, answer-format footer). On the official layout it splits exactly as before: the regression replay made 0 new model calls (same prompts, same cache keys).
- **Task 1 (C3, H4, M3; Roadmap R4).** A question about a witness ("can we believe witness Bob?") is answered by whether that witness is believed. A statement made by several witnesses is believable if ANY of them is believed (D15), in the LLM route as in the parser; a line that denies or questions the statement ("Eve denies that ...") does not count as making it. No question found → "no" without a model call. The fallback's answer is mapped back to its testimony; tokens cover any alphabet; `<think>` blocks and booleans in the fallback's answer are handled.
- **Names and self-attacks (H2, H7).** Role nouns ("Source Ana"), placeholder answers ("null"), and the period of an initial or an abbreviation ("John Jr.") are handled; a name inside another ("Brien" in "O'Brien") is not a match. A self-attack is kept when the line names the witness twice (undecided, D2) and dropped when the model only copied the speaker.
- **A run never fails as a whole (H1, H3, H6).** A batch that raises is retried puzzle by puzzle, so a bad puzzle costs only itself (`generate_error` → the parser's answer); a chat longer than the context window gets an empty answer instead of failing the batch, and that answer is not cached; the witness list is shown to the model only up to 60 names (all are still used to snap names); a cache file cut by a crash is repaired before the next append; `max_tokens` and `seed` enter the cache identity when not the defaults (existing keys unchanged).
- **Scoring (C5, M2).** A missing or invalid prediction is wrong even when the gold list is empty; odd ids no longer crash the scorer. The submission validator reports unreadable or empty files, non-string ids and empty names, and checks names as whole words. `compare_suites.py` scores as the official rules do (macro-F1 with zero_division 0, invalid = wrong) and its verdict uses both intervals.
- **Generators and gold audit (C4, H5, L1).** The phrase transform (`nonce`, also part of `alien`, `combo`, `mega`) now replaces the rule's phrase in every sentence. Before, the sentences it missed kept the English phrase: in `nonce`, `alien` and `combo` these were only distractors (about non-witnesses) and denials, so the answers were right but the phrase gave them away; in `mega`, 48 puzzles had real attacks written with the English phrase while the rule declared an invented one, so the gold contradicted the rule (44 Task 2 answers; corrected Dec 5 after the full run, see results.md). `multitarget` keeps the sentence frame; new witnesses never take a name the text already uses. The audit now also checks that every attack sentence uses the rule's phrase (or a typo of it, or says the witness lied), self-accusations without a self-attack, speakers who are not witnesses, and that the question asks about the gold statement or witness; three new mutations (13 kinds). Audit and mutation scripts exit with 1 on any problem, and notebook 04 checks the exit codes (a mutation that never applied printed `nan`, which passed `min(rates) == 1.0`). Data regenerated: audit 0 problems and every injected bug caught, on both suites.
- **Notebooks and repo (M7, L3).** vLLM pinned in notebooks 01–03 as in 04; optional `COMMIT` pin in 04; the long run streams its output and stops the notebook on failure; `*.egg-info/` and `.pytest_cache/` ignored; README structure updated.
- **Tests (M1).** Tests that could not fail now do (independent solver instead of the generator's own, a silent witness, a fallback line other than 0, route and flags in the hybrid parity check, every layout). 78 → 116 tests.
- **Effect on the Dec 4 numbers** (replay of the real cached answers; only sets that needed no new model call): regression 1.000 everywhere, unchanged; `questions` T1 0.980 → 1.000 (several speakers); `cycles` T2 0.020 → 0.170 (self-attacks kept); every other such axis unchanged. `layout`, `nonce`, `alien`, `combo`, `mega` need new calls (new prompts or regenerated data): their numbers come from the next GPU run.
