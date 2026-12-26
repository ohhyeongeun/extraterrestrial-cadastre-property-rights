# Extraterrestrial Cadastral Science & Property-Rights Governance

**Working Paper, 4D ISO 19152 (LADM) Extension, Game-Theoretic Model, and Lean 4 Formalization**  
Author: **Hyeon-Geun Oh (오현근)**, Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea · ORCID: [https://orcid.org/0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)  
Companion Repository: [`ohhyeongeun/post-labor-asi-political-economy`](https://github.com/ohhyeongeun/post-labor-asi-political-economy)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25415331.svg)](https://doi.org/10.5281/zenodo.25415331)
[![Paper License: CC BY 4.0](https://img.shields.io/badge/Paper-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)

---

## 한국어 요약 (Korean Summary)

본 연구는 선행 논문(`ohhyeongeun/post-labor-asi-political-economy`)의 자원 협상·소유권 지속성·자본 진부화 분석틀을 **외계 행성·달·화성 지적학 및 소유권 거버넌스**로 확장한 오리지널 학술 워킹페이퍼 및 형식화 저장소입니다.

- **4차원 외계 지적 모델(LADM-ET):** ISO 19152(Edition II)의 권리·제한·책임(RRR) 구조를 달(Lunar-ME/PA)·화성(Mars-IAU2015)·지구 궤도(LEO/GEO) 좌표계, 지하 레골리스 3D 구획, 반개구간 시간 유효성(`[t_start, t_end)`)으로 확장합니다.
- **법·경제학적 긴장:** 1967년 우주조약(OST) 제2조 비영유 원칙과 달 협정(1979), 아르테미스 약정(2020) 안전구역, 미국 CSLCA(2015), 룩셈부르크 우주자원법(2017) 간의 *법적 비주권 vs. 사실상 배타적 이용권* 괴리를 분석합니다.
- **게임이론·복지 모형:** 초기 자율 AI·로봇 정착 주체와 후발 국가 간의 비대칭 내시 협상(asymmetric Nash bargaining), 영구 점유 경쟁에 따른 지대 소진(rent dissipation), 그리고 혼잡 외부성 하에서의 **기간제한 사용권(bounded usufruct lease)** 및 **하버거 과세 사용권(Harberger-taxed usufruct)**의 사회후생 우위 조건을 도출합니다.
- **Lean 4 형식화 및 Python 검증:** 3D 구획·안전구역 분리, 시간적 비중첩 갱신, 지대 소진 후생 임계치, 협상 보수 하한 등 12개 핵심 정리를 `Formalization/ExtraterrestrialCadastre.lean`에 형식화하고, `simulations/verify_model.py`의 `pytest` 테스트 7개와 논문용 그림 3종 생성 스크립트로 수치 검증합니다.

---

## Repository Structure

```text
extraterrestrial-cadastre-property-rights/
├── Formalization/
│   └── ExtraterrestrialCadastre.lean   # Lean 4 core formalization (12 theorems)
├── paper/
│   ├── paper.tex                       # Full LaTeX working paper manuscript
│   └── references.bib                  # 26 verified BibTeX citations (DOIs/URLs)
├── simulations/
│   ├── verify_model.py                 # Numerical checks, pytest suite & figure generator
│   └── figures/                        # Output directory (PNGs reproducible locally)
├── submission/
│   └── PREPRINT_CHECKLIST.md           # arXiv / SSRN / Zenodo readiness checklist
├── PAPER.md                            # Markdown edition of the working paper
├── README.md                           # Overview, Korean summary, build commands
├── LICENSE                             # Dual license: MIT (code/Lean) + CC BY 4.0 (paper)
└── .gitignore
```

---

## Verification & Build Status

- **Python & pytest (`simulations/verify_model.py`):** 8/8 assertions passing; generates 3 publication-style figures locally under `simulations/figures/`. *(Binary PNG/PDF outputs are `.gitignore`d and reproducible via the script below.)*
- **LaTeX (`paper/paper.tex`):** Compiles cleanly with `pdflatex` + `bibtex` (26 verified citations).
- **Lean 4 (`Formalization/ExtraterrestrialCadastre.lean`):** Self-contained Lean 4 core syntax (zero Mathlib dependency). Compiled with Lean 4.37.1 on 26 December 2026 (exit code 0). To repeat: `lean Formalization/ExtraterrestrialCadastre.lean`.

---

## Reproducibility Commands

### 1. Run Python verification & generate figures
```bash
python3 simulations/verify_model.py
pytest -v simulations/verify_model.py
```

### 2. Build LaTeX PDF
```bash
# Ensure figures exist first:
python3 simulations/verify_model.py

cd paper
pdflatex paper.tex
bibtex paper
pdflatex paper.tex
pdflatex paper.tex
```

### 3. Package for arXiv / Overleaf
```bash
mkdir -p dist/arxiv_pkg/figures
cp paper/paper.tex paper/references.bib dist/arxiv_pkg/
cp simulations/figures/*.png dist/arxiv_pkg/figures/
# Update \includegraphics paths from ../simulations/figures/ to figures/ before uploading
cd dist/arxiv_pkg && tar -czvf ../../extraterrestrial-cadastre-arxiv.tar.gz .
```

### 4. Verify Lean 4 formalization locally
```bash
lake env lean Formalization/ExtraterrestrialCadastre.lean
```

---

## How to Cite

> Oh, H.-G. (2026). *Extraterrestrial Cadastral Science and Property-Rights Governance: A 4D LADM Extension, Game-Theoretic Bargaining Model, and Lean 4 Formalization* (Version v0.1.1). Zenodo. https://doi.org/10.5281/zenodo.25415331

```bibtex
@software{oh2026extraterrestrialcadastre,
  author       = {Oh, Hyeon-Geun},
  title        = {Extraterrestrial Cadastral Science and Property-Rights Governance: A 4D LADM Extension, Game-Theoretic Bargaining Model, and Lean 4 Formalization},
  year         = {2026},
  version      = {v0.1.1},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25415331},
  url          = {https://doi.org/10.5281/zenodo.25415331}
}
```

---

## License

- **Code & Lean 4 formalization:** MIT License
- **Paper text, bibliography, & documentation:** CC BY 4.0

See [`LICENSE`](LICENSE) for details.


## AI-Assistance Disclosure

Portions of literature verification, drafting, LaTeX formatting, Lean 4 encoding, and Python verification scripts received AI research assistance; the human author remains fully responsible for all claims, citations, proofs, and interpretations. The Lean file was compiled with Lean 4.37.1 on 26 December 2026 (exit code 0).

---

**중국어판 / 中文译本:** [PDF](paper/paper.zh.pdf) · [LaTeX](paper/paper.zh.tex) — 내용이 다르면 영어판을 따릅니다. 内容如有出入，以英文版为准。
