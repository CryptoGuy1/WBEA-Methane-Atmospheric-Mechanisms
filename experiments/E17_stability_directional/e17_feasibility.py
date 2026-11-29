"""E17 feasibility diagnostics (exploratory, pre-protocol). Computes stability-regime support for the frozen H2 estimator
WITHOUT computing any directional statistic, correlation or regime contrast. Uses only: stability values, pair winds,
and the finiteness (validity) of leave-pair-out residual changes. Frozen functions reused unchanged:
wbea.h2.lpo_residual_levels, pair_wind, sets (with the E05-style receptor-hour stratum mask), wbea.geometry.pair_table."""
import sys, json, pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "src"))
from wbea.config import CFG
from wbea.io import load_dev
from wbea.wind import composite
from wbea.geometry import pair_table
from wbea import h2
OUT = HERE / "results"; OUT.mkdir(exist_ok=True)
USABLE = CFG["stations"]["usable"]; LAGS = (1, 2, 3); MIN_CC = 100                 # pre-declared support rule (see protocol)
PANEL26 = ROOT / "sealed/e08_panel"; IDX26 = pd.date_range("2026-01-01 01:00", "2026-10-01 00:00", freq="h")
REG = ["unstable", "neutral", "stable"]

DEV = load_dev(); idx = DEV["AMS 1"].index; P26 = {}
for f in sorted(PANEL26.glob("AMS*.parquet")):
    d = pd.read_parquet(f); P26[d.station.iloc[0]] = d.set_index("time_mst_hour_ending").reindex(IDX26)
S_dev = DEV["AMS 5"]["AT90 (C)"] - DEV["AMS 5"]["AT20 (C)"]
CUTS = S_dev.loc["2021":"2023"].quantile([1 / 3, 2 / 3]).values                    # E05/E03 tercile cut points
MED = pd.DataFrame({s: DEV[s]["CH4 (ppm)"] for s in USABLE}).loc["2021":"2023"].median()

def regime(P, ix):
    S = P["AMS 5"].reindex(ix)["AT90 (C)"] - P["AMS 5"].reindex(ix)["AT20 (C)"]
    return pd.Series(np.digitize(S, CUTS), index=ix).where(S.notna()).to_numpy()

