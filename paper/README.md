# Archeology at PART 2027 — Overleaf LaTeX Package

This folder contains the complete, audited 4-page ACL system description paper for **Team Archeology** (Run 1, strictly frozen pre-test commit `917843e`), prepared according to the [PART 2027 System Paper Guidelines](https://argpart.github.io/system-paper-guidelines.html).

## Contents

- `main.tex` — Complete ACL 11pt two-column manuscript (non-anonymous `\usepackage{acl}`, ~1,741 body words, estimated **~3.91 pages** before References).
- `custom.bib` — Pure-ASCII BibTeX file (7 entries with DOIs/URLs, including the required placeholder citation titled *"PART 2027: Shared Task on Parameterized Argumentative Reasoning"*).
- `figures/fig1_architecture.pdf` — Vector architecture diagram of commit `917843e` (+ 300 DPI `.png` preview).
- `figures/fig2_leaderboard.pdf` — Official PART 2027 leaderboard frontier & Set 1 -> 2 -> 3 degradation curves (+ `.png` preview).
- `figures/fig3_robustness.pdf` — Pre-test dual-suite diagnostics & post-submission dev-derived ablation (+ `.png` preview).
- `generate_figures.py` — Reproducible matplotlib script that regenerates all three figures directly from verified artifacts.
- `AUDIT_REPORT.md` — Full academic & technical verification log (3 audit rounds, 0 remaining errors/warnings).

## How to Compile on Overleaf

1. Open the official ACL / EACL LaTeX template project in Overleaf (which already contains `acl.sty` and `acl_natbib.bst`).
2. Upload/replace `main.tex` and `custom.bib` in the project root (or rename `main.tex` to match your Overleaf main document, e.g., `acl_latex.tex`).
3. Create a `figures/` folder in Overleaf and upload the three vector PDFs:
   - `figures/fig1_architecture.pdf`
   - `figures/fig2_leaderboard.pdf`
   - `figures/fig3_robustness.pdf`
4. Set the Overleaf compiler to **pdfLaTeX** (Menu -> Compiler -> `pdfLaTeX`, recommended by the ACL template) and click **Recompile**.
5. **Quick pre-submission checks after compiling**:
   - **Author block**: Check lines 24–27 of `main.tex` and add any co-authors (e.g., supervisor) using `\And` if applicable.
   - **Page limit**: Confirm the main body (through *Acknowledgments*) ends on or before **Page 4** (References start on Page 4 or Page 5 and do not count toward the 4-page limit). If float placement nudges a few lines onto Page 5, slightly reduce `width=0.98\textwidth` on `fig2`/`fig3` to `0.94\textwidth` (do **not** override ACL default caption sizes or margins).
   - **Overview citation**: Keep the placeholder citation for the submission deadline; update `part2027overview` in `custom.bib` when organizers publish the final BibTeX before the camera-ready deadline.
   - **Submission portal**: Submit the compiled PDF on OpenReview using your institutional email (`ciprian-minodor.mitoceanu@s.unibuc.ro`) before **January 3, 2027, 23:59 AoE**.

## Regenerating Figures Locally

From the repository root:

```powershell
python paper/generate_figures.py
```
