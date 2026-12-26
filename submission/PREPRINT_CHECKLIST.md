# Preprint Submission Checklist

Target venues: **arXiv** (`econ.GN` / `cs.GT` / `physics.space-ph`), **SSRN**, **Zenodo** (with DOI).  
*Note: Do NOT submit automatically; author performs final review and upload manually.*

## 1. Manuscript & Citations
- [x] Title, author affiliation (`Cheongju University`), and companion repository link verified.
- [x] All 25 citations in `paper/references.bib` verified via primary sources (DOIs / treaty citations / URLs).
- [x] Zero fabricated references or placeholder citations.
- [x] `paper/paper.tex` compiles cleanly with `pdflatex` + `bibtex` (zero LaTeX errors).
- [x] `PAPER.md` mirrors core structure and equations for GitHub readers.

## 2. Code, Formalization, & Figures
- [x] `simulations/verify_model.py` runs cleanly and passes all 7 `pytest` assertions.
- [x] All 3 figures reproducible under `simulations/figures/` (binary PNGs excluded from git via `.gitignore`).
- [x] Lean 4 check: `lean Formalization/ExtraterrestrialCadastre.lean`, compiled with Lean 4.37.1 on 26 December 2026 (exit code 0, no `sorry`, no added axiom).
- [x] Dual licensing documented in `LICENSE` (MIT for code/Lean, CC BY 4.0 for paper text).

## 3. Packaging for arXiv / Overleaf
- [ ] Regenerate figures (`python3 simulations/verify_model.py`).
- [ ] Copy `paper.tex`, `references.bib`, generated `.bbl` (arXiv prefers `.bbl`), and `figures/*.png` into a clean upload archive.
- [ ] Adjust `\includegraphics` paths from `../simulations/figures/` to `figures/` inside the upload archive.
- [ ] Confirm PDF metadata, abstract word limit (< 1,920 chars for arXiv), and CC BY 4.0 license selection on submission portal.
