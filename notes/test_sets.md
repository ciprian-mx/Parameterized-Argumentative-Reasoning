# The official test sets (released Dec 7, analysed Dec 8)

Files: `part_test_set_{1,2,3}_1k.jsonl`, 1,000 puzzles each, kept outside the repo (`ArgPart/Official tests/data/`). `train.jsonl` and `sample_test.jsonl` in the release are byte-identical to ours. Every row has only `id`, `binary_prompt` and `multi_label_prompt`: no answers and **no `witnesses` field**.

Task page: set 1 has the training distribution; set 2 is "slightly more difficult" and "the final ranking is most likely to be based on test set 2"; set 3 "features extreme variation".

Everything below comes from the inputs alone (there are no labels). Nothing from the test sets was used for training or model selection. A "yes rate" is the share of "yes" answers our parser gives, not the gold.

## 1. The three sets side by side

| | train | test 1 | test 2 | test 3 |
|---|---|---|---|---|
| puzzles | 3,000 | 1,000 | 1,000 | 1,000 (5 blocks of 200) |
| testimonies per puzzle, median / max | 32 / 73 | 32 / 69 | 141 / 314 | 292 / 464 |
| testimonies in total | 96,722 | 31,928 | 142,054 | 297,953 |
| witnesses per puzzle, min–max | 5–73 | 5–69 | 1–314 | 201–357 |
| longest attack chain, mean / max | 18 / 49 | 18 / 49 | 50 / 250 | 146 / 299 |
| most attackers on one witness, mean / max | 4.5 / 34 | 4.4 / 25 | 19 / 87 | 20 / 83 |
| cycles, self-attacks, a witness attacking two others | none | none | none | none |
| shape around the queried witness | chain 50 %, star 50 % | same | star 75 %, chain 25 %, 2 single witnesses | chain 50 %, star 50 % |
| attacks on non-witnesses, mean / max per puzzle | 1.6 / 5 | 1.5 / 5 | 2.7 / 10 | 3.1 / 10 |
| attack phrases | 41, one per puzzle | the same 41 | 43: + "a Baron Munchausen", "a quisling" | the 43; lists of 1–4 phrases (B2); 50 invented words (B4) |
| names | 474 | the same 474 | 43,265, 99 % not in train | 32,357, 99 % not in train; B4 random lowercase strings |
| testimony templates | `Witness W says that S` | same | same | + `"S", says witness W` (B1), + `Witness W says they trust T` (B5) |
| Task 1 question | can we believe that S? | same | can **it be believed** that S? | as in test 2 |
| statements that are not attacks | 1 per puzzle (the queried fact) | 1 | 1 | 1, + about 78 distractors per puzzle in B3 |
| attack written right after its target | 46 % | 46 % | 1 % (shuffled) | 1 % |
| binary vs multi-label prompt | same lines, half reshuffled | same | identical lines and order | same graph; distractor lines drawn again in 549 puzzles |
| "yes" rate | 0.375 (gold) | 0.376 | 0.136 | 0.255 (B2, only listed phrases: 0.305) |

Test 1 is train again: same templates, phrases, names and graph statistics. Test 2 keeps the training template but has 4.4× larger graphs, international names and a new question wording. Test 3 has about 9 times as many testimonies per puzzle as train, plus one new surface change per block.

## 2. Test set 3, block by block

B1, B2, B3 and B5 are the same 200 base puzzles: puzzle i, 200+i, 400+i and 800+i have the same witnesses, attack graph, fact and question, each with a different surface change. B4 is a separate set of 200 graphs with the same size and shape statistics.

| block | ids | what changes | testimonies per puzzle | effect on the graph |
|---|---|---|---|---|
| B1 | 0001–0200 | 97 % of the testimonies are written `"Y is <phrase>", says witness X` (speaker last, in quotes) | 267 | none |
| B2 | 0201–0400 | the rule lists 1–4 phrases ("… that they are a faker, not believable.") and the attacks use them. In 180 puzzles a few attacks (median 3 %, at most about 20 %) keep the base puzzle's old phrase, which the rule no longer lists. In 7 puzzles every attack keeps it ("a snake-oil salesman", "a Baron Munchausen") | 267 | those edges disappear if only listed phrases count (section 5) |
| B3 | 0401–0600 | about 78 extra statements per puzzle, each by a witness who already testifies: general knowledge ("Light can travel through a vacuum.", "Carbon is a chemical element.") and case statements ("the witness is mistaken", "the defendant lied to police") | 345 | none: no extra statement is an attack |
| B4 | 0601–0800 | everything invented: lowercase names ("xrizku"), attack word ("wimuc"), a one-word fact ("gohdxwst"). The template is the usual `Witness … says that` | 264 | its own graphs |
| B5 | 0801–1000 | about 80 extra lines `Witness W says they trust T`, each by a witness who already testifies | 347 | none: under the rule, trusting someone is not an attack |

Under the rule, B1, B3 and B5 therefore have the same answers per base puzzle, and so does B2 if the old phrases still count. This is a consistency check that needs no labels.

**Names.** Sets 2 and 3 contain witnesses called "a", "e", "n", "F", "J", "The", "Is", "Are", "Be", "In", "On", "To", "Said", "Will", "One", "Way", "Sun", "Ice", "An", "Baron" and "Gregorian", plus names with apostrophes ("Ken'ichi", "Da'd"). Examples: "Witness Stelios says that Is is a saboteur", "Witness Kristijan says that a is a deceiver", "Witness Eko says that An electron has a negative electric charge." (a witness is called "An"). In test 2, 121 puzzles have a name that is an English word, a single letter, has an apostrophe or starts in lowercase.

