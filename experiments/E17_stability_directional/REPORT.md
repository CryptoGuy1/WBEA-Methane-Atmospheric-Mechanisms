# E17: Stability-dependent wind-conditioned methane directional contrast. Results

**Classification:** exploratory post-confirmation robustness and heterogeneity analysis. **Not outcome-blind:** the E05 stratified estimates were known beforehand.
- **Protocol:** `PROTOCOL_E17.md`, commit `d3f98df6ef534c8093d94d28881d11d05168d37c`; unchanged.
- **Results:** branch `research/e17-stability-directional`, commit `d2ff887242fffc03f5124940230754b56785f614`.
- **Untouched:** E08, H1-H3 decisions, frozen tags, E16 and earlier outputs.

## 1. Executive scientific summary
- **Primary result (development 2021-2025; 19 common pairs; fixed pair and lag weights):**
  - Regime statistics: D_unstable = **0.169** (95% CI 0.121 to 0.241); D_neutral = **0.153** (0.125 to 0.184); D_stable = **0.130** (0.071 to 0.185).
  - Paired contrast: **Delta D = D_unstable - D_stable = 0.038 (95% CI -0.037 to 0.128).**
  - **The interval includes zero.** Under a controlled comparison (common pairs, fixed weights, paired uncertainty), the unstable-stable difference is **not distinguishable from zero**. The point estimate is positive in 86% of replicates, and the data do not exclude either no difference or a substantial one.
- **Where the E05 pattern comes from:** only the **regime-specific lag-weight** estimand (the E05 construction) gives an interval excluding zero: Delta D = 0.085 (0.005 to 0.179); D_unstable 0.190, D_stable 0.105. Much of the steep decline E05 reported (0.178 to 0.079) therefore reflects lag-weight redistribution between regimes and differing pair sets, not a change in the lagged correlation asymmetry itself.
- **Common support removes the remaining contrast:**
  - **B (15 pairs, all hours):** Delta D = 0.029 (-0.042 to 0.118).
  - **C (same 15 pairs, restricted to transition hours and overlapping winds):** Delta D = **-0.017** (-0.078 to 0.059); the sign reverses.
  - So part of the raw contrast is attributable to differences in time of day and wind speed between regimes.
- **Other sensitivities:** equal pair weights, 7- and 30-day blocks, and the 27-pair network all give intervals spanning zero.
- **Pair level (descriptive, unadjusted):** 13 of 19 pairs have positive Delta D; 5 have intervals above zero and 0 below. Delta D is weaker for distant pairs (r = -0.31 with separation).
- **2026:** not estimable (1 of 21 pairs meets the stable-regime support rule). This is a support limitation, not a negative result.
- **Conclusion:** E17 **does not support** a robust stability-dependent difference in wind-conditioned directional dependence. The E05 stratified gradient is largely sensitive to estimator construction and meteorological composition.

## 2. Data integrity and protocol compliance
- **Data:** the development panel re-verified 12/12 against `manifests/dev_panel_SHA256SUMS.txt`; the restored data come from the original verified archives (E16 restoration report).
- **Seal:** the E17 seal exemption is a single path-prefix exception in `tests/test_seal.py`. The loader guards that enforce the E08 seal (`src/wbea/io.py`) are unchanged versus `protocol-freeze` (0 lines).
- **Protocol:** unchanged since `d3f98df` (0 lines). Cut points -0.60 and 0.00 C; receptor-hour classification; 19-pair common family; E15 A2b pair weights (renormalised); fixed full-sample lag weights; 14-day blocks; 2,000 replicates; seed = project seed + 17.
- **Deviations:** none analytical. Implementation and figure-layout notes are in `DEVIATIONS.md`.

## 3. Implementation and regression tests
**Pre-run tests:** 8/8 E17 tests plus 3/3 seal tests passed before production.

| Test | Result |
|---|---|
| Frozen H2 parity: block-statistic D equals `h2.D_stat` for all 21 pairs (< 1e-12) | pass |
| Reproduction of E05 stratified pooled D (0.17796 / 0.13997 / 0.07939) under E05's configuration (< 5e-5) | pass |
| Cut points -0.60 / 0.00 C; receptor-hour classification | pass |
| Common family (19) and restricted family (15, a subset); support rule holds | pass |
| Identical complete-case support for both orders of every lagged correlation | pass |
| Fixed, renormalised pair weights | pass |
| Lag and first-difference integrity: resampling recombines precomputed block statistics only | pass |
| Direct paired contrast; non-estimability handling; determinism | pass |
| Frozen protocol, E08 outputs and E17 protocol unchanged | pass |

**Post-run full regression suite:** 60 passed in 22.63s. **Runtime:** 47.3 s. **Non-estimable replicates:** 0 in every configuration (no 1% flag).

