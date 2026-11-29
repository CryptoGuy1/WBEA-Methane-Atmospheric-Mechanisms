"""E16 predictor-only feasibility diagnostics (exploratory, pre-protocol).
Reads meteorological predictors and methane VALIDITY masks only; no methane value is formed, transformed or modelled.
Reuses: wbea.io.load_dev, wbea.wind.composite, wbea.geometry.stations, wbea.e08.cells, config reference rules.
ERA5 for any window is extracted with the same rule as src/build/build_external.py (nearest cell, UTC-7 h, mean of the
instantaneous values at h-1 and h); parity with the archived development file is asserted."""
import sys, json, hashlib, pathlib, numpy as np, pandas as pd, netCDF4 as nc
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "src"))
from wbea.config import CFG
from wbea.io import load_dev
from wbea.wind import composite
from wbea.geometry import stations
from wbea import e08
def cells(idx): return (idx.year * 10000 + idx.month * 100 + idx.hour).to_numpy()   # identical to e08.h1_estimate (L84)
OUT = HERE / "results"; OUT.mkdir(exist_ok=True)
REF = slice(str(CFG["split"]["reference_years"][0]), str(CFG["split"]["reference_years"][-1]))
CORE, KMIN = CFG["stations"]["h1_core_response"], CFG["stations"]["h1_core_kmin"]
PANEL26 = ROOT / "sealed/e08_panel"                      # read here only (named seal-test exemption, DEVIATIONS D1)
IDX26 = pd.date_range("2026-01-01 01:00", "2026-10-01 00:00", freq="h")

def era5(start, end, station="AMS 5"):
    f = pathlib.Path(CFG["data"]["era5_file"])
    if hashlib.sha256(f.read_bytes()).hexdigest() != CFG["data"]["era5_sha256"]: raise RuntimeError("ERA5 checksum mismatch")
    ds = nc.Dataset(f); lat, lon = np.array(ds["latitude"][:]), np.array(ds["longitude"][:])
    t = pd.to_datetime(np.array(ds["valid_time"][:]), unit="s") - pd.Timedelta(hours=7)
    keep = (t >= pd.Timestamp(start) - pd.Timedelta(hours=1)) & (t <= pd.Timestamp(end))
    la, lo = stations()[station]; i, j = int(np.argmin(abs(lat - la))), int(np.argmin(abs(lon - lo)))
    d = pd.DataFrame({v: np.array(ds[v][:, i, j])[keep] for v in ("blh", "u10", "v10")}, index=t[keep])
    return ((d + d.shift(1)) / 2).loc[start:end], (float(lat[i]), float(lon[j]))

# ---------- inputs
DEV = load_dev(); idx_dev = DEV["AMS 1"].index
P26 = {}
for f in sorted(PANEL26.glob("AMS*.parquet")):
    d = pd.read_parquet(f); P26[d.station.iloc[0]] = d.set_index("time_mst_hour_ending").reindex(IDX26)
e_dev, cell = era5(idx_dev[0], idx_dev[-1]); e_26, _ = era5(IDX26[0], IDX26[-1])
arch = pd.read_parquet(ROOT / "data/external/era5_station_cells.parquet").query("station == 'AMS 5'").set_index("time_mst_hour_ending")
parity = float(np.nanmax(np.abs(e_dev[["blh", "u10", "v10"]].reindex(arch.index).to_numpy() - arch[["blh", "u10", "v10"]].to_numpy())))
assert parity < 1e-6, parity

S_ref = (DEV["AMS 5"]["AT90 (C)"] - DEV["AMS 5"]["AT20 (C)"]).loc[REF]; S_MU, S_SD = S_ref.mean(), S_ref.std()
def frame(P, idx, era, core):
    A5 = P["AMS 5"].reindex(idx); W = composite(A5)
    S = A5["AT90 (C)"] - A5["AT20 (C)"]
    n_core = pd.concat([P[s]["CH4 (ppm)"].reindex(idx).notna() for s in core], axis=1).astype(int).sum(1)
    blh = era.blh.reindex(idx); u10 = np.hypot(era.u10, era.v10).reindex(idx)
    F = pd.DataFrame({"y_valid": n_core >= KMIN, "S": S, "Sz": (S - S_MU) / S_SD, "U": W.ws, "U_height": W.height_m,
                      "BLH": blh, "U10": u10}, index=idx)
    F["VI"] = F.U * F.BLH; F["VIstar"] = (F.U + 0.5) * F.BLH; F["VI10"] = F.U10 * F.BLH
    F["lu"] = np.log((F.U + 0.5) / 1.0); F["lb"] = np.log(F.BLH / 1.0); F["lvs"] = F.lu + F.lb; F["lu10"] = np.log((F.U10 + 0.5) / 1.0)
    return F
core26 = [s for s in CORE if s != "AMS 2"]
FD = frame(DEV, idx_dev, e_dev, CORE); F26 = frame(P26, IDX26, e_26, core26)
def jansep(y): return pd.date_range(f"{y}-01-01 01:00", f"{y}-10-01 00:00", freq="h")
FJ = pd.concat([FD.reindex(jansep(y)).assign(win_year=y) for y in range(2021, 2026)])
WIN = {"development_2021_2025": FD, "jan_sep_2021_2025": FJ, "jan_sep_2026": F26}

