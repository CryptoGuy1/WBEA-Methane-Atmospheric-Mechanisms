# E17 protocol: atmospheric modulation of wind-conditioned methane directional dependence

**Status:** EXPLORATORY post-confirmation robustness and heterogeneity analysis.
- Committed **before any new directional statistic, correlation or regime contrast was computed**. Feasibility used only stability values, pair winds and residual-validity masks (`e17_feasibility.py`, `results/`).
- **Prior knowledge:** the E05 stratified point estimates (0.178 / 0.140 / 0.079) are already known. E17 is not outcome-blind.
- **Scope:** E17 does not modify E08, the H1-H3 decisions, archived results, earlier experiments or tags. It makes no transport, source-attribution or emission claim.

## 1. Why E17 differs from E05
The E05 stratified results (`run_e05.py` L23, L56-63, L128-137) were not a controlled comparison:
- **Lag weights** were recomputed in each stratum.
- **No stratum eligibility rule** applied, so the pair set could differ between strata.
- **Pooled weights** were E05's full-sample 1,000-random-shift precisions.
- **No uncertainty or direct contrast** was estimated.

E17 estimates the unstable-minus-stable contrast directly, on a common pair family, with fixed weights and paired uncertainty.

## 2. Data and network
**Data:** restored, checksum-verified WBEA development panel (12/12), ERA5, and the sealed 2026 panel (12/12).

**Network (primary):** the confirmation network (11 stations, leave-pair-out universe without AMS 2; 21 candidate pairs within 30 km), used for the development period. This matches the final manuscript definitions.

**Estimator:** the frozen functions `wbea.h2.lpo_residual_levels`, `pair_wind`, `sets` and `weights`, with the correlation-contrast definition of `h2.D_stat`.

**Stability regimes:**
- **Variable:** S = T90 - T20 at AMS 5.
- **Cut points:** the 2021-2023 terciles (**-0.60 C and 0.00 C**), as in E03 and E05: unstable S < -0.60; neutral -0.60 <= S < 0.00; stable S >= 0.00 (`np.digitize`).
- **Assignment:** by the receptor hour t, as in E05.

## 3. Support rule and common pair family (pre-declared; outcome-blind)
**Rule:** a pair is eligible in a regime if it has **at least 100 methane-complete hours** (dR_i(t), dR_j(t), dR_i(t-l), dR_j(t-l) all finite) **for every lag l = 1, 2, 3, in both the aligned and reversed sets**.

**Rationale:** a correlation from 100 hours has SE of about 0.1, comparable to typical pair D. The rule mirrors the frozen 100-hour rule but counts complete cases, not wind hours.

**Development common family:** pairs passing in all three regimes: **19 of 21**. Excluded (stable regime fails): AMS 1->AMS 9 and AMS 11->AMS 30.

**Common pairs:** AMS 1->AMS 11, AMS 1->AMS 13, AMS 1->AMS 23, AMS 1->AMS 30, AMS 1->AMS 5, AMS 11->AMS 13, AMS 13->AMS 23, AMS 13->AMS 30, AMS 23->AMS 30, AMS 5->AMS 11, AMS 5->AMS 13, AMS 5->AMS 6, AMS 5->AMS 7, AMS 5->AMS 9, AMS 6->AMS 7, AMS 9->AMS 11, AMS 9->AMS 13, AMS 9->AMS 23, AMS 9->AMS 30.

**Comparison network:** the 27-pair, 12-station development network has 25 common pairs. It is reported only as a comparison with E05.

**2026:** only 1 of 21 pairs passes in the stable regime (1,675 stable hours). **The 2026 regime contrast is not estimable under the rule and will not be computed.** The rule will not be relaxed.

## 4. Primary estimand
Delta D = D_unstable - D_stable, over the 19 common pairs, development 2021-2025, where for regime g:
- D_g = sum_ij a_ij D_ij,g;
- D_ij,g = sum_l w_ij,l [q_ij,l(A_g) - q_ij,l(B_g)];
- q uses the frozen lagged-correlation contrast.

