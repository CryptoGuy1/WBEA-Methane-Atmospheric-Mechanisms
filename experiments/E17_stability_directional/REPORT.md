# E17: Stability-dependent wind-conditioned methane directional contrast. Results (corrected report)

**Classification:** EXPLORATORY post-confirmation robustness and heterogeneity analysis. **Not outcome-blind:** the E05 stratified estimates were known beforehand.
- **Protocol:** `PROTOCOL_E17.md` at `d3f98df6ef534c8093d94d28881d11d05168d37c`, unchanged.
- **Results:** commit `d2ff887242fffc03f5124940230754b56785f614`. The later commits add only the report, refined figures and this corrected wording; no numerical result changed.
- **Untouched:** E08, H1-H3 decisions, frozen tags, E16 and earlier outputs.

## 1. Central conclusion
**The apparent stability-dependent gradient in wind-conditioned directional dependence is sensitive to estimator construction and meteorological observation support. It is not statistically distinguishable from zero under the primary fixed-weight specification.**

**Primary result** (development 2021-2025; 19 common pairs; fixed pair and lag weights):
- D_unstable = 0.169 (95% CI 0.121 to 0.241); D_neutral = 0.153 (0.125 to 0.184); D_stable = 0.130 (0.071 to 0.185).
- **Delta D = D_unstable - D_stable = 0.038 (95% CI -0.037 to 0.128).**

**What this does and does not show.** The interval includes zero and also includes sizeable positive values, so the result is **inconclusive**. It is not evidence that stability has no influence on directional dependence, and it is not evidence of equivalence between regimes.

The share of bootstrap replicates with Delta D > 0 (86%) is a descriptive feature of the resampling distribution. It is not a posterior probability or a calibrated p-value.

## 2. Sensitivity to estimator construction
- **Regime-specific lag weights** (the E05 construction) define a **different estimand**. The transit-kernel weights are re-estimated within each regime, so the stable-regime statistic weights longer lags more heavily. This estimand gives Delta D = 0.085 (0.005 to 0.179), the only configuration whose interval excludes zero.
- **The fixed-lag-weight estimand** (primary) holds the kernel constant, so its contrast reflects changes in lagged correlation asymmetry only.
- **Why the two differ:** they answer different questions. Neither is "the correct" stability effect.
- **Other estimand or population changes:** equal pair weights 0.072 (-0.007 to 0.165); the original network (25 eligible of 27 candidate pairs) 0.047 (-0.010 to 0.110).
- **Uncertainty-method changes:** 7- and 30-day blocks leave the estimate unchanged and change the interval only slightly.

## 3. Sensitivity to meteorological observation support
- **B (15 pairs, all hours):** Delta D = 0.029 (-0.042 to 0.118).
- **C (the same 15 pairs, restricted to transition hours and overlapping projected wind speeds):** Delta D = -0.017 (-0.078 to 0.059).

**What the restriction does.** It **changes the analysed population**: it retains 31% of unstable and 43% of stable pair-hours, restricted to particular hours and wind speeds.
- **Overlap improves** for hour of day (0.47 to 0.58), projected wind speed (0.60 to 0.79) and transit time (0.79 to 0.88).
- **Overlap worsens** for month (0.69 to 0.62) and slightly for alignment (0.97 to 0.93).
- **No balance:** it does **not** remove meteorological confounding or achieve balance.

The change from B to C therefore cannot be quantitatively attributed to wind speed or time of day. It shows only that the contrast estimate depends on which meteorological conditions are compared.

## 4. Pair-level results
13 of 19 pairs have positive point estimates; 5 have unadjusted 95% intervals above zero and 0 below. Delta D is weaker for more separated pairs (r = -0.31).

Pair-level intervals are **unadjusted for multiplicity**, and the pairs are **not independent**: they share stations, meteorology and regional influences. Pair-level results are descriptive and do not count as independent replications.

