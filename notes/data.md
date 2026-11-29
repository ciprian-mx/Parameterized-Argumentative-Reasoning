# What the data shows

Source: `python scripts/analyze_data.py` → `runs/data_analysis/report.md` (train) and `runs/data_analysis_sample/report.md` (sample_test).

## Format

- Each row: `id`, `binary_prompt`, `multi_label_prompt`, `binary` ("yes"/"no"), `multi_label` (list of names). The last two are absent in the test sets.
- A single prompt template across the whole training set:
  > The following is a reasoning puzzle. Witnesses should always be believed unless there is believable testimony that they are **⟨PHRASE⟩**. Now consider the following facts: …
- Every testimony has the form `Witness <Name> says that <statement>`:
  - **attack:** `<Target> is ⟨PHRASE⟩`, where the target is a witness;
  - **fact:** anything else ("the account was hacked").
- Task 1 question: `can we believe that <statement>?`; Task 2: `which witnesses can be believed?`.

## Attack phrases

- **41** distinct phrases, each used in 58–92 puzzles (full list: `runs/data_analysis/attack_phrases.csv`).
- **One phrase per puzzle**, declared in the rule and used verbatim in every attack. No "X is …" testimony uses a different phrase.
- Examples: a spy, a mole, a perjurer, lying, not reliable, a snake-oil salesman, unworthy of belief, an impostor.

## Graph structure

| Measure | Min | Median | Max |
|---|---|---|---|
| witnesses | 5 | 32 | 73 |
| attacks | 4 | 30 | 67 |
| facts (non-attack testimonies) | 1 | 2 | 6 |
| depth of the queried witness | 1 | 13 | 49 |
| direct attackers of the queried witness | 1 | 2 | 34 |
| witnesses outside the queried component | 0 | 1 | 24 |
| prompt length (characters) | 482 | 1,784 | 3,913 |

- Every witness attacks **at most one** other witness (out-degree ≤ 1).
- The queried witness never attacks anyone; the queried statement is always a fact made by exactly one witness.
- Shape of the queried component: **50% chain, 50% star**. No cycles.
- Names: 474 distinct, all single-word, letters only.
- 4,373 distinct facts (investigation / trial domain: "the message was deleted", "the medicine expired", …).

## Labels

- Task 1: **62.5% "no"**, 37.5% "yes". An "always no" system gets accuracy 0.625 but macro-F1 ≈ 0.38.
- Task 2: at least half of the witnesses are always believed (`frac_believed` between 0.50 and 0.92), which is why item F1 is high even for weak systems.
- **Odd depth → always "no"**: the direct attacker on the longest chain is believed.
- Even depth → "yes" only if every branch has even length; P(yes) ≈ 0.4–0.5 at small depths (many stars), 1.0 above depth 27 (chains only).
- P(yes): chains 0.50, stars 0.25.

## Ordering

- Only 50% of the prompt pairs list the testimonies in the same order (75% in sample_test).
- 75% of the attacks appear in the text **after** their target: the graph cannot be read top-down.

## sample_test (20 puzzles)

- Same template, same patterns; the parser raises no flags. Witnesses 10–64, depth 5–48.
- Confirms the format of test set 1; says nothing about test sets 2 and 3.

## Implications

1. On the training distribution, the problem is solved exactly by code (parser + solver = 100%).
2. For an LLM answering directly, the problem is hard: parity over up to 49 steps, shuffled order, distractors.
3. Test sets 2 and 3 will change exactly what makes the parser work: the template, the attack phrases (possibly several per puzzle), the statements, the names, the size and shape of the graph. This is where an LLM extractor should add value.
4. The submission example on the task page includes an empty list (`"multi_label": []`), so test puzzles may exist where nobody is believed. This never happens in train: a possible hint about test sets 2/3 (e.g. cycles, or every witness being attacked).
