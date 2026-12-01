# E16: Ventilation-conditioned methane variability. Results (corrected report)

**Classification:** EXPLORATORY post-confirmation extension. **Not outcome-blind for BLH:** BLH-methane associations were examined previously in E03, E04, E08 (descriptive) and E10.
- **Protocol:** `PROTOCOL_E16.md` at `2170f868de833b056f7cc03bab0e3cfc3b2778f4`, unchanged.
- **Results:** commit `9fa6d77a5b1612225617e119bf03d9ac31dfcd95`. This report revises wording only; no numerical result changed.
- **2026 results** are descriptive temporal comparisons, **not** independent confirmation.

## Definitions used throughout
- **Within-cell R^2:** 1 - RSS / TSS, where both are computed **after absorbing the year x month x hour cells**. It is the share of the variation *remaining within cells* that the predictors explain. It is **not** the total variance of the methane anomaly explained by the full model (cell effects plus predictors); total R^2 was not part of the protocol and is not reported.
- **Partial R^2 (B | A):** (RSS_A - RSS_A+B) / RSS_A on identical rows: the share of model A's within-cell residual variation additionally explained by B. It is an incremental quantity, not a share of total variance.
- **Two standardisations, which must not be confused:**
  1. **Reference-period standardisation:** the tower-stability predictor S is divided by its 2021-2023 SD (1.192 deg C). Its coefficient is therefore *ppm per reference-period SD of T90 - T20*. The log predictors are not scaled (*ppm per unit natural log*).
  2. **Within-cell standardised equivalents** ("Standardised" column): coefficient x SD of the cell-absorbed predictor on the same support (ppm per within-cell SD). For S, one within-cell SD is 0.78 reference SDs.

## 1. Executive summary
- **Primary contrast (development 2021-2025).** With tower stability and log wind speed in the model, the log-BLH coefficient in M4 is **-0.0292** ppm per unit log BLH (95% block-bootstrap CI -0.0337 to -0.0244). A doubling of ERA5 BLH is associated with a **-20.3 ppb** adjusted difference in the regional methane anomaly (-23.4 to -16.9 ppb).
- **Explanatory increment.** Adding log BLH explains **3.77%** of M1's within-cell residual variation (partial R^2; 2.80-4.74%). Within-cell R^2 increases from 0.2355 to 0.2644, and the residual SD from 94.0 to 92.2 ppb.
- **Statistical evidence vs magnitude.** The interval for the BLH coefficient excludes zero in every period and sensitivity, but the contribution is modest. The doubling effect is about one-fifth of the residual SD, and BLH explains a small share of within-cell variation.
- **Consistency:** Jan-Sep 2021-2025 -20.2 ppb; Jan-Sep 2026 -21.8 ppb (descriptive); also with 7- and 30-day blocks and with ERA5 10 m wind.
- **Stability coefficient.** It is 21% smaller in M4 than in M1 (0.04752 to 0.03766 ppm per reference SD) and remains positive. This reflects shared variation between stability and BLH within cells; **it is not an estimate of mediation** and carries no causal interpretation. In M3, stability explains 8.0% of the within-cell residual variation left by log VI* (partial R^2).
- **M3 vs M4.** The fit difference is small: partial R^2 (M4 vs M3) = 0.096% in development. The equality restriction (beta_lu = beta_lb) is rejected in development (difference -0.0106; -0.0181 to -0.0030) and in 2026, but not in the pooled Jan-Sep windows (-0.0170 to 0.0004). **A small fit difference, or a failure to reject, does not establish that M3 and M4 are equivalent.** M2 (log VI* alone) has lower within-cell R^2 than M1 (0.1996 vs 0.2355).
- **Station-level excursions (secondary).** A doubling of station BLH is associated with a -1.43 percentage-point difference in excursion probability (-1.74 to -1.11), with partial R^2 0.40%. **27.6% of the fitted probabilities are negative** (not clipped). The linear probability model is a poor approximation for this rare outcome, so these results are indicative only.

## 2. Data integrity
The original archives were restored and checksum-verified (development panel 12/12; sealed 2026 panel 12/12; ERA5; derived files 2/2). In the final audit, E16's ERA5 extraction was confirmed identical (difference 0) to the archived builder output for all 12 stations.