## 5. Data integrity and protocol compliance
- **Data:** the development panel re-verified 12/12 against its manifest.
- **Seal:** the E17 seal exemption is a single path-prefix exception in `tests/test_seal.py`; the E08 seal guards in `src/wbea/io.py` are unchanged versus `protocol-freeze`.
- **Protocol:** unchanged; no analytical deviations (`DEVIATIONS.md`).
- **Final audit:** the full-sample primary regime statistics reproduce the archived values to machine precision (largest difference 8 x 10^-17), and the branch tests pass (11/11).

## 6. Implementation tests (pre-run, all passed)
- Frozen H2 parity for all 21 pairs (< 1e-12).
- Reproduction of the E05 stratified values under E05's configuration (< 5e-5).
- Cut points and receptor-hour classification.
- The common family, with identical two-direction complete-case support.
- Fixed and renormalised weights.
- Lag and first-difference integrity under block resampling.
- The paired contrast; non-estimability handling; determinism; frozen-record integrity.

## 7. All configurations: regime statistics

| Configuration | Regime | D | Bootstrap SE | 95% CI | Pairs | Block (d) | Replicates used | Non-estimable |
|---|---|---|---|---|---|---|---|---|
| Primary (19 pairs, fixed weights, 14 d) | unstable | 0.1685 | 0.0311 | 0.1207 to 0.2408 | 19 | 14 | 2000/2000 | 0 (0.0%) |
| Primary (19 pairs, fixed weights, 14 d) | neutral | 0.1531 | 0.0158 | 0.1247 to 0.1837 | 19 | 14 | 2000/2000 | 0 (0.0%) |
| Primary (19 pairs, fixed weights, 14 d) | stable | 0.1302 | 0.0289 | 0.0711 to 0.1845 | 19 | 14 | 2000/2000 | 0 (0.0%) |
| Equal pair weights | unstable | 0.2427 | 0.0327 | 0.1882 to 0.3129 | 19 | 14 | 2000/2000 | 0 (0.0%) |
| Equal pair weights | neutral | 0.1954 | 0.0214 | 0.1532 to 0.2379 | 19 | 14 | 2000/2000 | 0 (0.0%) |
| Equal pair weights | stable | 0.1710 | 0.0307 | 0.1042 to 0.2267 | 19 | 14 | 2000/2000 | 0 (0.0%) |
| Regime-specific lag weights | unstable | 0.1896 | 0.0336 | 0.1373 to 0.2671 | 19 | 14 | 2000/2000 | 0 (0.0%) |
| Regime-specific lag weights | neutral | 0.1549 | 0.0159 | 0.1265 to 0.1862 | 19 | 14 | 2000/2000 | 0 (0.0%) |
| Regime-specific lag weights | stable | 0.1046 | 0.0300 | 0.0450 to 0.1621 | 19 | 14 | 2000/2000 | 0 (0.0%) |
| 7-day blocks | unstable | 0.1685 | 0.0311 | 0.1204 to 0.2380 | 19 | 7 | 2000/2000 | 0 (0.0%) |
| 7-day blocks | neutral | 0.1531 | 0.0154 | 0.1238 to 0.1839 | 19 | 7 | 2000/2000 | 0 (0.0%) |
| 7-day blocks | stable | 0.1302 | 0.0264 | 0.0780 to 0.1790 | 19 | 7 | 2000/2000 | 0 (0.0%) |
| 30-day blocks | unstable | 0.1685 | 0.0280 | 0.1271 to 0.2333 | 19 | 30 | 2000/2000 | 0 (0.0%) |
| 30-day blocks | neutral | 0.1531 | 0.0169 | 0.1207 to 0.1862 | 19 | 30 | 2000/2000 | 0 (0.0%) |
| 30-day blocks | stable | 0.1302 | 0.0267 | 0.0750 to 0.1780 | 19 | 30 | 2000/2000 | 0 (0.0%) |
| 27-pair network (25 common pairs; E05 weights) | unstable | 0.1578 | 0.0231 | 0.1204 to 0.2091 | 25 | 14 | 2000/2000 | 0 (0.0%) |
| 27-pair network (25 common pairs; E05 weights) | neutral | 0.1394 | 0.0196 | 0.1041 to 0.1786 | 25 | 14 | 2000/2000 | 0 (0.0%) |
| 27-pair network (25 common pairs; E05 weights) | stable | 0.1103 | 0.0222 | 0.0680 to 0.1558 | 25 | 14 | 2000/2000 | 0 (0.0%) |
| B: 15 pairs, unrestricted | unstable | 0.1853 | 0.0354 | 0.1332 to 0.2713 | 15 | 14 | 2000/2000 | 0 (0.0%) |
| B: 15 pairs, unrestricted | neutral | 0.1711 | 0.0180 | 0.1376 to 0.2068 | 15 | 14 | 2000/2000 | 0 (0.0%) |
| B: 15 pairs, unrestricted | stable | 0.1562 | 0.0242 | 0.1119 to 0.2083 | 15 | 14 | 2000/2000 | 0 (0.0%) |
| C: 15 pairs, common support | unstable | 0.1542 | 0.0314 | 0.1068 to 0.2287 | 15 | 14 | 2000/2000 | 0 (0.0%) |
| C: 15 pairs, common support | neutral | 0.1688 | 0.0244 | 0.1211 to 0.2178 | 15 | 14 | 2000/2000 | 0 (0.0%) |
| C: 15 pairs, common support | stable | 0.1716 | 0.0257 | 0.1234 to 0.2257 | 15 | 14 | 2000/2000 | 0 (0.0%) |

