"""E17 figures (refined) and the combined E16-E17 candidate figure, generated only from saved results. E16 values are read
from the committed E16 results (branch research/e16-ventilation, commit 9fa6d77). Exports PDF + SVG (vector, embedded fonts)
and 600 dpi PNG from one figure object, at fixed journal widths."""
import io, json, pathlib, subprocess, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
HERE = pathlib.Path(__file__).resolve().parent; RES = HERE / "results"; FIG = HERE / "figures"; FIG.mkdir(exist_ok=True); MM = 1 / 25.4
ROOT = HERE.parents[1]; E16_COMMIT = "9fa6d77a5b1612225617e119bf03d9ac31dfcd95"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "legend.fontsize": 6.3,
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "pdf.fonttype": 42, "svg.fonttype": "none",
                     "mathtext.fontset": "dejavusans", "axes.spines.top": False, "axes.spines.right": False, "svg.hashsalt": "wbea-e17"})   # fixed SVG ids
COL = {"unstable": "#D55E00", "neutral": "#7F7F7F", "stable": "#0072B2"}; MK = {"unstable": "o", "neutral": "s", "stable": "^"}; INK = "#1F3B57"
R = pd.read_csv(RES / "regime_D_by_config.csv"); C = pd.read_csv(RES / "contrasts_by_config.csv"); P = pd.read_csv(RES / "pair_level.csv")
O = pd.read_csv(RES / "overlap_before_after_restriction.csv"); FD = pd.read_csv(RES / "figure_data_distributions.csv"); meta = json.load(open(RES / "run_meta.json"))
def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf", metadata={"CreationDate": None, "ModDate": None})   # no timestamps: byte-reproducible
    fig.savefig(FIG / f"{name}.svg", metadata={"Date": None})
    fig.savefig(FIG / f"{name}.png", dpi=600, facecolor="white"); plt.close(fig)
def plab(fig, x, y, s): fig.text(x, y, f"({s})", fontsize=8, fontweight="bold", va="top")
uc = lambda cfg: C[(C.config == cfg) & (C.contrast == "unstable - stable")].iloc[0]

# ---------- Figure A: (a) regime D (upper) and paired contrast (lower, own scale); (b) pair-level contrasts
fig = plt.figure(figsize=(180 * MM, 82 * MM))
gl = fig.add_gridspec(2, 1, left=0.075, right=0.33, bottom=0.11, top=0.92, height_ratios=[1.6, 1], hspace=0.55)
ax = fig.add_subplot(gl[0]); r = R[R.config == "primary"].set_index("regime")
for i, rg in enumerate(("unstable", "neutral", "stable")):
    row = r.loc[rg]; ax.errorbar(i, row.D, yerr=[[row.D - row.ci_lo], [row.ci_hi - row.D]], fmt=MK[rg], ms=4, color=COL[rg], capsize=2, elinewidth=0.9)
ax.set_xticks(range(3), ["Unstable", "Neutral", "Stable"]); ax.set_xlim(-0.6, 2.6); ax.set_ylim(0, 0.27); ax.set_ylabel("Pooled $D$ (95% CI)")
ax2 = fig.add_subplot(gl[1]); c = uc("primary")
ax2.axvline(0, color="k", lw=0.6); ax2.errorbar(c.estimate, 0, xerr=[[c.estimate - c.ci_lo], [c.ci_hi - c.estimate]], fmt="D", ms=4, color="k", capsize=2, elinewidth=0.9)
ax2.set_yticks([0], ["$\\Delta D$"]); ax2.set_ylim(-0.8, 0.8); ax2.set_xlabel("$\\Delta D = D_{\\mathrm{unstable}} - D_{\\mathrm{stable}}$ (95% CI)")
ax2.spines["left"].set_visible(False); ax2.tick_params(axis="y", length=0)
plab(fig, 0.005, 0.985, "a")
gr = fig.add_gridspec(1, 1, left=0.5, right=0.985, bottom=0.11, top=0.92); axb = fig.add_subplot(gr[0])
q = P[P.config == "primary"].sort_values("km").reset_index(drop=True); axb.axvline(0, color="k", lw=0.6)
for i, row in q.iterrows():
    axb.plot([row.dD_ci_lo, row.dD_ci_hi], [i, i], color="0.6", lw=0.8)
    axb.plot(row.dD_unstable_minus_stable, i, "o", ms=2.0 + 32 * row.weight, mfc="white", mec=INK, mew=0.8)
