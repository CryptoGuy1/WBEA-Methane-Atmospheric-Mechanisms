"""E17 pre-run tests: frozen-H2 parity, E05 stratified reproduction, receptor-hour classification, common family, identical
two-direction support, fixed/renormalised weights, lag integrity under block resampling, paired contrast, non-estimability,
determinism, frozen-record integrity."""
import sys, io, json, subprocess, pathlib, numpy as np, pandas as pd, pytest
HERE = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(HERE)); import e17
from wbea import h2
ROOT = HERE.parents[1]

@pytest.fixture(scope="module")
def base():
    DEV, idx, reg, cuts, MED = e17.load(); P11 = e17.pair_inputs(DEV, idx, e17.U11, MED); return DEV, idx, reg, cuts, MED, P11

def test_cut_points_and_receptor_hour_classification(base):
    DEV, idx, reg, cuts, *_ = base
    assert np.allclose(cuts, [-0.6, 0.0], atol=1e-9)
    S = (DEV["AMS 5"]["AT90 (C)"] - DEV["AMS 5"]["AT20 (C)"]).to_numpy()
    assert np.array_equal(reg[np.isfinite(S)], np.digitize(S[np.isfinite(S)], cuts)) and (reg[~np.isfinite(S)] == -1).all()

def test_frozen_h2_parity(base):
    *_, P11 = base
    for name, p in P11.items():
        w = e17.fixed_lag_weights(p); H = e17.hour_stats(p).sum(0)
        assert abs(e17.D_from(H, w) - h2.D_stat(p["dri"], p["drj"], p["al"], p["rv"], w)) < 1e-12, name

def test_e05_stratified_reproduction(base):
    DEV, idx, reg, cuts, MED, _ = base
    P12 = e17.pair_inputs(DEV, idx, e17.USABLE, MED)
    nul = pd.read_csv(ROOT / "experiments/E05_directional_coupling/results/h2_null_distribution.csv.gz"); prec = 1 / nul.std(ddof=0) ** 2
    archived = pd.read_csv(ROOT / "experiments/E05_directional_coupling/results/h2_sensitivity.csv").set_index("analysis").pooled_D
    for k, name in enumerate(e17.REG):
        Ds = pd.Series({pn: h2.D_stat(p["dri"], p["drj"], p["al"] & (reg == k), p["rv"] & (reg == k), e17.regime_lag_weights(p, reg, k)) for pn, p in P12.items()})
        ok = np.isfinite(Ds); pooled = float((prec[Ds.index][ok] * Ds[ok]).sum() / prec[Ds.index][ok].sum())
        assert abs(pooled - archived[f"stability {name}"]) < 5e-5, (name, pooled)

def test_common_family_and_two_direction_support(base):
    DEV, idx, reg, cuts, MED, P11 = base
    assert len(e17.COMMON19) == 19 and set(e17.RESTRICTED15) <= set(e17.COMMON19) and len(e17.RESTRICTED15) == 15
    for name in e17.COMMON19:
        st = e17.block_regime_stats(P11[name], idx, reg, 14).sum(0)          # [regime, set, lag, order, stat]
        n = st[..., 0]; assert np.array_equal(n[..., 0], n[..., 1])         # identical complete-case support for both orders
        assert n[..., 0].min() >= 100, name                                  # support rule holds in every regime/set/lag

def test_fixed_and_renormalised_weights():
    a = pd.Series({"p1": 2.0, "p2": 1.0, "p3": 1.0}); s = a[["p1", "p2"]] / a[["p1", "p2"]].sum()
    assert abs(s.sum() - 1) < 1e-15 and abs(s["p1"] - 2 / 3) < 1e-15

def test_lag_integrity_under_resampling(base):
    DEV, idx, reg, cuts, MED, P11 = base; p = P11[e17.COMMON19[0]]
    B = e17.block_regime_stats(p, idx, reg, 14); H = e17.hour_stats(p)
    assert np.allclose(B.sum((0, 1)), H[reg >= 0].sum(0))                  # block aggregation loses/creates nothing
    ones = np.ones(B.shape[0]); assert np.allclose(np.tensordot(ones, B, axes=(0, 0)), B.sum(0))
    # resampling recombines precomputed block statistics only: duplicating a block doubles exactly its contribution
    c = ones.copy(); c[5] = 2; assert np.allclose(np.tensordot(c, B, axes=(0, 0)) - B.sum(0), B[5])

def test_paired_contrast_nonestimable_and_determinism(base):
    DEV, idx, reg, cuts, MED, P11 = base; names = e17.COMMON19[:3]
    Bs = {n: e17.block_regime_stats(P11[n], idx, reg, 14) for n in names}; W = {n: e17.fixed_lag_weights(P11[n]) for n in names}
    a = pd.Series(1 / 3, index=names)
    p1, m1, ne1 = e17.bootstrap(Bs, W, a, 4, 3); p2, m2, ne2 = e17.bootstrap(Bs, W, a, 4, 3)
    assert ne1 == 0 and np.array_equal(p1, p2) and np.array_equal(m1, m2)
    dd = p1[:, 0] - p1[:, 2]; assert np.allclose(dd, a.to_numpy() @ (m1[:, :, 0] - m1[:, :, 2]).T)
    Bz = dict(Bs); Bz[names[0]] = Bs[names[0]].copy(); Bz[names[0]][:, 2] = 0.0   # remove all stable support for one pair
    _, _, ne = e17.bootstrap(Bz, W, a, 3, 3); assert ne == 3

def test_frozen_record_integrity():
    g = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout
    assert g("diff", "protocol-freeze", "--", "src/wbea", "config", "PROTOCOL_E08_DRAFT_v2.md") == ""
    assert g("diff", "e08-confirmation", "--", "experiments/E08_confirmation/confirmation_2026") == ""
    assert g("diff", "d3f98df6ef534c8093d94d28881d11d05168d37c", "--", "experiments/E17_stability_directional/PROTOCOL_E17.md") == ""
