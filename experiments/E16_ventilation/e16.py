"""E16 library (exploratory): implements PROTOCOL_E16.md (commit 2170f86).
Reuses frozen functions: wbea.e08.block_ids (block definition), the e08.h1_estimate cell formula and bootstrap scheme,
wbea.io.load_dev, wbea.wind.composite, wbea.geometry.stations. No frozen file is modified."""
import sys, json, hashlib, pathlib, numpy as np, pandas as pd, netCDF4 as nc
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "src"))
from wbea.config import CFG
from wbea.io import load_dev
from wbea.wind import composite
from wbea.geometry import stations
from wbea import e08

REF = slice(str(CFG["split"]["reference_years"][0]), str(CFG["split"]["reference_years"][-1]))
CORE, KMIN = CFG["stations"]["h1_core_response"], CFG["stations"]["h1_core_kmin"]
USABLE = CFG["stations"]["usable"]
PANEL26 = ROOT / "sealed/e08_panel"; IDX26 = pd.date_range("2026-01-01 01:00", "2026-10-01 00:00", freq="h")
MODELS = {"M1": ["Sz", "lu"], "M2": ["lvs"], "M3": ["Sz", "lvs"], "M4": ["Sz", "lu", "lb"]}
SENS10 = {"M1_10m": ["Sz", "lu10"], "M4_10m": ["Sz", "lu10", "lb"]}
SEED = CFG["project"]["seed"] + 16

def cells(idx): return (idx.year * 10000 + idx.month * 100 + idx.hour).to_numpy()      # identical to e08.h1_estimate

def era5(start, end, sts):
    """ERA5 at each station's nearest cell; same rule as src/build/build_external.py (UTC-7, mean of h-1 and h)."""
    f = pathlib.Path(CFG["data"]["era5_file"])
    if hashlib.sha256(f.read_bytes()).hexdigest() != CFG["data"]["era5_sha256"]: raise RuntimeError("ERA5 checksum mismatch")
    ds = nc.Dataset(f); lat, lon = np.array(ds["latitude"][:]), np.array(ds["longitude"][:])
    t = pd.to_datetime(np.array(ds["valid_time"][:]), unit="s") - pd.Timedelta(hours=7)
    keep = (t >= pd.Timestamp(start) - pd.Timedelta(hours=1)) & (t <= pd.Timestamp(end)); XY = stations(); out = {}
    for s in sts:
        i, j = int(np.argmin(abs(lat - XY[s][0]))), int(np.argmin(abs(lon - XY[s][1])))
        d = pd.DataFrame({v: np.array(ds[v][:, i, j])[keep] for v in ("blh", "u10", "v10")}, index=t[keep])
        out[s] = ((d + d.shift(1)) / 2).loc[start:end]
    return out

def load_inputs():
    DEV = load_dev(); idx = DEV["AMS 1"].index; P26 = {}
    for f in sorted(PANEL26.glob("AMS*.parquet")):
        d = pd.read_parquet(f); P26[d.station.iloc[0]] = d.set_index("time_mst_hour_ending").reindex(IDX26)
    return DEV, idx, P26, era5(idx[0], idx[-1], USABLE), era5(IDX26[0], IDX26[-1], USABLE)

def references(DEV, E_dev):
    A5 = DEV["AMS 5"]; S = A5["AT90 (C)"] - A5["AT20 (C)"]; U = composite(A5).ws
    MED = pd.DataFrame({s: DEV[s]["CH4 (ppm)"] for s in USABLE}).loc[REF].median()
    return dict(S_mu=float(S.loc[REF].mean()), S_sd=float(S.loc[REF].std()), lu=float(np.log(U.loc[REF] + 0.5).mean()),
                lb=float(np.log(E_dev["AMS 5"].blh.loc[REF]).mean()), lu10=float(np.log(np.hypot(E_dev["AMS 5"].u10, E_dev["AMS 5"].v10).loc[REF] + 0.5).mean()),
                MED=MED)