## 3. Tests and verification
- **Pre-run tests:** 8/8 E16 tests plus 3/3 seal tests passed, including reproduction of the E04 coefficient (0.04752) and exact support counts.
- **Final audit:**
  - The full-sample M4 coefficients and the RSS of M1-M4 reproduce the archived values to machine precision (largest difference 8 x 10^-17).
  - The LPM fitted-value reconstruction (cell mean of the outcome + within-cell X b) equals an explicit fixed-effect dummy regression (maximum difference 7 x 10^-15).
  - The contrast-function guard (DEVIATIONS D4) did not remove any contrast: all 12 contrasts are present for each period.

## 4. Regional model fit

| Period | Model | n | Cells | Singleton cells | RSS (ppm^2) | Within-cell R^2 | Residual SD (ppm) | Replicates used | Non-estimable |
|---|---|---|---|---|---|---|---|---|---|
| Development 2021-2025 | M1 | 40,334 | 1439 | 22 | 343.442 | 0.2355 | 0.09397 | 2000/2000 | 0 |
| Development 2021-2025 | M2 | 40,334 | 1439 | 22 | 359.605 | 0.1996 | 0.09615 | 2000/2000 | 0 |
| Development 2021-2025 | M3 | 40,334 | 1439 | 22 | 330.810 | 0.2637 | 0.09223 | 2000/2000 | 0 |
| Development 2021-2025 | M4 | 40,334 | 1439 | 22 | 330.492 | 0.2644 | 0.09218 | 2000/2000 | 0 |
| Jan-Sep 2021-2025 pooled | M1 | 30,893 | 1085 | 5 | 258.101 | 0.2202 | 0.09306 | 2000/2000 | 0 |
| Jan-Sep 2021-2025 pooled | M2 | 30,893 | 1085 | 5 | 267.816 | 0.1909 | 0.09479 | 2000/2000 | 0 |
| Jan-Sep 2021-2025 pooled | M3 | 30,893 | 1085 | 5 | 248.349 | 0.2497 | 0.09128 | 2000/2000 | 0 |
| Jan-Sep 2021-2025 pooled | M4 | 30,893 | 1085 | 5 | 248.184 | 0.2502 | 0.09125 | 2000/2000 | 0 |
| Jan-Sep 2026 (descriptive) | M1 | 4,472 | 217 | 1 | 44.665 | 0.2662 | 0.10248 | 2000/2000 | 0 |
| Jan-Sep 2026 (descriptive) | M2 | 4,472 | 217 | 1 | 47.056 | 0.2269 | 0.10517 | 2000/2000 | 0 |
| Jan-Sep 2026 (descriptive) | M3 | 4,472 | 217 | 1 | 43.216 | 0.2900 | 0.10080 | 2000/2000 | 0 |
| Jan-Sep 2026 (descriptive) | M4 | 4,472 | 217 | 1 | 43.032 | 0.2930 | 0.10060 | 2000/2000 | 0 |

**Coefficients.** Bootstrap SE = SD of 2,000 block-bootstrap replicates. Naive i.i.d. SEs are for comparison only. "Standardised" = within-cell standardised equivalent (see Definitions).

