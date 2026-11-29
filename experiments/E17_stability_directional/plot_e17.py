"""E17 figures, generated only from saved results/*.csv (no hard-coded estimates). Exports PDF + SVG (vector) and 600 dpi PNG
from the same figure object."""
import pathlib, json, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = pathlib.Path(__file__).resolve().parent; RES = HERE / "results"; FIG = HERE / "figures"; FIG.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "legend.fontsize": 6.5,
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 0.9, "pdf.fonttype": 42, "svg.fonttype": "none",
                     "mathtext.fontset": "dejavusans", "axes.spines.top": False, "axes.spines.right": False})
COL = {"unstable": "#D55E00", "neutral": "#7F7F7F", "stable": "#0072B2"}; MM = 1 / 25.4
R = pd.read_csv(RES / "regime_D_by_config.csv"); C = pd.read_csv(RES / "contrasts_by_config.csv"); P = pd.read_csv(RES / "pair_level.csv")
S = pd.read_csv(RES / "support_by_config.csv"); FD = pd.read_csv(RES / "figure_data_distributions.csv"); meta = json.load(open(RES / "run_meta.json"))
def save(fig, name):
    for ext in ("pdf", "svg"): fig.savefig(FIG / f"{name}.{ext}")                       # fixed journal width: no tight cropping
    fig.savefig(FIG / f"{name}.png", dpi=600, facecolor="white"); plt.close(fig)
def label(ax, s, x=-0.16): ax.text(x, 1.02, f"({s})", transform=ax.transAxes, fontsize=8, fontweight="bold", va="bottom")

# ---------- Figure A: regime statistics, pooled contrast, pair-level contrasts
fig = plt.figure(figsize=(180 * MM, 74 * MM)); gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 0.5, 2.5], wspace=0.62, left=0.075, right=0.985, bottom=0.17, top=0.9)
ax = fig.add_subplot(gs[0]); r = R[R.config == "primary"].set_index("regime").loc[["unstable", "neutral", "stable"]]
for i, (rg, row) in enumerate(r.iterrows()):
    ax.errorbar(i, row.D, yerr=[[row.D - row.ci_lo], [row.ci_hi - row.D]], fmt="o", ms=4, color=COL[rg], capsize=2, elinewidth=0.9)
ax.set_xticks(range(3), ["Unstable", "Neutral", "Stable"], fontsize=6); ax.set_xlim(-0.5, 2.5); ax.set_ylim(0, None); ax.set_ylabel("Pooled directional statistic $D$")
label(ax, "a", -0.38)
ax = fig.add_subplot(gs[1]); c = C[(C.config == "primary") & (C.contrast == "unstable - stable")].iloc[0]
ax.axhline(0, color="k", lw=0.6); ax.errorbar(0, c.estimate, yerr=[[c.estimate - c.ci_lo], [c.ci_hi - c.estimate]], fmt="D", ms=4, color="k", capsize=2, elinewidth=0.9)
ax.set_xticks([0], ["Unstable\n− stable"]); ax.set_xlim(-0.6, 0.6); ax.set_ylabel(r"$\Delta D$"); label(ax, "b", -0.9)
ax = fig.add_subplot(gs[2]); q = P[P.config == "primary"].sort_values("km").reset_index(drop=True)
ax.axvline(0, color="k", lw=0.6)
for i, row in q.iterrows():
    ax.plot([row.dD_ci_lo, row.dD_ci_hi], [i, i], color="0.55", lw=0.8)
    ax.plot(row.dD_unstable_minus_stable, i, "o", ms=2.2 + 30 * row.weight, mfc="white" if row.dD_ci_lo <= 0 <= row.dD_ci_hi else "0.25", mec="0.25", mew=0.7)
ax.set_yticks(range(len(q)), [f"{p.replace('AMS ', '').replace('->', ' → ')}  ({k:.1f} km)" for p, k in zip(q.pair, q.km)], fontsize=6)
ax.invert_yaxis(); ax.set_xlabel(r"Pair-level $\Delta D$ (unstable − stable)")
ax.text(1.0, 1.02, "Marker area ∝ pooling weight; filled: 95% CI excludes 0 (unadjusted)", transform=ax.transAxes, ha="right", va="bottom", fontsize=5.8, color="0.3")
label(ax, "c", -0.27); save(fig, "e17_stability_directional_contrast")

# ---------- Figure B: robustness forest plot
rows = [("Primary (19 pairs)", "primary", "ref"),
        ("7-day blocks", "block_7d", "unc"), ("30-day blocks", "block_30d", "unc"),
        ("Equal pair weights", "equal_pair_weights", "est"), ("Regime lag weights", "regime_specific_lag_weights", "est"),
        ("27-pair network", "network_27pair_comparison", "est"),
        ("15 pairs, all hours", "B_15pairs_unrestricted", "est"), ("15 pairs, common supp.", "C_15pairs_restricted", "est")]