axb.set_yticks(range(len(q)), [f"AMS {p.split('->')[0].replace('AMS ', '')}–{p.split('->')[1].replace('AMS ', '')}  ({k:.1f} km)" for p, k in zip(q.pair, q.km)], fontsize=6.2)
axb.set_ylim(len(q) - 0.4, -0.6); axb.tick_params(axis="y", length=0)
axb.set_xlabel("Pair-level $\\Delta D$ (unadjusted 95% CI)")
for w in (0.02, 0.05, 0.10): axb.plot([], [], "o", ms=2.0 + 32 * w, mfc="white", mec=INK, mew=0.8, label=f"{w:.2f}")
axb.legend(title="Pooling weight", title_fontsize=6.0, frameon=False, loc="lower right", bbox_to_anchor=(1.0, 0.0), handletextpad=0.3, labelspacing=0.5)
plab(fig, 0.355, 0.985, "b"); save(fig, "e17_stability_directional_contrast")

# ---------- Figure B: robustness forest plot with group headings (no shading, no reference line)
rows = [("Uncertainty method", None), ("Primary: fixed weights, 19 pairs", "primary"), ("7-day blocks", "block_7d"), ("30-day blocks", "block_30d"),
        ("Estimand or population", None), ("Equal pair weights", "equal_pair_weights"), ("Regime-specific lag weights", "regime_specific_lag_weights"),
        ("Original network (25 of 27 pairs)", "network_27pair_comparison"), ("15 pairs, all hours", "B_15pairs_unrestricted"), ("15 pairs, common-support hours", "C_15pairs_restricted")]
fig, ax = plt.subplots(figsize=(88 * MM, 70 * MM)); fig.subplots_adjust(left=0.47, right=0.97, bottom=0.17, top=0.98)
ax.axvline(0, color="k", lw=0.6); yt, yl = [], []
for i, (lab, key) in enumerate(rows):
    if key is None:
        ax.text(-0.02, i, lab, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=6.5, fontweight="bold"); continue
    e = uc(key); prim = key == "primary"
    ax.plot([e.ci_lo, e.ci_hi], [i, i], color="k" if prim else INK, lw=1.0); ax.plot(e.estimate, i, "D" if prim else "o", ms=3.8, color="k" if prim else INK)
    yt.append(i); yl.append(lab)
ax.set_yticks(yt, yl); ax.set_ylim(len(rows) - 0.5, -0.7); ax.tick_params(axis="y", length=0)
ax.set_xlabel("$\\Delta D = D_{\\mathrm{unstable}} - D_{\\mathrm{stable}}$ (95% CI)"); save(fig, "e17_contrast_robustness")

# ---------- Figure C: what the restriction changes (15-pair population, before vs after)
fig, axs = plt.subplots(1, 3, figsize=(180 * MM, 64 * MM), gridspec_kw=dict(width_ratios=[1, 1, 1.05], wspace=0.5, left=0.085, right=0.985, bottom=0.2, top=0.86))
LS = {"before": dict(ls=(0, (2.5, 1.5)), lw=0.9, alpha=0.9), "after": dict(ls="-", lw=1.2)}
ax = axs[0]; w0, w1 = meta["abs_upar_window"]; ax.axvspan(w0, w1, color="0.93", zorder=0, lw=0)
for stage in ("before", "after"):
    for rg in ("unstable", "stable"):
        g = FD[(FD.stage == stage) & (FD.variable == "abs_upar") & (FD.regime == rg)]; x = np.r_[g.bin_lo.to_numpy()[:-1], 10.0]
        ax.step(x, g.share, where="post", color=COL[rg], **LS[stage])
ax.set_xlim(1, 8); ax.set_xlabel("$|u_{\\parallel}|$ (m s$^{-1}$)"); ax.set_ylabel("Share of pair-hours")
ax = axs[1]
for h in meta["overlap_hours"]: ax.axvspan(h - 0.5, h + 0.5, color="0.93", zorder=0, lw=0)
for stage in ("before", "after"):
    for rg in ("unstable", "stable"):
        g = FD[(FD.stage == stage) & (FD.variable == "hour") & (FD.regime == rg)]; ax.plot((g.bin_lo + 0.5).to_numpy(), g.share, color=COL[rg], **LS[stage])
ax.set_xlim(-0.5, 23.5); ax.set_xticks([0, 6, 12, 18, 23]); ax.set_xlabel("Hour ending (MST)"); ax.set_ylabel("Share of pair-hours")
hd = [Line2D([], [], color=COL["unstable"], lw=1.2, label="Unstable"), Line2D([], [], color=COL["stable"], lw=1.2, label="Stable"),
      Line2D([], [], color="0.3", **LS["before"], label="All hours"), Line2D([], [], color="0.3", **LS["after"], label="Common support")]
