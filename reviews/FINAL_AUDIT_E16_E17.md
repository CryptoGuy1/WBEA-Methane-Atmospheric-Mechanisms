# E16-E17 final scientific visualization and repository audit

**Scope:** audit, reporting corrections and figures only. No new experiment was run, no estimator changed, and no production analysis was re-executed (no integrity problem was found that would require it). Nothing was merged into `main`.

## 1. Repository integrity

| Check | Result |
|---|---|
| Frozen tags | `protocol-freeze` -> `2b7c79e` (annotated `2217733`); `e08-confirmation` -> `4c011a8` (annotated `20d67f4`); 30 tags present, none moved |
| Frozen code, configuration, protocol (vs `protocol-freeze`) | 0 changed lines on `main`, E16 and E17 |
| E08 registered outputs (vs `e08-confirmation`) | 0 changed lines on all three branches; H1-H3 decisions unchanged |
| Earlier experiment outputs | no file outside `experiments/E16_ventilation/` and `experiments/E17_stability_directional/` changed on either branch (other than `tests/test_seal.py`, `reviews/`) |
| E16 reproducibility | branch tests 11/11; full-sample M4 coefficients and the RSS of M1-M4 reproduce archived values (max difference 8e-17) |
| E17 reproducibility | branch tests 11/11; full-sample primary regime D reproduce archived values (max difference 8e-17) |
| E17 seal exemption | one path-prefix exception (`experiments/E17_stability_directional`) in `tests/test_seal.py`; the E08 seal guards (`src/wbea/io.py`) are unchanged vs `protocol-freeze` |
| Restricted data and credentials | no `.parquet`, `.nc`, `.xlsx` or `.env` files and no token strings in any branch tree |

## 2. The E17 commit discrepancy
`d2ff887` is the E17 results commit. `fe25dbc` is its single child and adds **one file only**, `experiments/E17_stability_directional/REPORT.md` (287 lines, all insertions). No numerical result, protocol, estimator, test, figure or other documentation changed. The execution report cited the results commit, and the branch head was the report commit pushed immediately afterwards.

The branch now has further documentation and figure commits on top. All results files remain identical to `d2ff887`.

## 3. Outstanding E16 technical questions

| Question | Verification | Outcome |
|---|---|---|
| Temporal alignment of ERA5 | E16's extractor (nearest cell, UTC - 7 h, mean of the values at h-1 and h) vs the archived `build_external.py` output, all 12 stations, development period | identical (max difference 0) |
| LPM fitted values | E16 reconstruction (cell mean of the outcome + within-cell X b) vs an explicit fixed-effect dummy regression (2 stations, Jan-Mar 2022, 3,984 rows, 144 cells) | coefficients agree to 7e-17; fitted values to 7e-15 |
| Standardised coefficients | code inspection | two definitions coexist: S is per **reference-period** SD (2021-2023 SD 1.192 deg C); the "Standardised" column is per **within-cell** SD of the absorbed predictor (for S, 0.78 reference SDs). Now defined explicitly in the corrected report |
| Contrast-function guard (DEVIATIONS D4) | main contrast table | all 12 contrasts present for each of the 3 periods; the guard affected only the M1/M4-only block-length runs, as intended |

## 4. Scientific reporting corrections (wording only; numbers unchanged)

**E16 (`experiments/E16_ventilation/REPORT.md`, new corrected report):**
- Within-cell R^2 and partial R^2 are defined and distinguished from total explained variance.
- The two standardisations are defined.
- The 21% reduction in the stability coefficient is described as shared within-cell variation, explicitly **not** mediation.
- The small M3-M4 fit difference is **not** described as equivalence.
- The LPM limitations are retained (25-28% of fitted probabilities negative).
- The exploratory classification and the descriptive status of 2026 are retained.

**E17 (`experiments/E17_stability_directional/REPORT.md`, corrected):**
- **Central conclusion:** the apparent gradient is sensitive to estimator construction and meteorological observation support, and is not statistically distinguishable from zero under the primary fixed-weight specification.
- **The inconclusive result** is not presented as evidence of no effect or of equivalence.
- **Bootstrap sign shares** are labelled descriptive (not probabilities or p-values).
- **Regime-specific lag weighting** is described as a different estimand.
- **The common-support restriction** is described as a change of population: it improves hour, wind-speed and transit-time overlap but worsens month (0.69 to 0.62) and alignment (0.97 to 0.93) overlap. It does not remove confounding, and the B-to-C change is not attributed to wind speed or time of day.
- **Pair-level intervals** are unadjusted, and pairs are dependent.
- **Smaller D** is not equated with weaker transport.
- **The 2026 support limitation** is retained.

