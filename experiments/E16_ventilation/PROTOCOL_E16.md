# E16 protocol: ventilation-conditioned methane variability

**Status:** EXPLORATORY post-confirmation extension.
- Committed **before any new methane association was estimated**. Only predictor diagnostics and methane-validity masks were examined (`e16_predictor_diagnostics.py`, `results/`).
- It does not modify E08, the registered H1-H3 decisions, any earlier experiment output, or the frozen tags.

## 1. Prior exposure (stated before analysis)
BLH-methane associations have already been examined:
- **E04:** the -log(BLH) stability proxy, development.
- **E08 descriptive:** the same proxy, 2026.
- **E03:** excursion rate by BLH quintile.
- **E10:** BLH at episode onset.

E16 is therefore **not outcome-blind for BLH**. Its 2026 results are descriptive and are **not independent confirmation**.

## 2. Data (restored and verified)
**Verification:** all inputs were restored from the original archives and verified against `manifests/archives_sha256.csv`, `manifests/station_exports_2021_2026_manifest.csv` (15/15), `manifests/dev_panel_SHA256SUMS.txt` (12/12), `manifests/external_derived_SHA256SUMS.txt` (2/2), and the sealed 2026 panel against `confirmation_2026/SHA256SUMS.txt` (12/12).

**Variables:**
- **Response Y:** the frozen H1 regional methane response, the median of core-station anomalies (centred on 2021-2023 station medians), requiring at least 5 valid core stations. Development uses 7 core stations; 2026 uses 6 (AMS 2 excluded under the registered coverage rule).
- **Stability S:** AMS 5 T90 - T20, standardised on 2021-2023 (mean 0.0428 C, SD 1.1921 C, from `results/diagnostics_meta.json`).
- **U:** AMS 5 composite wind speed (m/s). **All valid AMS 5 wind hours are 20 m measurements**: AMS 5 has no 10 m sensor, and valid 20 m hours are 98.76% of all development hours.
- **BLH:** ERA5 boundary-layer height (m) at the AMS 5 cell (57.0 N, 111.5 W), with hour-ending averaging as in `build_external.py`.
- **Secondary U10:** ERA5 10 m wind speed at the same cell, sqrt(u10^2 + v10^2).

**Common support:** H1 support (Y, S, U valid) equals the E16 support (BLH and U10 are complete and positive over it):

| Window | Hours | Support |
|---|---|---|
| Development 2021-01-01 to 2025-12-02 (primary) | 43,104 | **40,334** (reproduces E04 primary n) |
| Jan-Sep 2021-2025 pooled | 32,784 | **30,893** |
| Jan-Sep 2026 (descriptive only) | 6,552 | **4,472** (reproduces registered E08 n) |

## 3. Definitions
- **Physical ventilation index:** VI = U x BLH (m^2/s), described as a **20 m tower-wind ventilation proxy**, not a conventional 10 m index.
- **Statistical proxy:** VI* = (U + 0.5 m/s) x BLH. The 0.5 m/s offset is the H1 statistical convention for calm hours, not a physical correction.
- **Dimensionless logarithms:**
  - lu = log((U + 0.5 m/s) / (1 m/s));
  - lb = log(BLH / 1 m);
  - lvs = lu + lb = log(VI* / (1 m^2/s)).
- **Centring:** for the principal comparisons, lu, lb and lvs are centred on their development 2021-2023 reference means and **not scaled**. S keeps its reference standardisation.
- **Secondary 10 m proxy:** lu10 = log((U10 + 0.5 m/s) / (1 m/s)); VI10 = U10 x BLH.

## 4. Models (identical support, identical year x month x hour cells absorbed by `e08.fe_coefs`)

| Model | Predictors |
|---|---|
| M1 | S, lu (the frozen H1 specification) |
| M2 | lvs |
| M3 | S, lvs |
| M4 | S, lu, lb |

**Nesting:**
- M3 is M4 with beta_lu = beta_lb (the unscaled log coefficients are equal).
- M2 is M3 with beta_S = 0.
- M1 is M4 with beta_lb = 0.