## 8. All configurations: paired contrasts
The last column is descriptive only (see Section 1).

| Configuration | Contrast | Estimate | Bootstrap SE | 95% CI | Share of replicates > 0 |
|---|---|---|---|---|---|
| Primary (19 pairs, fixed weights, 14 d) | unstable - stable | 0.0384 | 0.0416 | -0.0365 to 0.1280 | 0.863 |
| Primary (19 pairs, fixed weights, 14 d) | unstable - neutral | 0.0155 | 0.0348 | -0.0420 to 0.0909 | 0.727 |
| Primary (19 pairs, fixed weights, 14 d) | neutral - stable | 0.0229 | 0.0364 | -0.0441 to 0.0980 | 0.739 |
| Equal pair weights | unstable - stable | 0.0717 | 0.0441 | -0.0066 to 0.1648 | 0.964 |
| Equal pair weights | unstable - neutral | 0.0473 | 0.0377 | -0.0205 to 0.1240 | 0.903 |
| Equal pair weights | neutral - stable | 0.0244 | 0.0428 | -0.0557 to 0.1151 | 0.725 |
| Regime-specific lag weights | unstable - stable | 0.0850 | 0.0441 | 0.0054 to 0.1787 | 0.982 |
| Regime-specific lag weights | unstable - neutral | 0.0347 | 0.0371 | -0.0257 to 0.1167 | 0.856 |
| Regime-specific lag weights | neutral - stable | 0.0504 | 0.0372 | -0.0192 to 0.1268 | 0.916 |
| 7-day blocks | unstable - stable | 0.0384 | 0.0410 | -0.0337 to 0.1274 | 0.860 |
| 7-day blocks | unstable - neutral | 0.0155 | 0.0333 | -0.0413 to 0.0890 | 0.733 |
| 7-day blocks | neutral - stable | 0.0229 | 0.0312 | -0.0374 to 0.0879 | 0.786 |
| 30-day blocks | unstable - stable | 0.0384 | 0.0382 | -0.0263 to 0.1241 | 0.879 |
| 30-day blocks | unstable - neutral | 0.0155 | 0.0318 | -0.0373 to 0.0846 | 0.739 |
| 30-day blocks | neutral - stable | 0.0229 | 0.0361 | -0.0428 to 0.0990 | 0.741 |
| 27-pair network (25 common pairs; E05 weights) | unstable - stable | 0.0475 | 0.0308 | -0.0101 to 0.1101 | 0.952 |
| 27-pair network (25 common pairs; E05 weights) | unstable - neutral | 0.0184 | 0.0304 | -0.0351 to 0.0837 | 0.770 |
| 27-pair network (25 common pairs; E05 weights) | neutral - stable | 0.0291 | 0.0333 | -0.0359 to 0.0954 | 0.804 |
| B: 15 pairs, unrestricted | unstable - stable | 0.0292 | 0.0405 | -0.0418 to 0.1180 | 0.809 |
| B: 15 pairs, unrestricted | unstable - neutral | 0.0143 | 0.0394 | -0.0476 to 0.1040 | 0.700 |
| B: 15 pairs, unrestricted | neutral - stable | 0.0149 | 0.0320 | -0.0497 to 0.0759 | 0.657 |
| C: 15 pairs, common support | unstable - stable | -0.0175 | 0.0355 | -0.0782 to 0.0591 | 0.377 |
| C: 15 pairs, common support | unstable - neutral | -0.0147 | 0.0363 | -0.0737 to 0.0701 | 0.424 |
| C: 15 pairs, common support | neutral - stable | -0.0028 | 0.0335 | -0.0704 to 0.0581 | 0.447 |