| Period | Model | Term | Coefficient (ppm) | Bootstrap SE | 95% block-bootstrap CI | Naive i.i.d. SE | Standardised (ppm per within-cell SD) |
|---|---|---|---|---|---|---|---|
| Development 2021-2025 | M1 | Sz | 0.04752 | 0.00285 | 0.04105 to 0.05217 | 0.00061 | 0.03706 |
| Development 2021-2025 | M1 | lu | -0.06503 | 0.00407 | -0.07296 to -0.05701 | 0.00104 | -0.02971 |
| Development 2021-2025 | M2 | lvs | -0.04227 | 0.00192 | -0.04550 to -0.03805 | 0.00043 | -0.04715 |
| Development 2021-2025 | M3 | Sz | 0.03677 | 0.00293 | 0.03016 to 0.04143 | 0.00063 | 0.02868 |
| Development 2021-2025 | M3 | lvs | -0.03293 | 0.00193 | -0.03652 to -0.02894 | 0.00044 | -0.03673 |
| Development 2021-2025 | M4 | Sz | 0.03766 | 0.00296 | 0.03099 to 0.04246 | 0.00065 | 0.02937 |
| Development 2021-2025 | M4 | lu | -0.03980 | 0.00304 | -0.04588 to -0.03399 | 0.00121 | -0.01818 |
| Development 2021-2025 | M4 | lb | -0.02924 | 0.00237 | -0.03374 to -0.02439 | 0.00075 | -0.02330 |
| Jan-Sep 2021-2025 pooled | M1 | Sz | 0.04691 | 0.00346 | 0.03916 to 0.05263 | 0.00072 | 0.03512 |
| Jan-Sep 2021-2025 pooled | M1 | lu | -0.06172 | 0.00458 | -0.07036 to -0.05263 | 0.00117 | -0.02836 |
| Jan-Sep 2021-2025 pooled | M2 | lvs | -0.04088 | 0.00228 | -0.04494 to -0.03600 | 0.00049 | -0.04522 |
| Jan-Sep 2021-2025 pooled | M3 | Sz | 0.03594 | 0.00334 | 0.02828 to 0.04136 | 0.00074 | 0.02691 |
| Jan-Sep 2021-2025 pooled | M3 | lvs | -0.03213 | 0.00217 | -0.03628 to -0.02778 | 0.00050 | -0.03553 |
| Jan-Sep 2021-2025 pooled | M4 | Sz | 0.03669 | 0.00340 | 0.02891 to 0.04233 | 0.00076 | 0.02747 |
| Jan-Sep 2021-2025 pooled | M4 | lu | -0.03765 | 0.00352 | -0.04463 to -0.03076 | 0.00134 | -0.01730 |
| Jan-Sep 2021-2025 pooled | M4 | lb | -0.02912 | 0.00277 | -0.03444 to -0.02349 | 0.00084 | -0.02300 |
| Jan-Sep 2026 (descriptive) | M1 | Sz | 0.05204 | 0.00762 | 0.03906 to 0.06845 | 0.00193 | 0.04186 |
| Jan-Sep 2026 (descriptive) | M1 | lu | -0.07905 | 0.01060 | -0.09798 to -0.05711 | 0.00333 | -0.03688 |
| Jan-Sep 2026 (descriptive) | M2 | lvs | -0.05064 | 0.00466 | -0.05989 to -0.04148 | 0.00143 | -0.05557 |
| Jan-Sep 2026 (descriptive) | M3 | Sz | 0.03928 | 0.00776 | 0.02558 to 0.05605 | 0.00202 | 0.03160 |
| Jan-Sep 2026 (descriptive) | M3 | lvs | -0.03987 | 0.00403 | -0.04752 to -0.03180 | 0.00148 | -0.04376 |
| Jan-Sep 2026 (descriptive) | M4 | Sz | 0.04136 | 0.00756 | 0.02828 to 0.05778 | 0.00207 | 0.03327 |
| Jan-Sep 2026 (descriptive) | M4 | lu | -0.05476 | 0.00858 | -0.07019 to -0.03629 | 0.00379 | -0.02555 |
| Jan-Sep 2026 (descriptive) | M4 | lb | -0.03141 | 0.00448 | -0.04097 to -0.02373 | 0.00247 | -0.02449 |

## 5. Primary contrast (M4 vs M1)

| Period | Quantity | Estimate | 95% CI | Unit |
|---|---|---|---|---|
| Development 2021-2025 | beta_lb (M4) | -0.02924 | -0.03374 to -0.02439 | ppm per unit log BLH |
| Development 2021-2025 | BLH doubling effect (M4) | -0.02027 | -0.02338 to -0.01691 | ppm |
| Development 2021-2025 | BLH doubling effect (M4), ppb | -20.26516 | -23.38369 to -16.90930 | ppb |
| Development 2021-2025 | partial R2 (lb | S, lu): M4 vs M1 | 0.03770 | 0.02799 to 0.04742 | fraction |
| Development 2021-2025 | increment in within-cell R2: M4 - M1 | 0.02882 | — | fraction |
| Development 2021-2025 | RSS change M1 -> M4 (absolute) | -12.94925 | -16.60498 to -8.73167 | ppm^2 |
| Development 2021-2025 | RSS change M1 -> M4 (relative) | -0.03770 | -0.04742 to -0.02799 | fraction |
| Jan-Sep 2021-2025 pooled | beta_lb (M4) | -0.02912 | -0.03444 to -0.02349 | ppm per unit log BLH |
| Jan-Sep 2021-2025 pooled | BLH doubling effect (M4) | -0.02018 | -0.02387 to -0.01628 | ppm |
| Jan-Sep 2021-2025 pooled | BLH doubling effect (M4), ppb | -20.18148 | -23.87009 to -16.28337 | ppb |
| Jan-Sep 2021-2025 pooled | partial R2 (lb | S, lu): M4 vs M1 | 0.03842 | 0.02775 to 0.04976 | fraction |
| Jan-Sep 2021-2025 pooled | increment in within-cell R2: M4 - M1 | 0.02996 | — | fraction |
| Jan-Sep 2021-2025 pooled | RSS change M1 -> M4 (absolute) | -9.91700 | -13.40970 to -6.26584 | ppm^2 |
| Jan-Sep 2021-2025 pooled | RSS change M1 -> M4 (relative) | -0.03842 | -0.04976 to -0.02775 | fraction |
| Jan-Sep 2026 (descriptive) | beta_lb (M4) | -0.03141 | -0.04097 to -0.02373 | ppm per unit log BLH |
| Jan-Sep 2026 (descriptive) | BLH doubling effect (M4) | -0.02177 | -0.02840 to -0.01645 | ppm |
| Jan-Sep 2026 (descriptive) | BLH doubling effect (M4), ppb | -21.77171 | -28.39839 to -16.44799 | ppb |
| Jan-Sep 2026 (descriptive) | partial R2 (lb | S, lu): M4 vs M1 | 0.03656 | 0.02242 to 0.05406 | fraction |
| Jan-Sep 2026 (descriptive) | increment in within-cell R2: M4 - M1 | 0.02683 | — | fraction |
| Jan-Sep 2026 (descriptive) | RSS change M1 -> M4 (absolute) | -1.63306 | -2.83208 to -0.76556 | ppm^2 |
| Jan-Sep 2026 (descriptive) | RSS change M1 -> M4 (relative) | -0.03656 | -0.05406 to -0.02242 | fraction |

