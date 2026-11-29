"""E16 pre-run tests (feasibility report Section 7): E04 reproduction, exact nesting, paired draws, identical rows for
partial R^2, non-estimable handling, determinism, support counts, block definition. The seal test is tests/test_seal.py."""
import sys, pathlib, numpy as np, pandas as pd, pytest
HERE = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(HERE))
import e16
from wbea import e08

@pytest.fixture(scope="module")
def data():
    DEV, idx, P26, Ed, E26 = e16.load_inputs(); R = e16.references(DEV, Ed)
    FD = e16.regional_frame(DEV, idx, Ed, e16.CORE, R); F26 = e16.regional_frame(P26, e16.IDX26, E26, [s for s in e16.CORE if s != "AMS 2"], R)
    return FD, F26
def full_fit(F, models=e16.MODELS):
    G = F[F.support]; return e16.fit_models(G[e16.COLS].to_numpy(), e16.cells(G.index), np.arange(len(G)), models)

def test_support_counts(data):
    FD, F26 = data
    jansep = pd.concat([FD.loc[f"{y}-01-01 01:00":f"{y}-10-01 00:00"] for y in range(2021, 2026)])
    assert FD.support.sum() == 40334 and jansep.support.sum() == 30893 and F26.support.sum() == 4472

def test_m1_reproduces_e04(data):
    res, *_ = full_fit(data[0]); b_s = res["M1"][0][0]
    e04 = pd.read_csv(HERE.parents[0] / "E04_stability_elasticity/results/h1_estimates.csv").set_index("label").loc["Direct (with log wind)", "estimate"]
    assert abs(b_s - e04) < 5e-6, (b_s, e04)

def test_exact_nesting(data):
    res, tss, Z, _ = full_fit(data[0]); c = e16.COLS
    con = e16.ols(np.column_stack([Z[:, 0], Z[:, c.index("Sz")], Z[:, c.index("lu")] + Z[:, c.index("lb")]]), 0, [1, 2])
    assert np.allclose(con[0], res["M3"][0]) and abs(con[1] - res["M3"][1]) < 1e-9 * res["M3"][1]
    rss = {m: v[1] for m, v in res.items()}
    assert rss["M4"] <= rss["M1"] + 1e-9 and rss["M4"] <= rss["M3"] + 1e-9 and rss["M3"] <= rss["M2"] + 1e-9

def test_paired_draws(data):
    G = data[0]; twins = {"A": ["Sz", "lu"], "B": ["Sz", "lu"]}
    co, rs, ne, _ = e16.bootstrap(G, twins, 5, 14, 1)
    assert ne == 0 and np.array_equal(co["A"], co["B"]) and np.array_equal(rs["A"], rs["B"])

def test_identical_rows_for_partial_r2(data):
    res, tss, Z, cell = full_fit(data[0])
    assert all(v is not None for v in res.values()) and Z.shape[0] == int(data[0].support.sum())

def test_nonestimable_handling(data):
    F = data[0].copy(); F["lb"] = 0.0; F["lvs"] = F.lu                       # lb absorbed to zero -> M4 rank-deficient
    co, rs, ne, _ = e16.bootstrap(F, e16.MODELS, 4, 14, 2)
    assert ne == 4 and all(len(v) == 0 for v in co.values())

def test_determinism(data):
    a = e16.bootstrap(data[0], e16.MODELS, 3, 14, 7); b = e16.bootstrap(data[0], e16.MODELS, 3, 14, 7)
    assert all(np.array_equal(a[0][m], b[0][m]) for m in e16.MODELS)

def test_block_definition(data):
    idx = data[0].index; assert np.array_equal(e08.block_ids(idx), e08.block_ids(idx, 14))