## 9. Pair-level results and support (primary)

| Pair | km | Weight | D unstable | D neutral | D stable | ΔD (U−S) | 95% CI | Min cc U | Min cc N | Min cc S | Blocks U/N/S |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AMS 1->AMS 13 | 4.5 | 0.014 | 0.794 | 0.547 | 0.639 | 0.155 | -0.111 to 0.415 | 3476 | 2420 | 541 | 127/129/129 |
| AMS 6->AMS 7 | 5.6 | 0.033 | 0.199 | 0.099 | 0.138 | 0.061 | -0.127 to 0.243 | 2157 | 2296 | 868 | 122/129/128 |
| AMS 9->AMS 13 | 6.0 | 0.009 | 0.758 | 0.599 | 0.494 | 0.264 | 0.033 to 0.496 | 2858 | 1720 | 385 | 127/129/128 |
| AMS 5->AMS 11 | 6.6 | 0.044 | 0.326 | 0.155 | 0.108 | 0.218 | 0.026 to 0.411 | 2721 | 2608 | 582 | 123/125/125 |
| AMS 1->AMS 30 | 7.6 | 0.013 | 0.378 | 0.408 | 0.345 | 0.034 | -0.250 to 0.277 | 1888 | 2083 | 892 | 124/129/129 |
| AMS 9->AMS 30 | 8.8 | 0.016 | 0.414 | 0.120 | 0.038 | 0.376 | 0.040 to 0.739 | 1593 | 1540 | 915 | 122/128/129 |
| AMS 13->AMS 30 | 11.3 | 0.038 | 0.286 | 0.255 | 0.358 | -0.072 | -0.254 to 0.125 | 2956 | 2254 | 669 | 125/129/129 |
| AMS 23->AMS 30 | 13.0 | 0.070 | 0.085 | 0.232 | 0.232 | -0.147 | -0.273 to 0.098 | 3103 | 2337 | 805 | 128/129/129 |
| AMS 11->AMS 13 | 16.1 | 0.061 | 0.229 | 0.147 | 0.148 | 0.081 | -0.104 to 0.255 | 2606 | 2186 | 265 | 126/128/127 |
| AMS 9->AMS 23 | 16.9 | 0.102 | 0.192 | 0.232 | 0.159 | 0.033 | -0.141 to 0.187 | 2814 | 2425 | 861 | 126/129/129 |
| AMS 1->AMS 23 | 17.7 | 0.089 | 0.158 | 0.203 | 0.205 | -0.047 | -0.183 to 0.145 | 3056 | 2112 | 602 | 127/129/128 |
| AMS 1->AMS 11 | 20.0 | 0.088 | 0.206 | 0.077 | 0.011 | 0.195 | 0.045 to 0.325 | 2502 | 1973 | 199 | 123/128/123 |
| AMS 9->AMS 11 | 20.0 | 0.077 | 0.133 | 0.078 | 0.050 | 0.082 | -0.193 to 0.345 | 2044 | 1676 | 134 | 121/127/120 |
| AMS 13->AMS 23 | 22.2 | 0.083 | 0.027 | 0.094 | 0.003 | 0.024 | -0.126 to 0.202 | 2663 | 1722 | 354 | 126/129/126 |
| AMS 5->AMS 13 | 22.4 | 0.074 | 0.101 | 0.068 | 0.114 | -0.013 | -0.204 to 0.166 | 2289 | 1897 | 203 | 123/128/127 |
| AMS 5->AMS 6 | 24.1 | 0.072 | 0.094 | 0.155 | 0.207 | -0.113 | -0.275 to 0.068 | 1385 | 979 | 235 | 123/127/126 |
| AMS 1->AMS 5 | 26.4 | 0.044 | 0.056 | 0.044 | -0.040 | 0.096 | -0.202 to 0.423 | 2053 | 1639 | 174 | 120/128/124 |
| AMS 5->AMS 9 | 26.6 | 0.036 | 0.019 | 0.059 | -0.273 | 0.291 | 0.021 to 0.551 | 1762 | 1559 | 139 | 119/126/120 |
| AMS 5->AMS 7 | 26.7 | 0.039 | 0.157 | 0.140 | 0.312 | -0.155 | -0.296 to 0.180 | 1356 | 1527 | 113 | 121/128/119 |

