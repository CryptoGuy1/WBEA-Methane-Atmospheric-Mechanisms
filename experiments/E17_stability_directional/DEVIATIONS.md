# E17 deviations and documented actions
- **D1 (seal-test exemption, before any analysis):** E17 reads the sealed 2026 panel, already opened by the registered confirmation, for support diagnostics. `tests/test_seal.py` gains a named exemption for `experiments/E17_stability_directional`, mirroring E13's. No other test or frozen file is changed.
- **No analytical deviations.** All estimands, weights, cut points, support rules, restrictions, seeds and replicate counts follow `PROTOCOL_E17.md` (unchanged since `d3f98df`).
- **Implementation notes:**
  - **Fixed lag weights** use the frozen `h2.weights` on each pair's full-sample aligned and reversed sets (all hours, as in the frozen estimator).
  - **Regime-specific lag weights** are computed once per regime from the full sample and held fixed across replicates.
  - **Pair weights** use the protocol's E15 A2b source; the 27-pair comparison uses E05's archived null.
- **Figures:** iterated for layout only (label overlaps, legend placement, fixed journal widths, and showing all 19 pairs' restricted support in the support panel). No numerical input changed. All figures are generated from `results/*.csv`.
