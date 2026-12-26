# Extraterrestrial Cadastral Science and Property-Rights Governance: A 4D LADM Extension, Game-Theoretic Bargaining Model, and Lean 4 Formalization

**Author:** Hyeon-Geun Oh (오현근), Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea  
**ORCID:** [https://orcid.org/0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)  
**Date:** December 2026 (Working Paper v1.0)  
**Companion Repository:** [`ohhyeongeun/post-labor-asi-political-economy`](https://github.com/ohhyeongeun/post-labor-asi-political-economy)

---

## Abstract

Rapidly expanding lunar polar exploration, autonomous robotic mining, and mega-constellation deployment in low Earth orbit (LEO) expose a structural contradiction in international space governance: the Outer Space Treaty of 1967 forbids national appropriation by claim of sovereignty, yet emerging national statutes and bilateral instruments create *de facto* exclusive operational zones and resource extraction entitlements without a standardized, multi-dimensional cadastral registry.

Extending the companion paper on resource bargaining, property-rights persistence, and capital obsolescence (`ohhyeongeun/post-labor-asi-political-economy`), this working paper develops:

1. **A 4D LADM-ET Extension (ISO 19152 Edition II):** Planetary and orbital reference frames (`Lunar-ME`, `Lunar-PA`, `Mars-IAU2015`, `Earth-LEO`, `Earth-GEO`), subsurface regolith parcel topology, and half-open temporal validity intervals `[t_start, t_end)`.
2. **Legal-Economic Analysis:** Reconciling *de jure* non-sovereignty (OST Art. II, Moon Agreement) with *de facto* operational exclusivity (Artemis Accords Sec. 11 safety zones, US CSLCA 2015, Luxembourg Space Resources Act 2017, Hague Building Blocks 2019).
3. **Game-Theoretic Model:** Asymmetric Nash bargaining between early autonomous AI-robotic settlers and latecomer polities; Tullock priority-claim racing and rent dissipation; welfare comparison of open-access commons, perpetual *de facto* claims, bounded usufruct leases, and Harberger-taxed usufruct rights.
4. **Formalization & Verification:** 12 structural and economic theorems encoded in `Formalization/ExtraterrestrialCadastre.lean` (Lean 4 core syntax) and 8 passing `pytest` assertions plus 3 reproducible figures in `simulations/verify_model.py`.

---

## 1. 4D Planetary and Orbital Cadastre (LADM-ET)

Every spatial unit is encoded as a typed 4D bounding volume:

$$P = \bigl(f,\; [x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}] \times [z_{\min}, z_{\max}],\; [t_{\mathrm{start}}, t_{\mathrm{end}})\bigr)$$

where $f \in \{\text{Lunar-ME}, \text{Lunar-PA}, \text{Mars-IAU2015}, \text{Earth-LEO}, \text{Earth-GEO}\}$. Extending ISO 19152's Rights, Restrictions, and Responsibilities (RRR) triad, LADM-ET replaces freehold title with:
- **Right:** Time-bounded usufruct extraction / orbital occupancy.
- **Restriction:** Safety-zone buffer separation ($\delta \ge 0$) preventing harmful interference.
- **Responsibility:** Site remediation, telemetry notification (OST Art. XI), and orbital passivation.

**Separation rule.** Lunar-ME and Lunar-PA describe the same body, with coordinates of one surface point differing by roughly 860 m (Fienga, Rambaux & Sośnica, 2024). Two spatial units are certified as separate only if they lie in different physical domains, or share one frame and are disjoint along an axis. Units on the same body in different frames are treated as a potential conflict until transformed to a common frame.

---

## 2. Legal-Economic Tension

| Instrument | Year | Resource Extraction Status | Cadastral Mechanism |
| :--- | :---: | :--- | :--- |
| Outer Space Treaty | 1967 | Art. II bars national appropriation; Art. I free use | Art. XI notification; no parcel registry |
| Moon Agreement | 1979 | Common heritage of humankind | Calls for future international regime |
| US CSLCA (51 U.S.C. § 51303) | 2015 | Citizens may own/sell extracted abiotic resources | Disclaims sovereignty over celestial bodies |
| Luxembourg Space Resources Act | 2017 | Space resources capable of appropriation | Mission authorization; non-transferable |
| Hague Building Blocks | 2019 | Mutual recognition of priority resource rights | Proposes international priority registry |
| Artemis Accords | 2020 | Sec. 10 affirms OST-consistent extraction | Sec. 11 temporary safety zones |

---

## 3. Game-Theoretic Model

### Asymmetric Nash Bargaining
Between an early autonomous AI-robotic settler (outside option $d_1$, weight $\alpha$) and a latecomer polity (outside option $d_2$, weight $1-\alpha$) splitting surplus $W \ge d_1 + d_2$:

$$u_1^* = d_1 + \alpha (W - d_1 - d_2), \qquad u_2^* = d_2 + (1-\alpha)(W - d_1 - d_2)$$

### Bounded Lease vs. Perpetual Claim Threshold
Under gross resource value $V$, scale $S$, perpetual-claim dissipation $d_{\mathrm{perm}}$, bounded-lease dissipation $d_{\mathrm{lease}}$, and registry cost $C_{\mathrm{adm}}$:

$$W_{\mathrm{lease}} > W_{\mathrm{perm}} \iff C_{\mathrm{adm}} S < V (d_{\mathrm{perm}} - d_{\mathrm{lease}})$$

### Harberger-Taxed Usufruct Holding Condition
An incumbent retains a parcel at self-assessed transfer price $p_{\mathrm{self}}$ and tax rate $\tau > 0$ only when private use-value flow satisfies:

$$\tau p_{\mathrm{self}} \le v_{\mathrm{priv}}$$

Overvaluation ($v_{\mathrm{priv}} < \tau p_{\mathrm{self}}$) generates negative net flow, curbing speculative hoarding of illuminated lunar crater rims and crowded orbital shells.

---

## 4. Lean 4 Formalization Highlights

`Formalization/ExtraterrestrialCadastre.lean` formalizes 12 core theorems using self-contained Lean 4 core syntax (zero Mathlib dependency required):

1. `safetySeparated_implies_spatiallySeparated`
2. `disjoint1D_symm`
3. `spatiallySeparated_symm`
4. `temporalDisjoint_symm`
5. `compatible_not_conflict`
6. `sequential_renewal_compatible`
7. `leasesCompatible_symm`
8. `bounded_dominates_perpetual`
9. `nashPayoff1_ge_disagreement`
10. `nashPayoff2_ge_disagreement`
11. `nashPayoffs_feasible`
12. `harberger_overvaluation_discouraged`

*Note:* the file was compiled with Lean 4.37.1 on 26 December 2026 (exit code 0, no `sorry`, no added axiom).

---

## 5. Reproducibility

Run the Python verification suite and regenerate all three figures:

```bash
python3 simulations/verify_model.py
pytest -v simulations/verify_model.py
```

Compile the LaTeX manuscript:

```bash
cd paper
pdflatex paper.tex
bibtex paper
pdflatex paper.tex
pdflatex paper.tex
```

Full verified citations (26 entries) are maintained in [`paper/references.bib`](paper/references.bib).


## Limitations

- The result that bounded leases outperform perpetual claims follows from the assumption that leases dissipate less rent ($d_{\mathrm{lease}} < d_{\mathrm{perm}}$). The model shows when that saving covers the cost of administration; it does not show that the saving exists.
- The bargaining weights, outside options, dissipation rates and congestion parameter ($k=0.16$) are illustrative. No operator data were used to estimate them.
- The 4D LADM extension is a schema on paper. It has not been implemented in a spatial database or tested with lunar or orbital data.
- The reading of treaties and national statutes is an academic comparison and not a legal opinion.

## AI-Assistance Disclosure

Portions of literature verification, drafting, LaTeX formatting, Lean 4 encoding, and Python verification scripts received AI research assistance; the human author remains fully responsible for all claims, citations, proofs, and interpretations. The Lean file was compiled with Lean 4.37.1 on 26 December 2026 (exit code 0).

In the revision of 26 December 2026, Claude (Anthropic) was used to check the bibliographic records against Crossref, to compile the Lean file (Lean 4.37.1, exit code 0), and to draft the added source notes and limitations.