**Standardised equivalents:** reported separately as beta x SD(predictor after cell absorption, on the same support). If standardised coefficients are compared, the M3 restriction is beta_lu* / SD(lu) = beta_lb* / SD(lb), **not** equality of standardised coefficients.

**Partial R^2:** computed on the cell-absorbed response and predictors (Frisch-Waugh-Lovell), on identical rows. partial R^2(B | A) = (RSS_A - RSS_A+B) / RSS_A.

## 5. Contrasts
- **Primary (development 2021-2025):** beta_lb in M4, i.e. whether BLH adds adjusted explanatory information beyond S and lu. Report:
  - beta_lb, also as ppm per doubling of BLH (beta_lb x ln 2);
  - its 95% interval;
  - partial R^2(lb | S, lu) = M4 vs M1.
- **Secondary:**
  1. delta = beta_lu - beta_lb in M4, with its 95% interval: is the single ventilation term (M3) restrictive?
  2. The change in beta_S between M1 and M4 (paired difference, 95% interval).
  3. beta_S in M3 and partial R^2(S | lvs) = M3 vs M2: does stability add information beyond ventilation?
- **Descriptive:** the same quantities for the pooled Jan-Sep 2021-2025 windows and for Jan-Sep 2026. The 2026 values are **not** confirmation.
- **Sensitivity:** M4 with lu10 in place of lu (ERA5 10 m wind); primary contrast only.
- **Interpretation:** a 95% interval excluding 0 is described as "adjusted association in this exploratory analysis". No causal, dispersion, transport or emission interpretation.

## 6. Uncertainty
- **Bootstrap:** joint 14-day block bootstrap (`e08.block_ids`), **2,000 replicates**, seed = `project.seed` + 16.
- **Paired draws:** the same resampled blocks are used for all four models (and the 10 m sensitivity) in each replicate, so all differences are paired.
- **Absorption:** cell effects are re-absorbed in every replicate.
- **Intervals:** 95% percentile intervals.
- **Non-estimable replicates:** a replicate in which any model's absorbed design is rank-deficient, or any coefficient is non-finite, is recorded as non-estimable and excluded for all models. Its count is reported. If more than 1% are non-estimable, that is flagged as a limitation; no replicate is redrawn.
- **Block-length sensitivity (primary contrast only):** 7-day and 30-day blocks, 2,000 replicates each.

## 7. Collinearity (pre-analysis diagnostics)
After cell absorption, the variance inflation factors in development are:
- M1: 1.03 / 1.03;
- M3: 1.15 / 1.15;
- M4: 1.21 (S), 1.44 (lu), 1.69 (lb);
- M4 with 10 m wind: maximum 1.93.

2026 values are similar. A VIF above 5 is a caution only. **Absorbed correlations:** S ~ lb = -0.41, lu ~ lb = +0.55, lu ~ lu10 = +0.73 (development).

## 8. Station-level excursion analysis (secondary, exploratory)
- **Outcome:** each station's existing P95 exceedance indicator, with thresholds from 2021-2023 (as in E03).
- **Model:** a linear probability model comparing the M1 and M4 predictor sets: S (AMS 5 tower), log((U_s + 0.5)/1) from the station's own composite wind, and log(BLH_s / 1) at the station's nearest ERA5 cell.
- **Fixed effects:** station x year x month x hour cells. Only rows in cells with at least 2 observations contribute.
- **Stations:** the 12 usable stations in development; 11 in 2026 (AMS 2 excluded), descriptive.
- **Uncertainty:** the joint 14-day block bootstrap with the same blocks across all stations, 1,000 replicates.
- **Reported:** coefficients in percentage points (x 100), partial R^2 (M4 vs M1), support counts, and the share of fitted values outside [0, 1]. Station-hour support is computed and reported at run time.
- **Scope:** no classification or predictive study.

## 9. Not in scope
Predictive benchmarking, machine-learning models, model selection beyond M1-M4, new data downloads, and any change to E08 or earlier outputs.

## 10. Reporting
All results are reported, whether positive, negative or inconclusive, including non-estimable replicate counts and any deviation (in `DEVIATIONS.md`).

**Physical framing:** VI and VI* are proxies for atmospheric ventilation or potential dilution. They are not measured dispersion rates, transport pathways or emission rates.