## 10. Common-support comparison

| Regime | Aligned lag-1 cc (B) | Aligned lag-1 cc (C) | Reversed lag-1 cc (B) | Reversed lag-1 cc (C) | Min cc per pair (C) | Min blocks per pair (C) |
|---|---|---|---|---|---|---|
| unstable | 48146 | 15003 | 46757 | 14711 | 408 | 106 |
| neutral | 39552 | 16878 | 39243 | 17515 | 515 | 124 |
| stable | 28939 | 14702 | 24455 | 11314 | 124 | 119 |

| Pair | km | Weight (15-pair) | ΔD B (unrestricted) | 95% CI | ΔD C (restricted) | 95% CI |
|---|---|---|---|---|---|---|
| AMS 1->AMS 13 | 4.5 | 0.018 | 0.155 | -0.111 to 0.415 | -0.025 | -0.464 to 0.413 |
| AMS 6->AMS 7 | 5.6 | 0.041 | 0.061 | -0.127 to 0.243 | 0.143 | -0.104 to 0.368 |
| AMS 9->AMS 13 | 6.0 | 0.011 | 0.264 | 0.033 to 0.496 | 0.375 | 0.082 to 0.649 |
| AMS 5->AMS 11 | 6.6 | 0.054 | 0.218 | 0.026 to 0.411 | 0.244 | -0.002 to 0.497 |
| AMS 1->AMS 30 | 7.6 | 0.016 | 0.034 | -0.250 to 0.277 | -0.031 | -0.443 to 0.297 |
| AMS 9->AMS 30 | 8.8 | 0.019 | 0.376 | 0.040 to 0.739 | -0.043 | -0.445 to 0.393 |
| AMS 13->AMS 30 | 11.3 | 0.047 | -0.072 | -0.254 to 0.125 | -0.257 | -0.505 to 0.016 |
| AMS 23->AMS 30 | 13.0 | 0.087 | -0.147 | -0.273 to 0.098 | -0.283 | -0.445 to 0.096 |
| AMS 11->AMS 13 | 16.1 | 0.075 | 0.081 | -0.104 to 0.255 | 0.190 | 0.046 to 0.351 |
| AMS 9->AMS 23 | 16.9 | 0.127 | 0.033 | -0.141 to 0.187 | -0.061 | -0.225 to 0.108 |
| AMS 1->AMS 23 | 17.7 | 0.111 | -0.047 | -0.183 to 0.145 | -0.136 | -0.297 to 0.055 |
| AMS 1->AMS 11 | 20.0 | 0.110 | 0.195 | 0.045 to 0.325 | 0.308 | 0.102 to 0.488 |
| AMS 13->AMS 23 | 22.2 | 0.103 | 0.024 | -0.126 to 0.202 | -0.088 | -0.367 to 0.109 |
| AMS 5->AMS 13 | 22.4 | 0.092 | -0.013 | -0.204 to 0.166 | -0.123 | -0.336 to 0.046 |
| AMS 5->AMS 6 | 24.1 | 0.089 | -0.113 | -0.275 to 0.068 | -0.081 | -0.290 to 0.169 |