## 6. Secondary contrasts

| Period | Quantity | Estimate | 95% CI | Unit |
|---|---|---|---|---|
| Development 2021-2025 | delta = beta_lu - beta_lb (M4) | -0.01056 | -0.01808 to -0.00304 | ppm per unit log |
| Development 2021-2025 | partial R2 (M4 vs M3) | 0.00096 | 0.00009 to 0.00285 | fraction |
| Development 2021-2025 | beta_S change (M4 - M1) | -0.00986 | -0.01153 to -0.00823 | ppm per reference SD |
| Development 2021-2025 | beta_S (M3) | 0.03677 | 0.03016 to 0.04143 | ppm per reference SD |
| Development 2021-2025 | partial R2 (S | lvs): M3 vs M2 | 0.08007 | 0.05443 to 0.09953 | fraction |
| Jan-Sep 2021-2025 pooled | delta = beta_lu - beta_lb (M4) | -0.00853 | -0.01703 to 0.00038 | ppm per unit log |
| Jan-Sep 2021-2025 pooled | partial R2 (M4 vs M3) | 0.00066 | 0.00001 to 0.00274 | fraction |
| Jan-Sep 2021-2025 pooled | beta_S change (M4 - M1) | -0.01022 | -0.01229 to -0.00832 | ppm per reference SD |
| Jan-Sep 2021-2025 pooled | beta_S (M3) | 0.03594 | 0.02828 to 0.04136 | ppm per reference SD |
| Jan-Sep 2021-2025 pooled | partial R2 (S | lvs): M3 vs M2 | 0.07269 | 0.04722 to 0.09060 | fraction |
| Jan-Sep 2026 (descriptive) | delta = beta_lu - beta_lb (M4) | -0.02335 | -0.04111 to -0.00336 | ppm per unit log |
| Jan-Sep 2026 (descriptive) | partial R2 (M4 vs M3) | 0.00427 | 0.00011 to 0.01327 | fraction |
| Jan-Sep 2026 (descriptive) | beta_S change (M4 - M1) | -0.01068 | -0.01532 to -0.00739 | ppm per reference SD |
| Jan-Sep 2026 (descriptive) | beta_S (M3) | 0.03928 | 0.02558 to 0.05605 | ppm per reference SD |
| Jan-Sep 2026 (descriptive) | partial R2 (S | lvs): M3 vs M2 | 0.08162 | 0.04332 to 0.14238 | fraction |

**Nested-model consistency** (RSS ordering; 0 violations in full fits and all 6,000 replicates):

| Period | full_sample_ok | full_M4_le_M3 | full_M3_le_M2 | boot_violations_M4_gt_M1 | boot_violations_M4_gt_M3 | boot_violations_M3_gt_M2 |
|---|---|---|---|---|---|---|
| Development 2021-2025 | True | True | True | 0 | 0 | 0 |
| Jan-Sep 2021-2025 pooled | True | True | True | 0 | 0 | 0 |
| Jan-Sep 2026 (descriptive) | True | True | True | 0 | 0 | 0 |