def regional_frame(P, idx, E, core, R):
    """Frozen H1 response (median of core anomalies, >= KMIN valid) and E16 predictors; support = all finite."""
    X = pd.DataFrame({s: P[s]["CH4 (ppm)"].reindex(idx) for s in USABLE if s in P}) - R["MED"]
    Y = X[core].median(1).where(X[core].notna().sum(1) >= KMIN)
    A5 = P["AMS 5"].reindex(idx); S = A5["AT90 (C)"] - A5["AT20 (C)"]; U = composite(A5).ws
    blh = E["AMS 5"].blh.reindex(idx); u10 = np.hypot(E["AMS 5"].u10, E["AMS 5"].v10).reindex(idx)
    F = pd.DataFrame({"Y": Y, "Sz": (S - R["S_mu"]) / R["S_sd"], "lu": np.log(U + 0.5) - R["lu"], "lb": np.log(blh) - R["lb"],
                      "lu10": np.log(u10 + 0.5) - R["lu10"]}, index=idx)
    F["lvs"] = F.lu + F.lb
    F["support"] = np.isfinite(F[["Y", "Sz", "lu", "lb", "lu10"]].to_numpy()).all(1)
    return F

COLS = ["Y", "Sz", "lu", "lb", "lvs", "lu10"]
def absorb(A, cell):
    n = np.bincount(cell); m = np.vstack([np.bincount(cell, A[:, j], minlength=len(n)) for j in range(A.shape[1])]).T / np.maximum(n, 1)[:, None]
    return A - m[cell]

def ols(Z, ycol, xcols):
    """OLS on absorbed data; returns (coef, RSS) or None if not estimable (rank-deficient or non-finite)."""
    X = Z[:, xcols]; y = Z[:, ycol]
    if not np.isfinite(X).all() or not np.isfinite(y).all() or np.linalg.matrix_rank(X) < X.shape[1]: return None
    b, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ b; return b, float(r @ r)

def fit_models(D, cellraw, rows, models, cols=COLS):
    """All models on the same rows (paired). D: array with columns `cols`; rows: row indices (may repeat)."""
    cell = pd.factorize(cellraw[rows])[0]; Z = absorb(D[rows], cell); out = {}
    tss = float(Z[:, 0] @ Z[:, 0])
    for m, preds in models.items(): out[m] = ols(Z, 0, [cols.index(p) for p in preds])
    return out, tss, Z, cell

def bootstrap(F, models, nboot, days, seed, cols=COLS):
    """Joint temporal block bootstrap mirroring e08.h1_estimate: blocks over the full window index, same draw for all
    models, support rows kept, cells re-factorised and re-absorbed each replicate. Non-estimable replicates excluded."""
    idx = F.index; blk = e08.block_ids(idx, days); ub = np.unique(blk); sup = F.support.to_numpy()
    pos = {b: np.where((blk == b) & sup)[0] for b in ub}; D = F[cols].to_numpy(); cr = cells(idx); rng = np.random.default_rng(seed)
    coefs = {m: [] for m in models}; rss = {m: [] for m in models}; nonest = 0; draws = []
    for _ in range(nboot):
        rows = np.concatenate([pos[b] for b in rng.choice(ub, len(ub))]); draws.append(rows[:5].copy())
        res, tss, _, _ = fit_models(D, cr, rows, models, cols)
        if any(v is None for v in res.values()): nonest += 1; continue
        for m in models: coefs[m].append(res[m][0]); rss[m].append(res[m][1])
    return {m: np.array(v) for m, v in coefs.items()}, {m: np.array(v) for m, v in rss.items()}, nonest, draws

def excursion_frame(P, idx, E, stations_list, thr, R_ex):
    """Long station-hour frame for the LPM: e = CH4 > station P95 (2021-2023); Sz (AMS 5 tower); station wind; station-cell BLH."""
    A5 = P["AMS 5"].reindex(idx); Sz = ((A5["AT90 (C)"] - A5["AT20 (C)"]) - R_ex["S_mu"]) / R_ex["S_sd"]; rows = []
    for k, s in enumerate(stations_list):
        c = P[s]["CH4 (ppm)"].reindex(idx); U = composite(P[s].reindex(idx)).ws; blh = E[s].blh.reindex(idx)
        d = pd.DataFrame({"e": (c > thr[s]).astype(float).where(c.notna()), "Sz": Sz.to_numpy(), "lu": np.log(U + 0.5) - R_ex["lu_s"][s],
                          "lb": np.log(blh) - R_ex["lb_s"][s], "t": np.arange(len(idx)), "k": k}, index=idx)
        rows.append(d)
    L = pd.concat(rows); L["support"] = np.isfinite(L[["e", "Sz", "lu", "lb"]].to_numpy()).all(1)
    L["cellraw"] = L.k.to_numpy() * 10**8 + cells(L.index); return L
