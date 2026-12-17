# Academic & Technical Verification Audit Report

This report documents the iterative verification loop applied to `paper/main.tex`, `paper/custom.bib`, and `paper/generate_figures.py` before delivery. Every number, technical claim, citation, LaTeX command, and layout constraint was checked directly against primary repository artifacts, frozen git commit `917843e`, Vast.ai inference logs, and the official PART 2027 leaderboard HTML (`17 Dec 2026, 11:11 UTC+01:00`).

---

## Summary of Audit Rounds

| Round | Scope | Issues Found | Status |
|---|---|---:|---|
| **Round 1** | Visual inspection of `fig1`–`fig3`, raw HTML leaderboard cross-check, commit `917843e` code audit, artifact cross-check, LaTeX/BibTeX static analysis, 4-page budget calculation | 9 issues (4 Critical, 5 High) | All fixed |
| **Round 2** | Re-verification after figure tightening, BibTeX author fix, factual/LaTeX fixes, and first prose pass | 1 issue (estimated 4.26 pages > 4.00 limit) | Fixed |
| **Round 3** | Full automated verification of all 34 checks + real PDF MediaBox page-budget calculation + ACL template PDF cross-check | **0 errors, 0 warnings** (3.91 est. pages) | **PASS** |

---

## Discrepancies Caught & Fixed

### Critical Fixes
1. **Overleaf `pdflatex` compile failure (`\h{a}`)**: Initial draft used `\emph{Th\h{a}o}` twice. `\h` is defined only under Vietnamese `T5` encoding and fails under `\usepackage[T1]{fontenc}`. Replaced with T1-safe prose (`Vietnamese \emph{Thao} with hook-above \texttt{U+1EA3}`).
2. **Table 1 ranked median errors**: Cross-checking all 59 rows of `leaderboard.html` programmatically (0/59 row mismatches on both tables) revealed three off-by-small-delta medians in the initial draft:
   - Task 1 Set 3 Accuracy median: `0.778` -> **`0.792`**
   - Task 2 Set 3 Mean F1 median: `0.746` -> **`0.738`**
   - Task 2 All Sets median: `0.752` -> **`0.757`**
3. **Table 3 Set 2 `Q-Unc` error**: Initial draft listed `query_uncertain = 1` on Set 2. Re-verifying the Vast.ai official log (`top_flags=[('target_not_witness', 513), ('name_aligned', 214), ('speaker_not_in_line', 50), ('query_not_found', 1)]` — only 4 items from `most_common(5)`) and `917843e:src/argpart/system.py` confirmed `query_uncertain = 0` on Set 2; the single `query_not_found` occurred because the matched line's speaker had been dropped by `speaker_not_in_line`. Corrected `1` -> **`0`**.
4. **4-page ACL limit overflow**: Initial draft was ~2,536 body words (~5.15 estimated pages). Tightened figure aspect ratios cleanly (visually re-inspected all 3 PNGs to confirm zero overlaps/clipping/missing glyphs) and removed cross-section prose redundancy down to 1,741 body words (**~3.91 estimated pages** using actual PDF `MediaBox` dimensions).

### High-Priority Academic Precision Fixes
5. **Notebook 02 testimony sum**: `notes/results.md` had a manual arithmetic typo (`67,764`). Direct summation of `runs/llm/Qwen3.5-4B/*/scores.json` (`9649 + 23650 + 7439 + 6537 + 6537 + 7395 + 6537`) proved the exact count is **`67,744`** (59 raw errors = 99.91% accuracy). Corrected in `main.tex`.
6. **Mutation test count**: Direct inspection of `917843e:scripts/mutation_test_audit.py` (`MUTATIONS` dict) verified **`14`** injected mutation bug types (not `13`). Corrected in `main.tex`.
7. **Table 2 `large` aligned Task 1 F1**: Computed directly by replaying `runs/llm/Qwen3.5-4B/large/raw.jsonl` through `917843e:src/argpart/llm_extract.py` against `data/ood/large.jsonl`, confirming exact scores `Perf. G. = 0.995`, `T1 F1 = 1.000`, `T2 Str. = 0.995` (eliminating the `--` placeholder).
8. **Unverified sub-count removed**: Replaced `116/155` on post-submission rewriter `multiphrase` failures (whose raw rewrite cache is not stored locally) with the directly verified **`33/50 puzzles, 155 missed edges`** from `ablation_eval/.../rewriter/multiphrase/errors.jsonl`.
9. **BibTeX `yang2025qwen3` authorship**: Updated from `{{Qwen Team}}` to the exact arXiv authorship (`Yang, An and Li, Anfeng and Yang, Baosong and ... and others`) matching the `yang2025qwen3` citation key.

---

## Verification Matrix (Final Pass: 34/34 Checks Passed)

- **Official leaderboard (`leaderboard.html`, 59 runs × 2 tasks)**: `0` mismatches across all 118 rows; Archeology exact ranks verified (`#5/45` T2 strict `0.828`, `#3/45` T2 Mean F1 `0.960`, beats `10/10` oversized runs on Mean F1; `#11/45` / `#9/22` unique compliant teams T1 macro-F1 `0.874`).
- **Commit `917843e` fidelity**: Verified zero post-submission features (NFKD folding, Damerau-Levenshtein, 4-field prompts, sentence rewriter, updated parser) are attributed to official Run 1. Post-submission ablations are cleanly isolated in Section 5.4.
- **Pre-test & post-submission raw JSON checks**:
  - `runs/bakeoff/*/scores.json` -> Table 2 bake-off rows exact.
  - `runs/llm/Qwen3.5-4B/*/scores.json` + `large/raw.jsonl` -> `67,744` testimonies, Table 2 alignment rows exact.
  - `runs/system_eval/.../scores.json` -> `1,498` puzzles (`1.000 / 1.000`), parser bounds exact.
  - `runs/Eval_notebook4/.../comparison.md` -> `1,820` stress + `2,603` synth = `4,423` puzzles; `huge` (`533–987` witnesses), McNemar p-values (`6.94e-18`, `1.22e-4`, `2.44e-4`), Dec 4 provenance + Dec 5 replay caveat exact.
  - `ablation_eval/.../summary.json` & `errors.jsonl` -> `103,760` calls, `0` extra edges (`edge_precision=1.000`), all 5 rows × 5 columns of Table 4 exact, `6/6` and `9/9` Vietnamese *Thao* errors exact, `33/50` puzzles / `155` missed edges exact.
- **LaTeX, BibTeX & ACL Guidelines Compliance**:
  - `\documentclass[11pt]{article}`, non-anonymous `\usepackage{acl}`, `\usepackage{times}`, default caption sizes untouched.
  - `0` raw non-ASCII characters in both `custom.bib` and `main.tex`.
  - `7/7` `\cite` keys matched 1:1 with `custom.bib`; required PART 2027 placeholder citation present; DOIs/URLs included.
  - `7/7` `\label`/`\ref` pairs matched 1:1; all environments, braces, `$` math delimiters, and tabular column counts exact.
  - All 3 vector `.pdf` figures present, serif-matched, visually verified via 300-DPI `.png` renders with 0 overlaps and 0 matplotlib glyph warnings.
