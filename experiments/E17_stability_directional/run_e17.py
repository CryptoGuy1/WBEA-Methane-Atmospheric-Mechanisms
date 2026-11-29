"""E17 production run (PROTOCOL_E17.md, commit d3f98df). Deterministic: seed = project seed + 17. Writes results/*."""
import sys, io, json, time, platform, subprocess, pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import e17
ROOT = HERE.parents[1]; OUT = HERE / "results"; T0 = time.time(); NB = 2000
git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout
DEV, idx, reg, cuts, MED = e17.load()
P11 = e17.pair_inputs(DEV, idx, e17.U11, MED); P12 = e17.pair_inputs(DEV, idx, e17.USABLE, MED)
# pair weights: E15 A2b (this network, full development, all admissible shifts) and E05 (27-pair comparison network)
a2b = pd.read_csv(io.StringIO(git("show", "17883015a4ed7e998701cf67a77a4a7c1c2754a4:experiments/E15_h2_matched_pair_comparability/results/pair_level_all.csv")))
PREC = (1 / a2b[a2b.analysis == "A2b"].set_index("pair").null_sd ** 2)
PREC05 = 1 / pd.read_csv(ROOT / "experiments/E05_directional_coupling/results/h2_null_distribution.csv.gz").std(ddof=0) ** 2
norm = lambda s: s / s.sum()
hrmask = np.isin(idx.hour, e17.OVL_HOURS)
def restricted_mask(p): return hrmask & (np.abs(p["upar"]) >= e17.UPAR_WIN[0]) & (np.abs(p["upar"]) <= e17.UPAR_WIN[1])

CONFIGS = {   # name: (pairs, inputs, pair weights, lag-weight mode, block days, restricted?)
    "primary": (e17.COMMON19, P11, norm(PREC[e17.COMMON19]), "fixed", 14, False),
    "equal_pair_weights": (e17.COMMON19, P11, pd.Series(1 / 19, index=e17.COMMON19), "fixed", 14, False),
    "regime_specific_lag_weights": (e17.COMMON19, P11, norm(PREC[e17.COMMON19]), "regime", 14, False),
    "block_7d": (e17.COMMON19, P11, norm(PREC[e17.COMMON19]), "fixed", 7, False),
    "block_30d": (e17.COMMON19, P11, norm(PREC[e17.COMMON19]), "fixed", 30, False),
    "network_27pair_comparison": (e17.COMMON25, P12, norm(PREC05[e17.COMMON25]), "fixed", 14, False),
    "B_15pairs_unrestricted": (e17.RESTRICTED15, P11, norm(PREC[e17.RESTRICTED15]), "fixed", 14, False),
    "C_15pairs_restricted": (e17.RESTRICTED15, P11, norm(PREC[e17.RESTRICTED15]), "fixed", 14, True)}
pct = lambda x: (float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5)))
RD, CT, PL, SUP, BLK = [], [], [], [], []
for cname, (pairs, P, a, lagmode, days, restr) in CONFIGS.items():
    Bs = {p: e17.block_regime_stats(P[p], idx, reg, days, restricted_mask(P[p]) if restr else None) for p in pairs}
    W = {p: (np.array([e17.regime_lag_weights(P[p], reg, k) for k in range(3)]) if lagmode == "regime" else e17.fixed_lag_weights(P[p])) for p in pairs}
    D0, M0 = e17.evaluate(Bs, W, a); bp, bm, ne = e17.bootstrap(Bs, W, a, NB, e17.SEED)
    for k, rg in enumerate(e17.REG):
        RD.append(dict(config=cname, regime=rg, D=float(D0[k]), se_boot=float(bp[:, k].std(ddof=1)), ci_lo=pct(bp[:, k])[0], ci_hi=pct(bp[:, k])[1], n_pairs=len(pairs), block_days=days,
                       replicates_used=len(bp), nonestimable=ne, nonest_pct=100 * ne / NB, flag_over_1pct=ne / NB > 0.01))
    for lab, (i, j) in (("unstable - stable", (0, 2)), ("unstable - neutral", (0, 1)), ("neutral - stable", (1, 2))):
        d = bp[:, i] - bp[:, j]
        CT.append(dict(config=cname, contrast=lab, estimate=float(D0[i] - D0[j]), se_boot=float(d.std(ddof=1)), ci_lo=pct(d)[0], ci_hi=pct(d)[1],
                       share_replicates_gt0=float((d > 0).mean()), n_pairs=len(pairs), replicates_used=len(bp), nonestimable=ne))
    st_all = {p: B.sum(0) for p, B in Bs.items()}
    for p in pairs:
        n = st_all[p][..., 0]                                                # [regime, set, lag, order]
        for k, rg in enumerate(e17.REG):
            SUP.append(dict(config=cname, pair=p, regime=rg, **{f"n_{s}_lag{l}": int(n[k, si, li, 0]) for si, s in enumerate(("aligned", "reversed")) for li, l in enumerate(e17.LAGS)},
                            blocks_with_support=int((Bs[p][:, k, ..., 0].sum((1, 2, 3)) > 0).sum())))
    if cname in ("primary", "C_15pairs_restricted", "B_15pairs_unrestricted"):
        for pi, p in enumerate(pairs):
            dd = bm[:, pi, 0] - bm[:, pi, 2]
            PL.append(dict(config=cname, pair=p, km=P[p]["km"], weight=float(a[p]), D_unstable=float(M0[pi, 0]), D_neutral=float(M0[pi, 1]), D_stable=float(M0[pi, 2]),
                           dD_unstable_minus_stable=float(M0[pi, 0] - M0[pi, 2]), dD_ci_lo=pct(dd)[0], dD_ci_hi=pct(dd)[1], lag_weights=json.dumps(np.round(np.atleast_1d(W[p]).tolist(), 4).tolist())))