## 3. What we anticipated and what is new

| in the test | where | anticipated by | status |
|---|---|---|---|
| larger graphs, deeper chains | 2, 3 | `huge` (533–987 witnesses), `large` | solver: fine. LLM: cost (section 4) |
| new attack phrases | 2, 3 | `vocabulary`, `nonce` | parser reads the phrase from the rule; LLM `vocabulary` 1.000 |
| new names: hyphens, diacritics | 2, 3 | `hardnames`, `names` | parser: name-agnostic regex. LLM: `names` 1.000 |
| names that are English words, single letters, lowercase | 2, 3 | partly (`hardnames`) | parser: fine. LLM: synthetic `hardnames` 0.86, where names with titles, initials or lower case lost their attacks |
| "can it be believed that" | 2, 3 | `questions`; `query.py` already strips this wording | LLM route: fine. **Parser: does not know it**, so every puzzle of sets 2 and 3 goes to the LLM |
| speaker after the sentence, in quotes | 3 (B1) | `reported` (LLM 0.979 / 0.980) | LLM: fine on 30-testimony puzzles. Parser: unparsed |
| invented names, attack word and fact | 3 (B4) | `alien`, `nonce` (there the failures came from invented verbs, R8; B4 uses "says that") | parser: fine once the question is read. LLM: lowercase names are a known weak spot |
| distractor statements by witnesses | 3 (B3) | `narrative` (in part), repeated speakers in the synthetic suite | parser: fine (repeated speakers are informational). 12 puzzles flagged by names such as "Sun" inside facts |
| trust lines | 3 (B5) | the LLM prompt: "defends someone" → no attack | LLM: should hold; this wording never tested. Parser: unparsed |
| rule with a list of phrases | 3 (B2) | no: the parser flags it (`other_is`), the LLM reads the rule | LLM: probably fine for listed phrases |
| attacks with a phrase the rule does not list | 3 (B2) | no, and our two routes disagree (section 5) | **open convention** |
| one-witness puzzles, lower "yes" rate, shuffled order | 2 | no | no effect on extraction |

## 4. What the current system does on the test (code `293bae7`)

| | test 1 | test 2 | test 3 |
|---|---|---|---|
| hybrid as of Dec 7 | parser on 1,000 / 1,000, no flag | all 1,000 to the LLM (`unknown_question`) | all 1,000 to the LLM |
| LLM calls (distinct testimony lines) | 0 | 142,051 | 298,210 |

That is about 440,000 model calls: roughly 12 h on an L4 at the speed of notebook 04 (0.1 s per call), 5.5 h at the bake-off speed (45 ms). The LLM route itself has no format problem on the test. In all 6,000 prompts, segmentation finds the rule, the testimonies and the question. In all 3,000 binary prompts, the question is matched confidently to the right testimony.

Errors compound with size. One wrong line can change a whole multi-label answer, and a puzzle has 142 (test 2) or 298 (test 3) lines instead of 32. A per-line error rate that was invisible on our 30-line suites would cost whole puzzles here.

Format fixes to the parser, prototyped outside the repo (nothing in `src/` changed yet):

| parser reads also | test 2 kept by the parser | test 3 kept | LLM calls left |
|---|---|---|---|
| nothing new (Dec 7) | 0 | 0 | 439,940 |
| "can it be believed that" | 998 | 385 (B3 185, B4 200) | 217,547 |
| + quoted testimonies, phrase lists, trust lines (only listed phrases count) | 998 | 981 | 7,413 |

The puzzles still flagged:
- 2 in test 2: witnesses called "a" and "Baron", whose names occur inside other testimonies;
- 12 in B3: witnesses called "Sun", "An", "Way", "Gregorian", "One" or "Ice", whose names occur inside general-knowledge statements;
- 7 in B2: no attack at all when only listed phrases count.

The planned C1 change (case-insensitive name check) would flag 3 more test-2 puzzles, for names like "Is" and "The".

## 5. Open convention: a phrase that the rule does not list (B2)

The rule in part-test3-0201 says "… that they are a faker, not believable"; five testimonies say "X is mendacious". Does that count as an attack?

- **Stakes:** in B2, the answer changes for 46 of 200 binary questions and 185 of 200 multi-label lists.
- **Our two routes disagree.** The parser treats any phrase other than the rule's as a fact (flag `other_is`). The LLM prompt counts "something with the same meaning", and our `synonyms` OOD set is labelled that way.
- **For "only listed phrases count":**
  - the rule now lists its phrases explicitly;
  - the leftover phrase is always the base puzzle's old one, on random edges spread over the prompt. It works like the attacks on non-witnesses in train: a distractor that looks like an attack;
  - the task is "parameterized", and the README says "Answers must strictly follow the instruction in the prompt".
- **For "same meaning counts":**
  - every phrase comes from the same pool of near-synonyms;
  - the 7 puzzles where every attack keeps a multi-word old phrase look more like a rendering glitch than a design.

Question for the organizers: to send. Until they answer, two runs can cover both readings; only B2 differs between them.

## 6. Not in the test

The test has none of the following, all of which our suites covered:
- several testimonies per line, several targets, pronoun speakers;
- invented verbs, or any verb other than "says";
- denials, content attacks, questions or conditionals about an accusation;
- cycles and self-attacks;
- other layouts, narrative paragraphs, typos;
- questions about a witness, a statement made by several witnesses, the `witnesses` field.

R1, R2, R3, R8 and the planned list-of-testimonies output format therefore do not change any test score. They remain research items for the paper, to measure on our suites after the deadline.