**Overlap before and after the restriction (15 pairs):**

| Variable | Overlap before | Overlap after | Median U / S before | Median U / S after |
|---|---|---|---|---|
| hour | 0.466 | 0.581 | 13.00 / 8.00 | 11.00 / 17.00 |
| abs_upar | 0.602 | 0.790 | 3.14 / 2.13 | 2.62 / 2.28 |
| month | 0.686 | 0.623 | 6.00 / 7.00 | 6.00 / 8.00 |
| tau | 0.787 | 0.884 | 1.12 / 1.58 | 1.41 / 1.66 |
| cos | 0.971 | 0.926 | 0.95 / 0.95 | 0.94 / 0.96 |

| Variable | Set | Overlap before | Overlap after |
|---|---|---|---|
| abs_upar | aligned | 0.622 | 0.803 |
| abs_upar | reversed | 0.578 | 0.773 |
| cos | aligned | 0.952 | 0.956 |
| cos | reversed | 0.922 | 0.867 |
| hour | aligned | 0.470 | 0.574 |
| hour | reversed | 0.458 | 0.586 |
| month | aligned | 0.672 | 0.618 |
| month | reversed | 0.703 | 0.629 |
| tau | aligned | 0.726 | 0.846 |
| tau | reversed | 0.845 | 0.883 |

## 11. January-September 2026: support limitation
Pairs meeting the stable-regime support rule: **1 of 21** (stable hours 1,675). No network-level 2026 contrast was computed. **This is an observation-support limitation, not a scientific finding about stability.**

## 12. Interpretation boundaries
- **No causation:** a positive contrast would not show that stability causally changes directional dependence.
- **Not transport:** a smaller D under stable conditions is not evidence of weaker methane transport. D is a statistical wind-conditioned temporal asymmetry.
- **Other explanations remain open:**
  - **Meteorological confounding:** time of day, wind speed and season differ between regimes.
  - **Differences in source variability** between regimes.
  - **Shared atmospheric influences.**
  - **Lag-dependent detectability:** E12 showed the statistic is insensitive to fixed 3 h lags, which may matter more under stable conditions with longer transit times.
  - **The choice between fixed and regime-specific lag weighting.**
- **Unchanged:** the H1-H3 decisions and interpretations.

## 13. Contribution beyond E03 and E05
- **E03** described regime differences in excursion rates and inter-station correlation.
- **E05** reported stratified point estimates without uncertainty or a controlled comparison.
- **E17** provides that controlled comparison. Under it, the gradient is not statistically distinguishable from zero, and its apparent magnitude depends on lag weighting and meteorological support.

This is a robustness finding that guards against over-interpreting the E05 values. It does not establish the presence or absence of atmospheric effect modification.

## 14. Figures
**Files** (PDF, SVG and 600 dpi PNG; PNG and SVG in this repository, PDF provided separately):
- `e17_stability_directional_contrast` (180 x 82 mm): (a) regime D and the primary Delta D on separate scales; (b) pair-level Delta D ordered by separation, with marker area proportional to pooling weight and unadjusted CIs.
- `e17_contrast_robustness` (88 x 70 mm): all eight contrasts, grouped by uncertainty method and by estimand or population.
- `e17_meteorological_support` (180 x 64 mm): projected wind speed and diurnal distributions before and after restriction (15 pairs), and overlap coefficients before and after, including the worsened seasonal overlap.
- `e16_e17_atmospheric_association_robustness` (180 x 58 mm, main-text candidate): (a) E16 methane difference per doubling of BLH (ppb); (b) E17 Delta D under four analytical choices. Independent axes; different quantities.

**Generation:** `plot_e17.py`, from `results/*.csv` and the E16 results at commit `9fa6d77`.

## 15. GitHub
- **Branch:** [`research/e17-stability-directional`](https://github.com/CryptoGuy1/WBEA-Methane-Atmospheric-Mechanisms/tree/research/e17-stability-directional).
- **Commits:** protocol `d3f98df`, results `d2ff887`; the subsequent commits contain the report, figures and corrections only.