**Pair weights a_ij (fixed across regimes):** inverse null variances from the full-development, all-admissible-shift analysis of this network (E15 analysis A2b, `pair_level_all.csv`, commit `1788301`), renormalised over the 19 common pairs (effective pairs 14.7). They derive from the full-sample shifted-wind reference, not from any regime outcome.

**Lag weights w_ij,l (primary: fixed):** the frozen transit-kernel weights computed once per pair from its **full-sample** aligned and reversed sets (all regimes pooled). Delta D then reflects only changes in the lagged correlation asymmetries.

## 5. Secondary analyses (limited)
1. **Neutral regime:** D_neutral on the same 19 pairs and weights, with Delta D(unstable - neutral) and Delta D(neutral - stable).
2. **Equal pair weights** (a_ij = 1/19), for the primary contrast.
3. **Regime-specific lag weights** (E05 behaviour), for the primary contrast. These shift weight towards longer lags in the stable regime (longer transit times), so this estimand mixes kernel change with correlation change.
4. **Common-support sensitivity** (defined from predictor diagnostics only). Restrict both regimes to:
   - hours of day where development unstable and stable shares are each at least 10% (06-11 and 17-23 MST);
   - and |u_par| within **1.51-3.74 m/s** (the unstable 5th to stable 95th percentile).

   Re-apply the support rule within the restriction: **15 of the 19 pairs** pass (AMS 5->AMS 7, AMS 5->AMS 9, AMS 9->AMS 11 and AMS 1->AMS 5 drop out). Report Delta D for the 15 pairs **unrestricted** and **restricted**, so the restriction's effect is isolated from the pair-family change. This restricted population is a different, narrower population and is not a causal adjustment.
5. **27-pair comparison network:** primary contrast only, for comparability with E05.

**Excluded:**
- **BLH-conditioned contrasts** (overlap with E16; BLH is strongly coupled to stability).
- **The 2026 contrast** (infeasible, Section 3).
- Further thresholds, regime searches, new data or simulations.

## 6. Uncertainty
**Bootstrap:** paired joint temporal block bootstrap, **14-day blocks** (`e08.block_ids`), **2,000 replicates**, seed = `project.seed` + 17.

**Lag integrity:** per-hour lagged products (dR_i(t-l) x dR_j(t), etc.) are formed on the original continuous timeline **before resampling**, and each hour carries its regime label and its contribution to the correlation sufficient statistics (n, sums, sums of squares, cross-products, per set, lag and order). Blocks of hours are resampled **identically for all pairs and regimes**, and correlations are recomputed from the summed statistics. No difference or lag is formed across a resampled block boundary.

**Reported:** 95% percentile intervals for D_unstable, D_neutral, D_stable and Delta D, computed directly from the paired replicates. Overlap of separate intervals is not used.

**Block-length sensitivity:** 7- and 30-day blocks for the primary contrast (development has 129 blocks at 14 days; regimes are present in nearly all blocks).

The whole-period shifted-wind p-value is **not** used as evidence about this contrast.

## 7. Non-estimability and reporting rules
- **Full sample:** all 19 common pairs meet the support rule, so D_ij,g is defined for every pair and regime.
- **Replicates:** a replicate in which any common pair has an undefined correlation (n < 3 or zero variance) in any regime used by the contrast is **non-estimable**. It is counted, excluded for all quantities, and never redrawn. If more than 1% are non-estimable, that is flagged as a limitation.
- **Reporting:** all results are reported (positive, null or inconsistent), with support counts per pair, regime and lag. The 2026 infeasibility is reported as a result.

## 8. Interpretation boundaries
- **Not transport:** positive or regime-dependent D is a statistical wind-conditioned temporal asymmetry, not evidence of inter-station methane transport, source attribution or emission rates.
- **Confounding:** regimes are confounded with time of day (development hour-of-day overlap between unstable and stable: 0.47), wind speed (0.61) and season (0.68). The common-support sensitivity narrows but does not remove this confounding, and E17 does not identify a causal effect of stability.