res = {"era5_cell_AMS5": cell, "era5_dev_parity_max_abs_diff": parity, "S_reference_mean_C": S_MU, "S_reference_sd_C": S_SD, "core_dev": CORE, "core_2026": core26, "kmin": KMIN}
# ---------- wind source-height composition (AMS 5)
h = composite(DEV["AMS 5"]).height_m
res["AMS5_wind_height"] = {"columns_present": sorted(c for c in DEV["AMS 5"].columns if c.startswith("WS")), "hours": int(len(h)),
                           "valid_20m_hours": int((h == 20).sum()), "valid_10m_hours": int((h == 10).sum()), "missing_hours": int(h.isna().sum()),
                           "share_of_all_hours_20m": float((h == 20).mean()), "share_of_valid_hours_20m": float((h == 20).sum() / h.notna().sum())}
# ---------- counts, missingness, invalid values, support
rows, support = [], {}
for name, F in WIN.items():
    c = dict(window=name, hours=len(F), S_valid=int(F.S.notna().sum()), U_valid=int(F.U.notna().sum()), BLH_valid=int(F.BLH.notna().sum()),
             U10_valid=int(F.U10.notna().sum()), methane_response_valid=int(F.y_valid.sum()),
             U_zero=int((F.U == 0).sum()), U_calm_lt_0p5=int((F.U < 0.5).sum()), U_negative=int((F.U < 0).sum()),
             BLH_nonpositive=int((F.BLH <= 0).sum()), BLH_min_m=float(F.BLH.min()), BLH_max_m=float(F.BLH.max()), BLH_gt_3000=int((F.BLH > 3000).sum()),
             U10_calm_lt_0p5=int((F.U10 < 0.5).sum()))
    m3 = F.y_valid & F.S.notna() & F.U.notna(); m4 = m3 & F.BLH.notna() & (F.BLH > 0); m10 = m4 & F.U10.notna()
    cl = cells(F.index); csize = pd.Series(cl[m4.to_numpy()]).value_counts()
    c.update(H1_support_Y_S_U=int(m3.sum()), E16_support_Y_S_U_BLH=int(m4.sum()), E16_support_with_ERA5_U10=int(m10.sum()),
             E16_support_in_cells_with_2plus=int(pd.Series(cl[m4.to_numpy()]).map(csize).ge(2).sum()), E16_cells=int(len(csize)))
    rows.append(c); support[name] = m4
C = pd.DataFrame(rows); C.to_csv(OUT / "counts_missingness_support.csv", index=False)
# ---------- quantiles on E16 support
qs = [0, .01, .05, .25, .5, .75, .95, .99, 1]; Q = []
for name, F in WIN.items():
    G = F[support[name]]
    for v, unit in (("S", "degC"), ("U", "m/s"), ("BLH", "m"), ("VI", "m2/s"), ("VIstar", "m2/s"), ("U10", "m/s"), ("VI10", "m2/s")):
        Q.append(dict(window=name, variable=v, unit=unit, n=int(G[v].notna().sum()), mean=float(G[v].mean()), **{f"q{int(q * 100):02d}": float(G[v].quantile(q)) for q in qs}))
pd.DataFrame(Q).to_csv(OUT / "predictor_quantiles.csv", index=False)
# ---------- monthly and diurnal medians
MD = []
for name in ("development_2021_2025", "jan_sep_2026"):
    G = WIN[name][support[name]]
    for by, key in (("month", G.index.month), ("hour", G.index.hour)):
        g = G.groupby(key)[["S", "U", "BLH", "VI"]].median(); g.index.name = "value"
        MD.append(g.reset_index().assign(window=name, by=by))
pd.concat(MD).to_csv(OUT / "monthly_diurnal_medians.csv", index=False)
# ---------- correlations (raw, and after year x month x hour absorption) and VIFs
def absorb(G, cols):
    cl = cells(G.index); keep = pd.Series(cl).map(pd.Series(cl).value_counts()).ge(2).to_numpy()
    H = G[cols][keep]; return H - H.groupby(cl[keep]).transform("mean")
def vif(M):
    X = M.to_numpy(); X = X - X.mean(0); out = {}
    for k, c in enumerate(M.columns):
        o = np.delete(X, k, 1); b, *_ = np.linalg.lstsq(o, X[:, k], rcond=None); r = X[:, k] - o @ b
        out[c] = float(1 / (r @ r / (X[:, k] @ X[:, k])))
    return out
cols = ["Sz", "lu", "lb", "lvs", "lu10"]; COR, VIF = [], []
for name, F in WIN.items():
    G = F[support[name] & F.U10.notna()]
    for kind, M in (("raw_pearson", G[cols].corr()), ("raw_spearman", G[cols].corr(method="spearman")), ("absorbed_pearson", absorb(G, cols).corr())):
        COR.append(M.assign(window=name, kind=kind).reset_index().rename(columns={"index": "variable"}))
    A = absorb(G, cols)
    for model, preds in (("M1", ["Sz", "lu"]), ("M3", ["Sz", "lvs"]), ("M4", ["Sz", "lu", "lb"]), ("M4_ERA5_10m", ["Sz", "lu10", "lb"])):
        VIF.append(dict(window=name, model=model, n=len(A), **{f"VIF_{k}": v for k, v in vif(A[preds]).items()}))
pd.concat(COR).to_csv(OUT / "correlations.csv", index=False); pd.DataFrame(VIF).to_csv(OUT / "vif_after_absorption.csv", index=False)
json.dump(res, open(OUT / "diagnostics_meta.json", "w"), indent=1)
pd.set_option("display.width", 250); print(C.T.to_string()); print(json.dumps(res["AMS5_wind_height"], indent=1)); print(pd.DataFrame(VIF).round(2).to_string(index=False))