## 4. Primary stability-regime results (and all configurations)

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

## 5. Paired directional contrasts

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

## 6. Pair-level results and observation support (primary)
"Min cc" = the minimum methane-complete count over lags 1-3 and the aligned and reversed sets. Blocks = 14-day blocks with support. Pair intervals are unadjusted, and pairs are not independent replicates (they share stations and atmosphere).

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

## 7. Bootstrap diagnostics
- **Estimability:** all 2,000 replicates were estimable in all 8 configurations (0% non-estimable).
- **Lag integrity:** first differences, lags and sufficient statistics were built on the original timeline. Replicates recombine whole 14-day block statistics only, so no artificial lag or difference was created.
- **Block length:** the interval widths for Delta D are similar across 7, 14 and 30 days (Section 5), so the uncertainty is not sensitive to block length.

## 8. Prespecified sensitivity analyses
All are in Sections 4-5. **Estimand changes:** equal pair weights, regime-specific lag weights, the 27-pair network, and the 15-pair B and C configurations. **Uncertainty-method changes:** 7- and 30-day blocks.

**The fixed-lag estimand** (primary) isolates the change in lagged correlation asymmetry. **The regime-specific-lag estimand** also lets the transit kernel move towards longer lags in the stable regime (longer transit times), so it mixes kernel change with correlation change. That accounts for most of the difference between the primary contrast (0.038) and the E05-style contrast (0.085).

## 9. Meteorological overlap before and after restriction
15 pairs, unstable vs stable, aligned and reversed pooled. Overlap coefficient: 1 = identical distributions.

| Variable | Overlap before | Overlap after | Median U / S before | Median U / S after |
|---|---|---|---|---|
| hour | 0.466 | 0.581 | 13.00 / 8.00 | 11.00 / 17.00 |
| abs_upar | 0.602 | 0.790 | 3.14 / 2.13 | 2.62 / 2.28 |
| month | 0.686 | 0.623 | 6.00 / 7.00 | 6.00 / 8.00 |
| tau | 0.787 | 0.884 | 1.12 / 1.58 | 1.41 / 1.66 |
| cos | 0.971 | 0.926 | 0.95 / 0.95 | 0.94 / 0.96 |

**By set:**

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

**Effect of the restriction:**
- **Improves:** hour of day (0.47 to 0.58), wind speed (0.60 to 0.79) and transit time (0.79 to 0.88).
- **Worsens:** season (0.69 to 0.62).
- **Retained:** 31% of unstable and 43% of stable pair-hours.

Balance remains imperfect, and the restricted set is a different, narrower population.

## 10. Three-configuration common-support comparison
- **A (19 pairs, all hours):** Delta D = 0.038 (-0.037 to 0.128).
- **B (15 pairs, all hours):** 0.029 (-0.042 to 0.118).
- **C (15 pairs, restricted):** -0.017 (-0.078 to 0.059).

B and C share pair family, normalised weights and fixed lag weights, so B to C isolates the meteorological restriction.

**Retained support:**

| Regime | Aligned lag-1 cc (B) | Aligned lag-1 cc (C) | Reversed lag-1 cc (B) | Reversed lag-1 cc (C) | Min cc per pair (C) | Min blocks per pair (C) |
|---|---|---|---|---|---|---|
| unstable | 48146 | 15003 | 46757 | 14711 | 408 | 106 |
| neutral | 39552 | 16878 | 39243 | 17515 | 515 | 124 |
| stable | 28939 | 14702 | 24455 | 11314 | 124 | 119 |

**Pair-level Delta D, B vs C:**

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

**Excluded from B and C:** AMS 5->AMS 7, AMS 5->AMS 9, AMS 9->AMS 11 and AMS 1->AMS 5. Under the restriction they have fewer than 100 stable complete-case hours (59, 76, 83, 97).

## 11. January-September 2026: support limitation
2026 regime hours: unstable 3,034, neutral 1,175, stable 1,675 (stability missing 668). Pairs meeting the support rule: unstable 21, neutral 19, **stable 1**.

No network-level 2026 contrast was computed, as the protocol requires. **This is an observation-support limitation, not evidence for or against a stability effect.**

## 12. Negative, inconsistent and inconclusive findings
1. **Primary contrast inconclusive:** Delta D's interval spans zero.
2. **Estimand-dependent:** the only interval excluding zero comes from the regime-specific lag weighting, which mixes kernel and correlation changes.
3. **Sign reversal:** the contrast reverses sign (non-significantly) under common meteorological support.
4. **Heterogeneous pairs:** some pairs are positive and some negative; positive contrasts concentrate among shorter pairs.
5. **No 2026 contrast.**