## 7. Block-length sensitivity (development, primary contrast)

| Block length (days) | beta_lb (M4) | BLH doubling (ppb) | Partial R^2 (M4 vs M1) | Non-estimable |
|---|---|---|---|---|
| 14 (primary) | -0.02924 (-0.03374 to -0.02439) | -20.26516 (-23.38369 to -16.90930) | 0.03770 (0.02799 to 0.04742) | 0 |
| 7 | -0.02924 (-0.03306 to -0.02478) | -20.26516 (-22.91631 to -17.17341) | 0.03770 (0.02871 to 0.04600) | 0 |
| 30 | -0.02924 (-0.03440 to -0.02423) | -20.26516 (-23.84478 to -16.79783) | 0.03770 (0.02798 to 0.04918) | 0 |

## 8. ERA5 10 m wind sensitivity

| Period | Quantity (M4 with ERA5 10 m wind vs M1 with ERA5 10 m wind) | Estimate | 95% CI |
|---|---|---|---|
| Development 2021-2025 | beta_lb (M4) | -0.02930 | -0.03406 to -0.02474 |
| Development 2021-2025 | BLH doubling effect (M4), ppb | -20.31107 | -23.61024 to -17.14689 |
| Development 2021-2025 | partial R2 (lb | S, lu): M4 vs M1 | 0.03296 | 0.02513 to 0.04220 |
| Jan-Sep 2021-2025 pooled | beta_lb (M4) | -0.02889 | -0.03429 to -0.02371 |
| Jan-Sep 2021-2025 pooled | BLH doubling effect (M4), ppb | -20.02686 | -23.76741 to -16.43699 |
| Jan-Sep 2021-2025 pooled | partial R2 (lb | S, lu): M4 vs M1 | 0.03357 | 0.02487 to 0.04387 |
| Jan-Sep 2026 (descriptive) | beta_lb (M4) | -0.03437 | -0.04310 to -0.02728 |
| Jan-Sep 2026 (descriptive) | BLH doubling effect (M4), ppb | -23.82527 | -29.87364 to -18.90653 |
| Jan-Sep 2026 (descriptive) | partial R2 (lb | S, lu): M4 vs M1 | 0.03666 | 0.02333 to 0.05394 |

| Period | Model | Term | Coefficient | 95% CI |
|---|---|---|---|---|
| Development 2021-2025 | M1_10m | Sz | 0.05198 | 0.04537 to 0.05684 |
| Development 2021-2025 | M1_10m | lu10 | -0.07473 | -0.08438 to -0.06437 |
| Development 2021-2025 | M4_10m | Sz | 0.04049 | 0.03358 to 0.04540 |
| Development 2021-2025 | M4_10m | lu10 | -0.04066 | -0.04688 to -0.03315 |
| Development 2021-2025 | M4_10m | lb | -0.02930 | -0.03406 to -0.02474 |
| Jan-Sep 2021-2025 pooled | M1_10m | Sz | 0.05097 | 0.04294 to 0.05711 |
| Jan-Sep 2021-2025 pooled | M1_10m | lu10 | -0.07038 | -0.08061 to -0.05903 |
| Jan-Sep 2021-2025 pooled | M4_10m | Sz | 0.03938 | 0.03132 to 0.04525 |
| Jan-Sep 2021-2025 pooled | M4_10m | lu10 | -0.03892 | -0.04548 to -0.03111 |
| Jan-Sep 2021-2025 pooled | M4_10m | lb | -0.02889 | -0.03429 to -0.02371 |
| Jan-Sep 2026 (descriptive) | M1_10m | Sz | 0.05730 | 0.04395 to 0.07400 |
| Jan-Sep 2026 (descriptive) | M1_10m | lu10 | -0.07850 | -0.10252 to -0.05347 |
| Jan-Sep 2026 (descriptive) | M4_10m | Sz | 0.04411 | 0.03012 to 0.06131 |
| Jan-Sep 2026 (descriptive) | M4_10m | lu10 | -0.04320 | -0.06029 to -0.02398 |
| Jan-Sep 2026 (descriptive) | M4_10m | lb | -0.03437 | -0.04310 to -0.02728 |

The stability coefficient depends on which wind measurement is adjusted for (20 m tower vs ERA5 10 m). The BLH association is essentially unchanged.

## 9. Station-level excursion LPM (secondary)