## 5. Figures (PDF + SVG + 600 dpi PNG; PNG and SVG committed, PDF in the review ZIP)

| Figure | Size (mm) | Content | Branch / path |
|---|---|---|---|
| `e16_meteorological_associations` | 180 x 60 | (a) M4 within-cell standardised coefficients, ppb per within-cell SD (CIs = archived CIs x archived within-cell SD); (b) within-cell R^2, M1-M4, with the BLH increment | E16: `experiments/E16_ventilation/figures/` |
| `e16_blh_association_robustness` | 88 x 64 | CH4 per doubling of BLH (ppb): development, Jan-Sep 2021-2025, Jan-Sep 2026 (descriptive, open marker), ERA5 10 m wind, 7- and 30-day blocks; residual SD shown for scale | E16 |
| `e17_stability_directional_contrast` | 180 x 82 | (a) regime D and the primary Delta D on separate axes; (b) pair-level Delta D (neutral "AMS i-j" labels, all markers alike, size = pooling weight, unadjusted CIs) | E17: `experiments/E17_stability_directional/figures/` |
| `e17_contrast_robustness` | 88 x 70 | all 8 contrasts under "Uncertainty method" and "Estimand or population" headings; no shading or primary-estimate line; original network labelled "25 of 27 pairs" | E17 |
| `e17_meteorological_support` | 180 x 64 | 15-pair population before vs after restriction: projected wind speed, diurnal distributions, overlap coefficients (month worsening visible); retained 31% / 43% stated. Pair support counts are in `results/support_by_config.csv` and `results/restricted_support_check.csv` | E17 |
| `e16_e17_atmospheric_association_robustness` | 180 x 58 | main-text candidate: (a) E16 ppb per BLH doubling (3 periods; 2026 descriptive); (b) E17 Delta D under 4 analytical choices; independent axes and units | E17 (reads E16 results at `9fa6d77`) |

**Scripts:** `experiments/E16_ventilation/plot_e16.py` and `experiments/E17_stability_directional/plot_e17.py`. Both read only `results/*.csv` (and, for the combined figure, E16 results via `git show 9fa6d77`).

## 6. Visual verification
Every PDF was rasterised from the PDF itself and inspected at publication size.

**Final state for all six figures:**
- 0 clipped text items;
- all fonts embedded (DejaVu Sans family);
- 0 raster images inside the PDFs;
- widths 180 mm or 88 mm exactly.

**Corrections made during inspection:**
- misplaced panel labels (E16 Figure A);
- a missing heading row and a clipped heading (E16 Figure B);
- an overlapping scale note (E16 Figure B);
- a clipped y-label and an overlapping retained-share note (E17 Figure C).

**Grayscale distinguishability:** regimes differ by marker shape (circle, square, triangle) and before/after by line style (dashed vs solid), not by colour alone.

## 7. WBEA measurement-code verification
**Documentation (`metadata/WBEA_official_code_verification.md`, `metadata/flag_dictionary.csv`):**
- **The code legend:** the WBEA *Monthly Ambient Air Quality Monitoring Report, September 2024*, AMS 1 methane "Summary of Hour Averages" (p. 1-40), quoted verbatim in the flag dictionary: *"Z - zerospan C - Calibration M - Maintenance"*.
- **Export cross-check** (AMS 1, September 2024): 30 of 30 Z hours identical; C hours identical; M hours exported as `.`; 683 valid hours on both sides.
- **WBEA glossary** (wbea.org; independently retrieved in this audit): confirms a daily zero/span cycle whose zero data are used for baseline correction, and monthly multi-point calibration.
- **The September 2024 PDF** itself could not be re-opened in this audit environment, so the letter-to-meaning mapping rests on the archived verification.