## 13. Scientific interpretation and limitations
**Interpretation:** E17 does not show that atmospheric stability modulates wind-conditioned directional dependence once comparable pairs, weights and meteorological support are enforced. The E05 gradient is better explained by four things:
- **Estimator construction:** regime-specific lag weights and differing pair sets.
- **Meteorological confounding:** the regimes differ strongly in time of day and wind speed.
- **Lag-dependent detectability:** stable conditions have longer transit times, where E12 showed the statistic is insensitive to fixed 3 h lags. A lower stable D may reflect detectability, not weaker coupling.
- **Source variability and shared atmospheric influences:** these differ by regime and can change correlation structure without any change in inter-station transfer.

**Limitations:**
- **Not outcome-blind:** E05 was known.
- **Thin stable support:** minimum 113 complete-case hours (primary).
- **Unadjusted pair-level intervals.**
- **A narrower restricted population.**
- **No causal identification.**
- **D is a statistical asymmetry:** it does not measure methane transport, source attribution or emissions.

The original H1-H3 decisions are unaffected.

## 14. Does E17 add evidence beyond E03 and E05?
**Yes, mainly as a corrective robustness result.**
- **E03** documented regime differences in excursion rates and inter-station correlation.
- **E05** reported an apparent stability gradient in D without uncertainty or a controlled comparison.
- **E17** shows that, with a common pair family, fixed weights and paired block-bootstrap uncertainty, the gradient is not statistically distinguishable from zero, and its apparent size depends on lag weighting and meteorological composition.

That is useful for the manuscript: it guards against interpreting the E05 stratified values as atmospheric effect modification.

## 15. Figures

| File stem | Purpose | Size | Suggested placement |
|---|---|---|---|
| `e17_stability_directional_contrast` | (a) Regime D with 95% CIs; (b) pooled Delta D; (c) pair-level Delta D ordered by separation | 180 x 74 mm | Supplement (or main text if the stability result is discussed) |
| `e17_contrast_robustness` | Forest plot of Delta D across estimand changes and uncertainty methods | 88 x 64 mm | Supplement; candidate for main text as the single E17 figure |
| `e17_meteorological_support` | (a) Projected wind speed by regime; (b) diurnal composition with common-support hours shaded; (c) stable-regime support per pair before/after restriction | 180 x 62 mm | Supplement |

**Paths:** each figure exists as `.pdf` (vector, fonts embedded), `.svg` (vector) and `.png` (600 dpi, white background) in `experiments/E17_stability_directional/figures/`. Copies are in the outputs folder `E17_figures/`.

**Verification:** each figure was rendered and visually inspected at final size; no clipped text; all fonts embedded; all values come from `results/*.csv`.

## 16. Result files and reproducibility
**Directory:** `experiments/E17_stability_directional/`
- **Protocol and records:** `PROTOCOL_E17.md`, `DEVIATIONS.md`.
- **Code:** `e17.py` (library), `run_e17.py` (production), `plot_e17.py`, `e17_feasibility.py`, `tests/test_e17.py`.

**Results (`results/`):**

| File | Contents |
|---|---|
| `regime_D_by_config.csv` | regime D, SE, CI, non-estimable counts for all 8 configurations |
| `contrasts_by_config.csv` | U-S, U-N and N-S contrasts with paired CIs |
| `pair_level.csv` | pair D by regime, Delta D with CIs, weights, lag weights (A, B, C) |
| `support_by_config.csv` | complete-case counts by pair, regime, set and lag, plus block support |
| `overlap_before_after_restriction.csv` | overlap diagnostics |
| `figure_data_distributions.csv` | distribution data for the figures |
| `run_meta.json` | commits, seed, versions, runtime, tests, checksums, figure checks |
| feasibility outputs | committed with the protocol |

**Environment:** Python 3.12.3, numpy 2.5.4, pandas 3.0.6 (pinned `requirements.txt`).
**Reproduce:** restore the data (E16 restoration report), check out the branch, then run `python run_e17.py` and `python plot_e17.py` in `experiments/E17_stability_directional/`.

## 17. GitHub (verified on the remote)

| Branch | Verified commit |
|---|---|
| [`research/e17-stability-directional`](https://github.com/CryptoGuy1/WBEA-Methane-Atmospheric-Mechanisms/tree/research/e17-stability-directional) | results `d2ff887242fffc03f5124940230754b56785f614` (protocol `d3f98df`) |
| [`research/e16-ventilation`](https://github.com/CryptoGuy1/WBEA-Methane-Atmospheric-Mechanisms/tree/research/e16-ventilation) | `9fa6d77a5b1612225617e119bf03d9ac31dfcd95` (already published; unchanged) |
| `main` | `423ff7f6e9932cfce3d3b37b7961b779dddd7613` (untouched) |

Neither branch has been merged into `main`.
