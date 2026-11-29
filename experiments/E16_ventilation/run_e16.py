"""E16 production run (PROTOCOL_E16.md, commit 2170f86). Usage: python run_e16.py [regional|excursion|all]
Writes results/*.csv|json and results/run_meta_<part>.json. Deterministic (seed = project seed + 16)."""
import sys, json, time, hashlib, platform, subprocess, pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import e16
from wbea.wind import composite
OUT = HERE / "results"; OUT.mkdir(exist_ok=True); PART = sys.argv[1] if len(sys.argv) > 1 else "all"; T0 = time.time()
NB, NB_EX, LN2 = 2000, 1000, np.log(2)
DEV, idx, P26, Ed, E26 = e16.load_inputs(); R = e16.references(DEV, Ed)
core26 = [s for s in e16.CORE if s != "AMS 2"]
FD = e16.regional_frame(DEV, idx, Ed, e16.CORE, R); F26 = e16.regional_frame(P26, e16.IDX26, E26, core26, R)
FJ = pd.concat([FD.loc[f"{y}-01-01 01:00":f"{y}-10-01 00:00"] for y in range(2021, 2026)])
PERIODS = {"development_2021_2025": FD, "jan_sep_2021_2025_pooled": FJ, "jan_sep_2026": F26}
def pct(a): return (float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))) if len(a) else (np.nan, np.nan)

def analyse(F, models, nboot, days, seed):
    G = F[F.support]; cr = e16.cells(G.index); D = G[e16.COLS].to_numpy()
    res, tss, Z, cell = e16.fit_models(D, cr, np.arange(len(G)), models)
    cnt = np.bincount(cell); info = dict(n=len(G), cells=int(len(cnt)), singleton_cells=int((cnt == 1).sum()), tss_absorbed=tss)
    co, rs, ne, _ = e16.bootstrap(F, models, nboot, days, seed)
    return res, info, Z, co, rs, ne