fig.legend(handles=hd, loc="upper center", bbox_to_anchor=(0.36, 0.995), ncol=4, frameon=False, handlelength=2.2, columnspacing=1.2)
ax = axs[2]; Ob = O[O.set == "both"]; order = [("hour", "Hour of day"), ("abs_upar", "$|u_{\\parallel}|$"), ("tau", "Transit time"), ("cos", "Alignment"), ("month", "Month")]
for i, (v, lab) in enumerate(order):
    b = Ob[(Ob.stage == "before") & (Ob.variable == v)].overlap_unstable_vs_stable.iloc[0]; a = Ob[(Ob.stage == "after") & (Ob.variable == v)].overlap_unstable_vs_stable.iloc[0]
    ax.annotate("", xy=(a, i), xytext=(b, i), arrowprops=dict(arrowstyle="-|>", lw=0.8, color="0.35", shrinkA=2, shrinkB=2, mutation_scale=7))
    ax.plot(b, i, "o", ms=3.6, mfc="white", mec="0.25"); ax.plot(a, i, "o", ms=3.6, color="0.25")
ax.set_yticks(range(len(order)), [o[1] for o in order]); ax.set_ylim(6.0, -0.6); ax.set_xlim(0.4, 1.02); ax.tick_params(axis="y", length=0)
ax.set_xlabel("Overlap, unstable vs stable"); ax.text(0.42, 4.75, "Open: all hours; filled: common support", fontsize=5.8, color="0.3", va="center")
nb = Ob[(Ob.stage == "before") & (Ob.variable == "hour")].iloc[0]; na = Ob[(Ob.stage == "after") & (Ob.variable == "hour")].iloc[0]
ax.text(0.42, 5.45, f"Retained pair-hours:\nunstable {100 * na.n_unstable / nb.n_unstable:.0f}%, stable {100 * na.n_stable / nb.n_stable:.0f}%", fontsize=5.8, color="0.3", va="center", linespacing=1.2)
for k, x in zip("abc", (0.005, 0.34, 0.675)): plab(fig, x, 0.93, k)
save(fig, "e17_meteorological_support")

# ---------- Combined candidate figure: E16 concentration association (a) and E17 directional-contrast sensitivity (b)
e16 = pd.read_csv(io.StringIO(subprocess.run(["git", "-C", str(ROOT), "show", f"{E16_COMMIT}:experiments/E16_ventilation/results/regional_contrasts.csv"], capture_output=True, text=True).stdout))
L = "BLH doubling effect (M4), ppb"
pa = [("Development 2021–2025", "development_2021_2025"), ("Jan–Sep 2021–2025", "jan_sep_2021_2025_pooled"), ("Jan–Sep 2026 (descriptive)", "jan_sep_2026")]
pb = [("Primary: fixed weights, 19 pairs", "primary"), ("Regime-specific lag weights", "regime_specific_lag_weights"), ("15 pairs, all hours", "B_15pairs_unrestricted"), ("15 pairs, common-support hours", "C_15pairs_restricted")]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(180 * MM, 58 * MM), gridspec_kw=dict(wspace=1.05, left=0.205, right=0.985, bottom=0.27, top=0.88))
a1.axvline(0, color="k", lw=0.6)
for i, (lab, p) in enumerate(pa):
    e = e16[(e16.period == p) & (e16.contrast == L)].iloc[0]; a1.plot([e.ci_lo, e.ci_hi], [i, i], color=INK, lw=1.0)
    a1.plot(e.estimate, i, "o", ms=4, color=INK, mfc="white" if "2026" in lab else INK)
a1.set_yticks(range(3), [x[0] for x in pa]); a1.set_ylim(2.6, -0.6); a1.set_xlim(-30, 2); a1.tick_params(axis="y", length=0)
a1.set_xlabel("Adjusted CH$_4$ anomaly difference\nper doubling of BLH (ppb, 95% CI)"); a1.set_title("Regional CH$_4$ anomaly (E16)", fontsize=7, loc="left")
a2.axvline(0, color="k", lw=0.6)
for i, (lab, k) in enumerate(pb):
    e = uc(k); a2.plot([e.ci_lo, e.ci_hi], [i, i], color="k" if k == "primary" else "#0072B2", lw=1.0); a2.plot(e.estimate, i, "D" if k == "primary" else "o", ms=3.8, color="k" if k == "primary" else "#0072B2")
a2.set_yticks(range(4), [x[0] for x in pb]); a2.set_ylim(3.6, -0.6); a2.tick_params(axis="y", length=0)
a2.set_xlabel("$\\Delta D = D_{\\mathrm{unstable}} - D_{\\mathrm{stable}}$ (95% CI)"); a2.set_title("Directional asymmetry contrast (E17)", fontsize=7, loc="left")
plab(fig, 0.005, 0.985, "a"); plab(fig, 0.53, 0.985, "b"); save(fig, "e16_e17_atmospheric_association_robustness")
print("E17 and combined figures written")