def support(P, ix, universe, label):
    X = pd.DataFrame({s: P[s]["CH4 (ppm)"].reindex(ix) for s in universe}) - MED[universe]
    W = {s: composite(P[s].reindex(ix)) for s in universe}; FAM = pair_table(universe, CFG["h2"]["max_pair_km"]).reset_index(drop=True)
    st = regime(P, ix); blk = ((ix - ix[0]).days // 14).to_numpy(); rows, met = [], []
    for _, r in FAM.iterrows():
        Ri, Rj = h2.lpo_residual_levels(X, r.i, r.j, universe); dri, drj = np.diff(np.r_[np.nan, Ri]), np.diff(np.r_[np.nan, Rj])
        upar, cosang = h2.pair_wind(W[r.i], W[r.j], r.bearing)
        fin_i, fin_j = np.isfinite(dri), np.isfinite(drj)
        for k, name in enumerate(REG):
            al, rv, tau = h2.sets(r.km, upar, cosang, st == k); row = dict(network=label, pair=f"{r.i}->{r.j}", km=r.km, regime=name,
                                                                    aligned_wind_h=int(al.sum()), reversed_wind_h=int(rv.sum()))
            for setname, m in (("al", al), ("rv", rv)):
                for l in LAGS:
                    li = np.r_[np.zeros(l, bool), fin_i[:-l]]; lj = np.r_[np.zeros(l, bool), fin_j[:-l]]
                    row[f"cc_{setname}_lag{l}"] = int((m & li & lj & fin_i & fin_j).sum())
            cc = m_all = (al | rv) & fin_i & fin_j
            row["blocks_with_cc"] = int(len(np.unique(blk[cc])))
            rows.append(row)
            sel = al | rv
            met.append(pd.DataFrame({"network": label, "regime": name, "pair": row["pair"], "abs_upar": np.abs(upar[sel]), "cos": np.abs(cosang[sel]),
                                     "tau": tau[sel], "month": ix.month[sel], "hour": ix.hour[sel], "set": np.where(al[sel], "aligned", "reversed")}))
    T = pd.DataFrame(rows); cc_cols = [c for c in T.columns if c.startswith("cc_")]
    T["min_cc"] = T[cc_cols].min(1); T["passes"] = T.min_cc >= MIN_CC
    return T, pd.concat(met), st

res = {"tercile_cuts_C": CUTS.tolist(), "min_cc_rule": MIN_CC}
TT, MM = [], []
for label, P, ix, uni in (("dev_27pairs_12st", DEV, idx, USABLE), ("dev_21pairs_11st", DEV, idx, [s for s in USABLE if s != "AMS 2"]),
                          ("y2026_21pairs_11st", P26, IDX26, [s for s in USABLE if s != "AMS 2"])):
    T, M, st = support(P, ix, uni, label); TT.append(T); MM.append(M)
    res[f"{label}_regime_hours"] = {name: int((st == k).sum()) for k, name in enumerate(REG)} | {"S_missing": int(np.isnan(st).sum())}
    passes = T.pivot(index="pair", columns="regime", values="passes"); common = passes.index[passes.all(1)].tolist()
    res[f"{label}_candidate_pairs"] = int(len(passes)); res[f"{label}_common_pairs"] = common
    res[f"{label}_pairs_passing_by_regime"] = {r: int(passes[r].sum()) for r in REG}
T = pd.concat(TT); T.to_csv(OUT / "support_by_pair_regime.csv", index=False)
M = pd.concat(MM)
# meteorological overlap diagnostics (pooled over pairs, A u B hours)
def ovl(a, b, bins):
    pa = np.histogram(a, bins)[0] / max(len(a), 1); pb = np.histogram(b, bins)[0] / max(len(b), 1); return float(np.minimum(pa, pb).sum())
OV, Q = [], []
for label, g in M.groupby("network"):
    u, s = g[g.regime == "unstable"], g[g.regime == "stable"]
    for var, bins in (("abs_upar", np.r_[np.arange(1, 10.5, 0.5), 50]), ("cos", np.linspace(0.707, 1, 13)), ("tau", np.linspace(0, 3, 13)), ("month", np.arange(0.5, 13)), ("hour", np.arange(-0.5, 24))):
        OV.append(dict(network=label, variable=var, overlap_unstable_vs_stable=ovl(u[var], s[var], bins),
                       overlap_unstable_vs_neutral=ovl(u[var], g[g.regime == "neutral"][var], bins), overlap_neutral_vs_stable=ovl(g[g.regime == "neutral"][var], s[var], bins)))
    for (rg, st_), h in g.groupby(["regime", "set"]):
        Q.append(dict(network=label, regime=rg, set=st_, pair_hours=len(h), **{f"abs_upar_q{q}": float(h.abs_upar.quantile(q / 100)) for q in (5, 25, 50, 75, 95)},
                      **{f"tau_q{q}": float(h.tau.quantile(q / 100)) for q in (5, 50, 95)}, cos_median=float(h.cos.median()),
                      share_daytime_10_17=float(h.hour.between(10, 17).mean()), share_DJF=float(h.month.isin([12, 1, 2]).mean()), share_JJA=float(h.month.isin([6, 7, 8]).mean())))
pd.DataFrame(OV).to_csv(OUT / "overlap_unstable_vs_stable.csv", index=False); pd.DataFrame(Q).to_csv(OUT / "meteorology_by_regime.csv", index=False)
hours = M.groupby(["network", "regime", "hour"]).size().unstack("regime").fillna(0); hours.to_csv(OUT / "hour_composition_by_regime.csv")
json.dump(res, open(OUT / "feasibility_meta.json", "w"), indent=1)
pd.set_option("display.width", 250); print(json.dumps({k: (v if not isinstance(v, list) or len(v) < 30 else len(v)) for k, v in res.items()}, indent=1))
print(pd.DataFrame(OV).round(3).to_string(index=False)); print(pd.DataFrame(Q).round(2).to_string(index=False))