def regional(F, name, nboot=NB, days=14, seed=e16.SEED, models=e16.MODELS):
    res, info, Z, co, rs, ne = analyse(F, models, nboot, days, seed); rows = []
    dof = lambda k: info["n"] - info["cells"] - k
    for m, preds in models.items():
        b, rss = res[m]; X = Z[:, [e16.COLS.index(p) for p in preds]]
        sd_abs = X.std(0); s2 = rss / dof(len(preds)); se_iid = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        for k, p in enumerate(preds):
            d = co[m][:, k] if len(co[m]) else np.array([])
            h1, h2 = (pct(d[: len(d) // 2]), pct(d[len(d) // 2:])) if len(d) else ((np.nan,) * 2,) * 2
            rows.append(dict(period=name, model=m, term=p, coef=float(b[k]), se_boot=float(d.std(ddof=1)) if len(d) else np.nan, ci_lo=pct(d)[0], ci_hi=pct(d)[1],
                             se_iid=float(se_iid[k]), std_coef=float(b[k] * sd_abs[k]), sd_absorbed_predictor=float(sd_abs[k]),
                             ci_lo_first_half=h1[0], ci_hi_first_half=h1[1], ci_lo_second_half=h2[0], ci_hi_second_half=h2[1]))
    fit = [dict(period=name, model=m, n=info["n"], cells=info["cells"], singleton_cells=info["singleton_cells"], k=len(p), rss=res[m][1],
                r2_within=1 - res[m][1] / info["tss_absorbed"], resid_sd=float(np.sqrt(res[m][1] / dof(len(p)))),
                boot_replicates=nboot, boot_nonestimable=ne, boot_used=len(rs[m]), nonest_share=ne / nboot) for m, p in models.items()]
    return pd.DataFrame(rows), pd.DataFrame(fit), res, info, co, rs

def contrasts(name, res, info, co, rs, base="M1", full="M4", lb_idx=2):
    pr = lambda a, b: (a - b) / a                                      # partial R^2 of the extra terms: (RSS_restricted - RSS_full)/RSS_restricted
    out = []
    def add(label, est, draws, unit=""):
        lo, hi = pct(draws); out.append(dict(period=name, contrast=label, estimate=float(est), ci_lo=lo, ci_hi=hi, unit=unit))
    b4 = res[full][0]; add("beta_lb (M4)", b4[lb_idx], co[full][:, lb_idx], "ppm per unit log BLH")
    add("BLH doubling effect (M4)", b4[lb_idx] * LN2, co[full][:, lb_idx] * LN2, "ppm")
    add("BLH doubling effect (M4), ppb", b4[lb_idx] * LN2 * 1000, co[full][:, lb_idx] * LN2 * 1000, "ppb")
    add("partial R2 (lb | S, lu): M4 vs M1", pr(res[base][1], res[full][1]), pr(rs[base], rs[full]), "fraction")
    add("increment in within-cell R2: M4 - M1", (res[base][1] - res[full][1]) / info["tss_absorbed"], np.full(0, np.nan), "fraction")
    add("RSS change M1 -> M4 (absolute)", res[full][1] - res[base][1], rs[full] - rs[base], "ppm^2")
    add("RSS change M1 -> M4 (relative)", res[full][1] / res[base][1] - 1, rs[full] / rs[base] - 1, "fraction")
    if full == "M4" and "M3" in res:
        add("delta = beta_lu - beta_lb (M4)", b4[1] - b4[2], co["M4"][:, 1] - co["M4"][:, 2], "ppm per unit log")
        add("partial R2 (M4 vs M3)", pr(res["M3"][1], res["M4"][1]), pr(rs["M3"], rs["M4"]), "fraction")
        add("beta_S change (M4 - M1)", b4[0] - res["M1"][0][0], co["M4"][:, 0] - co["M1"][:, 0], "ppm per reference SD")
        add("beta_S (M3)", res["M3"][0][0], co["M3"][:, 0], "ppm per reference SD")
        add("partial R2 (S | lvs): M3 vs M2", pr(res["M2"][1], res["M3"][1]), pr(rs["M2"], rs["M3"]), "fraction")
    nest = dict(period=name, full_sample_ok=bool(res["M4" if full == "M4" else full][1] <= res[base][1] + 1e-9))
    if full == "M4" and "M3" in res:
        nest.update(full_M4_le_M3=bool(res["M4"][1] <= res["M3"][1] + 1e-9), full_M3_le_M2=bool(res["M3"][1] <= res["M2"][1] + 1e-9),
                    boot_violations_M4_gt_M1=int((rs["M4"] > rs["M1"] * (1 + 1e-12)).sum()), boot_violations_M4_gt_M3=int((rs["M4"] > rs["M3"] * (1 + 1e-12)).sum()),
                    boot_violations_M3_gt_M2=int((rs["M3"] > rs["M2"] * (1 + 1e-12)).sum()))
    return pd.DataFrame(out), nest

meta = dict(part=PART, protocol_commit="2170f868de833b056f7cc03bab0e3cfc3b2778f4", seed=e16.SEED, references={k: v for k, v in R.items() if k != "MED"},
            python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__)
if PART in ("regional", "all"):
    C, FIT, CON, NEST = [], [], [], []
    for name, F in PERIODS.items():
        coef, fit, res, info, co, rs = regional(F, name); C.append(coef); FIT.append(fit)
        con, nest = contrasts(name, res, info, co, rs); CON.append(con); NEST.append(nest)
    pd.concat(C).to_csv(OUT / "regional_coefficients.csv", index=False); pd.concat(FIT).to_csv(OUT / "regional_model_fit.csv", index=False)
    pd.concat(CON).to_csv(OUT / "regional_contrasts.csv", index=False); pd.DataFrame(NEST).to_csv(OUT / "nested_consistency.csv", index=False)
    S = []                                                                   # block-length sensitivity, primary contrast, development
    for days in (7, 30):
        coef, fit, res, info, co, rs = regional(FD, f"development_2021_2025_block{days}d", days=days, models={"M1": e16.MODELS["M1"], "M4": e16.MODELS["M4"]})
        con, _ = contrasts(f"development_2021_2025_block{days}d", res, info, co, rs); S.append(con.assign(block_days=days, nonestimable=int(fit.boot_nonestimable.iloc[0])))
    pd.concat(S).to_csv(OUT / "block_length_sensitivity.csv", index=False)
    W = []                                                                   # ERA5 10 m wind sensitivity, primary contrast
    for name, F in PERIODS.items():
        coef, fit, res, info, co, rs = regional(F, name, models=e16.SENS10)
        con, _ = contrasts(name, res, info, co, rs, base="M1_10m", full="M4_10m"); W.append(con); coef.to_csv(OUT / f"era5_10m_coefficients_{name}.csv", index=False)
    pd.concat(W).to_csv(OUT / "era5_10m_sensitivity.csv", index=False)
    meta["regional_runtime_s"] = round(time.time() - T0, 1)

if PART in ("excursion", "all"):
    T1 = time.time(); REFX = slice("2021", "2023")
    thr = {s: float(DEV[s]["CH4 (ppm)"].loc[REFX].quantile(0.95)) for s in e16.USABLE}
    arch = pd.read_csv(HERE.parents[0] / "E03_excursion_patterns/results/thresholds_ppm_2021_2023.csv", index_col=0)["95"]
    assert all(abs(round(thr[s], 4) - arch[s]) < 1e-9 for s in e16.USABLE), "thresholds differ from E03 archive"
    RX = dict(S_mu=R["S_mu"], S_sd=R["S_sd"], lu_s={s: float(np.log(composite(DEV[s]).ws.loc[REFX] + 0.5).mean()) for s in e16.USABLE},
              lb_s={s: float(np.log(Ed[s].blh.loc[REFX]).mean()) for s in e16.USABLE})
    EX, FITX = [], []
    for name, P, ix, E, sts, nboot in (("development_2021_2025", DEV, idx, Ed, e16.USABLE, NB_EX), ("jan_sep_2026", P26, e16.IDX26, E26, [s for s in e16.USABLE if s != "AMS 2"], NB_EX)):
        L = e16.excursion_frame(P, ix, E, sts, thr, RX); G = L[L.support]; cols = ["e", "Sz", "lu", "lb"]; D = G[cols].to_numpy(); cr = G.cellraw.to_numpy()
        mods = {"M1": ["Sz", "lu"], "M4": ["Sz", "lu", "lb"]}
        res, tss, Z, cell = e16.fit_models(D, cr, np.arange(len(G)), mods, cols); cnt = np.bincount(cell)
        # fitted probabilities on the original scale (no clipping): cell mean of e + (X - cell mean of X) b
        n_c = np.bincount(cell); mean_e = np.bincount(cell, D[:, 0]) / n_c
        blk = e16.e08.block_ids(ix); tb = blk[G.t.to_numpy()]; ub = np.unique(blk); pos = {b: np.where(tb == b)[0] for b in ub}
        rng = np.random.default_rng(e16.SEED); bc = {m: [] for m in mods}; br = {m: [] for m in mods}; ne = 0
        for _ in range(nboot):
            rows = np.concatenate([pos[b] for b in rng.choice(ub, len(ub))]); r_, *_ = e16.fit_models(D, cr, rows, mods, cols)
            if any(v is None for v in r_.values()): ne += 1; continue
            for m in mods: bc[m].append(r_[m][0]); br[m].append(r_[m][1])
        bc = {m: np.array(v) for m, v in bc.items()}; br = {m: np.array(v) for m, v in br.items()}
        for m, preds in mods.items():
            b = res[m][0]; Xc = Z[:, [cols.index(p) for p in preds]]; yhat = mean_e[cell] + Xc @ b
            FITX.append(dict(period=name, model=m, station_hours=len(G), stations=len(sts), excursions=int(D[:, 0].sum()), excursion_rate=float(D[:, 0].mean()),
                             cells=int(len(cnt)), singleton_cells=int((cnt == 1).sum()), rss=res[m][1], r2_within=1 - res[m][1] / tss,
                             fitted_below_0=float((yhat < 0).mean()), fitted_above_1=float((yhat > 1).mean()), boot_replicates=nboot, boot_nonestimable=ne))
            for k, p in enumerate(preds):
                d = bc[m][:, k]; EX.append(dict(period=name, model=m, term=p, coef_pp=100 * b[k], ci_lo_pp=100 * pct(d)[0], ci_hi_pp=100 * pct(d)[1], se_boot_pp=100 * d.std(ddof=1)))
        b4 = res["M4"][0]; d = bc["M4"][:, 2]
        EX.append(dict(period=name, model="M4", term="BLH doubling (pp)", coef_pp=100 * b4[2] * LN2, ci_lo_pp=100 * LN2 * pct(d)[0], ci_hi_pp=100 * LN2 * pct(d)[1], se_boot_pp=100 * LN2 * d.std(ddof=1)))
        prx = (br["M1"] - br["M4"]) / br["M1"]
        EX.append(dict(period=name, model="M4 vs M1", term="partial R2 (lb | S, lu)", coef_pp=(res["M1"][1] - res["M4"][1]) / res["M1"][1], ci_lo_pp=pct(prx)[0], ci_hi_pp=pct(prx)[1], se_boot_pp=prx.std(ddof=1)))
        EX.append(dict(period=name, model="M4 vs M1", term="increment in within-cell R2", coef_pp=(res["M1"][1] - res["M4"][1]) / tss, ci_lo_pp=np.nan, ci_hi_pp=np.nan, se_boot_pp=np.nan))
    pd.DataFrame(EX).to_csv(OUT / "excursion_lpm_coefficients.csv", index=False); pd.DataFrame(FITX).to_csv(OUT / "excursion_lpm_fit.csv", index=False)
    meta["excursion_runtime_s"] = round(time.time() - T1, 1); meta["thresholds_ppm"] = thr
json.dump(meta, open(OUT / f"run_meta_{PART}.json", "w"), indent=1, default=float); print("done", PART, round(time.time() - T0, 1), "s")
