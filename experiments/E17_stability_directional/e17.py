"""E17 library (PROTOCOL_E17.md, commit d3f98df). Frozen functions reused unchanged: wbea.h2.lpo_residual_levels, pair_wind,
sets, weights, corr_from/D_stat (parity tested); wbea.e08.block_ids; wbea.geometry.pair_table.
Lag integrity: first differences, lagged products and correlation sufficient statistics are formed ONCE on the original
continuous timeline, then aggregated by (temporal block, stability regime). A bootstrap replicate recombines whole blocks
(counts x block statistics), so no difference or lag is ever formed across a resampled block boundary."""
import sys, json, pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "src"))
from wbea.config import CFG
from wbea.io import load_dev
from wbea.wind import composite
from wbea.geometry import pair_table
from wbea import h2, e08
LAGS = (1, 2, 3); REG = ("unstable", "neutral", "stable"); USABLE = CFG["stations"]["usable"]; U11 = [s for s in USABLE if s != "AMS 2"]
SEED = CFG["project"]["seed"] + 17
META = json.load(open(HERE / "results/feasibility_meta.json"))
COMMON19 = META["dev_21pairs_11st_common_pairs"]; COMMON25 = META["dev_27pairs_12st_common_pairs"]
_r = pd.read_csv(HERE / "results/restricted_support_check.csv"); RESTRICTED15 = _r[_r.passes].pair.tolist()
_cs = json.load(open(HERE / "results/common_support_design.json")); OVL_HOURS, UPAR_WIN = _cs["overlap_hours"], tuple(_cs["abs_upar_window"])

def load():
    DEV = load_dev(); idx = DEV["AMS 1"].index
    S = DEV["AMS 5"]["AT90 (C)"] - DEV["AMS 5"]["AT20 (C)"]; cuts = S.loc["2021":"2023"].quantile([1 / 3, 2 / 3]).values
    reg = np.where(S.notna(), np.digitize(S, cuts), -1)                     # receptor-hour regime; -1 = stability missing
    MED = pd.DataFrame({s: DEV[s]["CH4 (ppm)"] for s in USABLE}).loc["2021":"2023"].median()
    return DEV, idx, reg, cuts, MED

def pair_inputs(DEV, idx, universe, MED):
    X = pd.DataFrame({s: DEV[s]["CH4 (ppm)"] for s in universe}) - MED[universe]; W = {s: composite(DEV[s]) for s in universe}
    out = {}
    for _, r in pair_table(universe, CFG["h2"]["max_pair_km"]).reset_index(drop=True).iterrows():
        Ri, Rj = h2.lpo_residual_levels(X, r.i, r.j, universe); dri, drj = np.diff(np.r_[np.nan, Ri]), np.diff(np.r_[np.nan, Rj])
        upar, cosang = h2.pair_wind(W[r.i], W[r.j], r.bearing); al, rv, tau = h2.sets(r.km, upar, cosang)
        out[f"{r.i}->{r.j}"] = dict(km=r.km, dri=dri, drj=drj, upar=upar, cos=cosang, al=al, rv=rv, tau=tau)
    return out

def hour_stats(p, mask=None):
    """Per-hour sufficient statistics [t, set(2), lag(3), order(2), stat(6)] on the original timeline (frozen total_sums rule:
    an hour counts only if all four lagged/unlagged values are finite, so both orders share identical support)."""
    n = len(p["dri"]); H = np.zeros((n, 2, 3, 2, 6))
    for si, m in enumerate((p["al"], p["rv"])):
        m = m if mask is None else (m & mask)
        for li, l in enumerate(LAGS):
            a1 = np.r_[np.full(l, np.nan), p["dri"][:-l]]; a2 = np.r_[np.full(l, np.nan), p["drj"][:-l]]
            ok = m & np.isfinite(a1) & np.isfinite(p["drj"]) & np.isfinite(a2) & np.isfinite(p["dri"])
            for oi, (a, b) in enumerate(((a1, p["drj"]), (a2, p["dri"]))):
                a0, b0 = np.where(ok, a, 0.0), np.where(ok, b, 0.0)
                H[:, si, li, oi] = np.column_stack([ok.astype(float), a0, b0, a0 * a0, b0 * b0, a0 * b0])
    return H

def block_regime_stats(p, idx, reg, days, mask=None):
    """Aggregate per-hour statistics into [block, regime, set, lag, order, stat]."""
    H = hour_stats(p, mask); blk = e08.block_ids(idx, days); nb = blk.max() + 1; keep = reg >= 0
    key = blk[keep] * 3 + reg[keep]; Hk = H[keep].reshape(keep.sum(), -1)
    B = np.zeros((nb * 3, Hk.shape[1])); np.add.at(B, key, Hk)
    return B.reshape(nb, 3, 2, 3, 2, 6)

def corr(st):
    n, sa, sb, saa, sbb, sab = np.moveaxis(st, -1, 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        den = np.sqrt((n * saa - sa ** 2) * (n * sbb - sb ** 2)); r = (n * sab - sa * sb) / den
    return np.where((n >= 3) & (den > 0), r, np.nan)

def D_from(st, w):
    """st: [..., set, lag, order, stat]; frozen D = sum_l w_l [(r_al,o0 - r_al,o1) - (r_rv,o0 - r_rv,o1)]."""
    r = corr(st); q = r[..., 0] - r[..., 1]; return np.sum(w * (q[..., 0, :] - q[..., 1, :]), axis=-1)

def fixed_lag_weights(p): return h2.weights(p["tau"], p["al"], p["rv"])
def regime_lag_weights(p, reg, k): return h2.weights(p["tau"], p["al"] & (reg == k), p["rv"] & (reg == k))

def evaluate(Bs, W, a, counts=None):
    """Pooled D per regime and pair-level D for one (re)sample. Bs: {pair: [block, regime, ...]}; W: {pair: lag weights, or
    {pair: [3 regime weights]}}; a: normalised pair weights; counts: block multiplicities (None = original sample)."""
    Dp = {}
    for p, B in Bs.items():
        st = B.sum(0) if counts is None else np.tensordot(counts, B, axes=(0, 0))
        w = W[p]; Dp[p] = np.array([D_from(st[k], w[k] if np.ndim(w) == 2 else w) for k in range(3)])
    M = np.array([Dp[p] for p in a.index]); return a.to_numpy() @ M, M          # pooled [3], pair matrix [pairs, 3]

def bootstrap(Bs, W, a, nboot, seed):
    nb = next(iter(Bs.values())).shape[0]; ub = np.arange(nb); rng = np.random.default_rng(seed)
    pooled, pairs, nonest = [], [], 0
    for _ in range(nboot):
        cnt = np.bincount(rng.choice(ub, nb), minlength=nb).astype(float)
        pl, M = evaluate(Bs, W, a, cnt)
        if not np.isfinite(M).all(): nonest += 1; continue
        pooled.append(pl); pairs.append(M)
    return np.array(pooled), np.array(pairs), nonest