fig, ax = plt.subplots(figsize=(88 * MM, 64 * MM)); fig.subplots_adjust(left=0.36, right=0.985, bottom=0.17, top=0.97); cc = C[C.contrast == "unstable - stable"].set_index("config")
ax.axvline(0, color="k", lw=0.6); ax.axvline(cc.loc["primary", "estimate"], color="0.7", lw=0.6, ls=(0, (3, 2)))
mk = {"ref": ("D", "k"), "unc": ("s", "0.45"), "est": ("o", "#0072B2")}
for i, (lab, key, kind) in enumerate(rows):
    e = cc.loc[key]; m, col = mk[kind]
    ax.plot([e.ci_lo, e.ci_hi], [i, i], color=col, lw=0.9); ax.plot(e.estimate, i, m, ms=3.6, color=col)
ax.set_yticks(range(len(rows)), [r[0] for r in rows]); ax.invert_yaxis(); ax.set_xlabel(r"$\Delta D = D_{\mathrm{unstable}} - D_{\mathrm{stable}}$ (95% CI)", fontsize=6.5)
ax.axhspan(0.5, 2.5, color="0.94", zorder=0, lw=0)
ax.text(1.0, 1.5, "Uncertainty\nmethod", transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=5.8, color="0.35")
ax.text(1.0, 5.5, "Estimand or\npopulation", transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=5.8, color="#0072B2")
save(fig, "e17_contrast_robustness")

# ---------- Figure C: meteorological observation support
fig, axs = plt.subplots(1, 3, figsize=(180 * MM, 62 * MM), gridspec_kw=dict(wspace=0.45, left=0.07, right=0.985, bottom=0.25, top=0.86))
ax = axs[0]; d = FD[(FD.stage == "before") & (FD.variable == "abs_upar")]
for rg in ("unstable", "stable"):
    g = d[d.regime == rg]; x = np.r_[g.bin_lo.to_numpy()[:-1], 10.0]; ax.step(x, g.share, where="post", color=COL[rg], label=rg.capitalize())
w0, w1 = meta["abs_upar_window"]; ax.axvspan(w0, w1, color="0.9", zorder=0, lw=0)
ax.set_xlim(1, 10); ax.set_xlabel(r"Projected wind speed $|u_{\parallel}|$ (m s$^{-1}$)"); ax.set_ylabel("Share of pair-hours"); ax.legend(frameon=False, loc="upper right"); label(ax, "a", -0.25)
ax = axs[1]; d = FD[(FD.stage == "before") & (FD.variable == "hour")]
for h in meta["overlap_hours"]: ax.axvspan(h - 0.5, h + 0.5, color="0.9", zorder=0, lw=0)
for rg in ("unstable", "stable"):
    g = d[d.regime == rg]; ax.plot((g.bin_lo + 0.5).to_numpy(), g.share, color=COL[rg], marker="o", ms=1.6, label=rg.capitalize())
ax.set_xlim(-0.5, 23.5); ax.set_xticks([0, 6, 12, 18, 23]); ax.set_xlabel("Hour ending (MST)"); ax.set_ylabel("Share of pair-hours"); label(ax, "b", -0.25)
ax = axs[2]; n_cols = [c for c in S.columns if c.startswith("n_")]
def minsupp(cfg): s = S[(S.config == cfg) & (S.regime == "stable")].set_index("pair")[n_cols].min(1); return s
u = minsupp("primary"); rr = pd.read_csv(RES / "restricted_support_check.csv").set_index("pair").stable   # all 19 pairs under the restriction
km = P[P.config == "primary"].set_index("pair").km
order = km.sort_values().index; x = np.arange(len(order))
ax.bar(x - 0.2, u.reindex(order), 0.4, color="0.6", label="All hours"); ax.bar(x + 0.2, rr.reindex(order), 0.4, color=COL["stable"], label="Common support")
ax.axhline(100, color="k", lw=0.6, ls=(0, (3, 2))); ax.set_yscale("log"); ax.set_ylim(40, 1500); ax.set_xticks(x, [p.replace("AMS ", "").replace("->", "→") for p in order], fontsize=5, rotation=90)
ax.set_xlabel("Station pair (ordered by separation)"); ax.set_ylabel("Min. complete-case hours\n(stable regime)")
ax.legend(frameon=False, loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=2, fontsize=5.6, handlelength=1.0, columnspacing=0.8); label(ax, "c", -0.3)
save(fig, "e17_meteorological_support")
print("figures written")