**Established:**
- **Z** = zero/span hour (official).
- **C** = calibration (official).
- **M** = maintenance in the official reports; **not carried in the CSV export**, where such hours appear as `.`. `.` is the export's generic missing/invalid marker and is not exclusively maintenance.
- **SP** (2 hours in total) is undocumented.
- **Not established:** whether the 01-06 MST zero/span timing is deliberately scheduled, and whether the one station-month cross-check holds for every station and year.

**Outdated statements:**

| Location | Statement | Status / recommendation |
|---|---|---|
| Supplement text (Overleaf; outside the repository): Section 1.2, Fig. S2 caption, Table S1 note | describe the Z and `.` meanings as unverified | **Correct.** Suggested factual wording: "Non-numeric tokens in the WBEA hourly exports were treated as missing. WBEA monthly reports define Z as the daily zero/span check and C as calibration; maintenance hours (M in the reports) appear as '.' in the CSV export, where '.' also marks other invalidated hours. Two hours carried an undocumented 'SP' token. All such hours were excluded from valid methane data irrespective of code." |
| `experiments/E02_data_quality/REPORT.md` L27; figure footnote in `run_e02.py` L118 | "meaning of Z remains unconfirmed"; "meanings of Z and '.' not yet confirmed" | archived development record; superseded by D-66/D-67 and RB-11. Not modified (earlier outputs are preserved) |
| `publication/supplementary-assets`: `publication/supplement_audit/FIGURE_QA_REPORT.md` L23; `REPRODUCIBILITY_GAPS.md` L35 | list the code meanings as an open item | outdated; recommend a dated note marking the item resolved for Z and C (not changed in this task) |
| Printed Supplement Fig. S2 (regenerated assets) | no longer carries the footnote | no action |

**Effect on processing:** **none.** `src/build/build_dev_panel.py` converts every non-numeric token to missing (`pd.to_numeric(errors="coerce")`), keeping the raw token. All coded hours were excluded from valid methane regardless of their meaning, so no filtering decision or result depends on the corrected wording.

## 8. Repository consolidation plan (not executed)

**Ancestry:**
- `research/e16-ventilation` and `research/e17-stability-directional` both branch from `main` at `423ff7f`. Neither is behind `main`, and their merge-base with each other is also `423ff7f`.
- E16 adds 32 files under `experiments/E16_ventilation/` and modifies `tests/test_seal.py`.
- E17 adds 31 files (30 under `experiments/E17_stability_directional/`, plus `reviews/FINAL_AUDIT_E16_E17.md`) and modifies `tests/test_seal.py`.

**Simulated merges** (`git merge-tree`, no refs changed):
- **E16 into `main`:** clean.
- **E17 into (`main` + E16):** **one conflict**, in `tests/test_seal.py`, where each branch adds its own seal exemption on the same line. Resolution: keep both exemptions (E13, E16, E17), as one `or rel.startswith(...)` clause each.

**Proposed order:**
1. E16 (pull request; clean).
2. E17 (pull request; resolve `tests/test_seal.py` as above).

**Separately pending** (outside this task): E14, E15, the audit branch and the publication branches are also not on `main`. E17 depends on E15 data (A2b weights) **by commit**, and that commit is kept reachable by tag `e15-matched-pair-comparability`.

**Regression requirements after each merge:**
- the full suite (`tests/`, E12, E13, E16 and E17 tests; 60 per branch now, about 68 combined), with restored data;
- frozen-file diffs against `protocol-freeze` and `e08-confirmation` = 0 lines;
- the seal test with both exemptions.

**README and documentation after integration:**
- Add E16 and E17 to the experiment index as post-confirmation exploratory analyses, with their central results stated as in the corrected reports.
- Add their reproduction steps (data restoration; `run_e16.py regional|excursion`, `run_e17.py`, the plot scripts).
- Note the E17 dependency on E15 A2b weights (by commit).
- Update the navigation table and the Level 5 test counts.

## 9. Final regression-test status
- **E16 branch:** 60 passed (core, E12, E13, E16 tests).
- **E17 branch:** 60 passed (core, E12, E13, E17 tests).
- **Both:** run with the restored, checksum-verified data.

## 10. GitHub
See the final commit list in the response accompanying this audit. E16 is verified at `6012371397870b5510679aea211e5694ed56baa5`.