pd.DataFrame(RD).to_csv(OUT / "regime_D_by_config.csv", index=False); pd.DataFrame(CT).to_csv(OUT / "contrasts_by_config.csv", index=False)
pd.DataFrame(PL).to_csv(OUT / "pair_level.csv", index=False); pd.DataFrame(SUP).to_csv(OUT / "support_by_config.csv", index=False)

# meteorological overlap before/after restriction (15 pairs; unstable vs stable; aligned and reversed separately)
def ovl(x, y, bins):
    px = np.histogram(x, bins)[0] / max(len(x), 1); py = np.histogram(y, bins)[0] / max(len(y), 1); return float(np.minimum(px, py).sum())
BINS = dict(hour=np.arange(-0.5, 24), abs_upar=np.r_[np.arange(1, 10.5, 0.5), 50], month=np.arange(0.5, 13), tau=np.linspace(0, 3, 13), cos=np.linspace(0.707, 1, 13))
rows, FD = [], []
for stage in ("before", "after"):
    for setname in ("aligned", "reversed", "both"):
        V = {k: {v: [] for v in BINS} for k in (0, 2)}
        for p in e17.RESTRICTED15:
            q = P11[p]; m0 = {"aligned": q["al"], "reversed": q["rv"], "both": q["al"] | q["rv"]}[setname]
            if stage == "after": m0 = m0 & restricted_mask(q)
            for k in (0, 2):
                m = m0 & (reg == k)
                for v, arr in (("hour", idx.hour.to_numpy()), ("abs_upar", np.abs(q["upar"])), ("month", idx.month.to_numpy()), ("tau", q["tau"]), ("cos", np.abs(q["cos"]))):
                    V[k][v].append(arr[m])
        for v, b in BINS.items():
            x, y = np.concatenate(V[0][v]), np.concatenate(V[2][v])
            rows.append(dict(stage=stage, set=setname, variable=v, overlap_unstable_vs_stable=ovl(x, y, b), n_unstable=len(x), n_stable=len(y),
                             median_unstable=float(np.median(x)), median_stable=float(np.median(y))))
            if setname == "both" and v in ("abs_upar", "hour"):
                for k, lab in ((0, "unstable"), (2, "stable")):
                    h, e = np.histogram(np.concatenate(V[k][v]), b); FD.append(pd.DataFrame(dict(stage=stage, variable=v, regime=lab, bin_lo=e[:-1], bin_hi=e[1:], share=h / max(h.sum(), 1))))
pd.DataFrame(rows).to_csv(OUT / "overlap_before_after_restriction.csv", index=False); pd.concat(FD).to_csv(OUT / "figure_data_distributions.csv", index=False)
meta = dict(protocol_commit="d3f98df6ef534c8093d94d28881d11d05168d37c", branch=git("branch", "--show-current").strip(), head_at_run=git("rev-parse", "HEAD").strip(),
            seed=e17.SEED, replicates=NB, cut_points_C=cuts.tolist(), pair_weight_source="E15 A2b pair_level_all.csv @1788301 (primary network); E05 h2_null_distribution (27-pair comparison)",
            overlap_hours=e17.OVL_HOURS, abs_upar_window=list(e17.UPAR_WIN), runtime_s=round(time.time() - T0, 1), python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__)
json.dump(meta, open(OUT / "run_meta.json", "w"), indent=1); print("done", meta["runtime_s"], "s")