| Period | Model | Station-hours | Stations | Excursions | Excursion rate (%) | Cells | Singleton cells | Within-cell R^2 | Fitted < 0 (%) | Fitted > 1 (%) | Non-estimable (of 1,000) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Development 2021-2025 | M1 | 471,519 | 12 | 24,027 | 5.10 | 17268 | 264 | 0.03408 | 27.2 | 0.00 | 0 |
| Development 2021-2025 | M4 | 471,519 | 12 | 24,027 | 5.10 | 17268 | 264 | 0.03794 | 27.6 | 0.00 | 0 |
| Jan-Sep 2026 (descriptive) | M1 | 58,296 | 11 | 6,391 | 10.96 | 2364 | 12 | 0.04233 | 24.6 | 0.56 | 0 |
| Jan-Sep 2026 (descriptive) | M4 | 58,296 | 11 | 6,391 | 10.96 | 2364 | 12 | 0.04987 | 24.7 | 0.68 | 0 |

| Period | Model | Term | Estimate (pp; partial R^2 as fraction) | 95% CI |
|---|---|---|---|---|
| Development 2021-2025 | M1 | Sz | 2.7359 | 2.0444 to 3.1667 |
| Development 2021-2025 | M1 | lu | -6.0325 | -7.1085 to -5.0460 |
| Development 2021-2025 | M4 | Sz | 2.0813 | 1.3658 to 2.5704 |
| Development 2021-2025 | M4 | lu | -4.3379 | -5.2034 to -3.5413 |
| Development 2021-2025 | M4 | lb | -2.0669 | -2.5061 to -1.5971 |
| Development 2021-2025 | M4 | BLH doubling (pp) | -1.4327 | -1.7371 to -1.1071 |
| Development 2021-2025 | M4 vs M1 | partial R2 (lb | S, lu) | 0.0040 | 0.0024 to 0.0056 |
| Development 2021-2025 | M4 vs M1 | increment in within-cell R2 | 0.0039 | — |
| Jan-Sep 2026 (descriptive) | M1 | Sz | 3.4122 | 2.0432 to 5.1380 |
| Jan-Sep 2026 (descriptive) | M1 | lu | -7.9243 | -10.3426 to -5.4266 |
| Jan-Sep 2026 (descriptive) | M4 | Sz | 2.3240 | 1.1685 to 3.8216 |
| Jan-Sep 2026 (descriptive) | M4 | lu | -5.1831 | -6.8538 to -3.5223 |
| Jan-Sep 2026 (descriptive) | M4 | lb | -3.5449 | -4.9379 to -2.2502 |
| Jan-Sep 2026 (descriptive) | M4 | BLH doubling (pp) | -2.4571 | -3.4227 to -1.5597 |
| Jan-Sep 2026 (descriptive) | M4 vs M1 | partial R2 (lb | S, lu) | 0.0079 | 0.0034 to 0.0142 |
| Jan-Sep 2026 (descriptive) | M4 vs M1 | increment in within-cell R2 | 0.0075 | — |

**Limitations:** a rare outcome; a large share of out-of-range fitted values; small incremental R^2; shared ERA5 cells; and a 2026 excursion rate that reflects 2021-2023 thresholds. Not used for any claim.

## 10. Interpretation and limitations
- **What is shown:** within the same year, month and hour, deeper ERA5 boundary layers coincide with lower regional methane anomalies after adjustment for tower stability and wind speed. This is consistent with, but does not demonstrate, greater vertical dilution.
- **What the quantities are:** BLH is a 0.25 deg reanalysis diagnostic, and the ventilation quantities are proxies. Neither is a measurement of dispersion, transport or emissions.
- **Scope:** all associations are adjusted statistical associations, not causal decompositions. The analysis is exploratory, and its 2026 results are descriptive.

## 11. Figures
- `figures/e16_meteorological_associations` (180 x 60 mm): (a) M4 within-cell standardised coefficients (ppb per within-cell SD; CIs = archived coefficient CIs x the archived within-cell SD); (b) within-cell R^2 of M1-M4, with the log-BLH increment marked.
- `figures/e16_blh_association_robustness` (88 x 64 mm): methane difference per doubling of BLH (ppb, 95% CI) for development, Jan-Sep 2021-2025, Jan-Sep 2026 (descriptive), ERA5 10 m wind, and 7- and 30-day blocks.

Each figure is available as PDF (vector, embedded fonts), SVG and 600 dpi PNG, generated by `plot_e16.py` from `results/*.csv`.
