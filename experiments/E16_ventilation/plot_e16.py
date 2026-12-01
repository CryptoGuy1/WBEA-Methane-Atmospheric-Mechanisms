"""E16 figures from archived results only (results/*.csv). Standardised CIs = archived coefficient CIs x the archived within-cell
predictor SD (a fixed scaling factor), in ppb. Exports PDF + SVG (vector, embedded fonts) and 600 dpi PNG from one figure object."""
import pathlib, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = pathlib.Path(__file__).resolve().parent; RES = HERE / "results"; FIG = HERE / "figures"; FIG.mkdir(exist_ok=True); MM = 1 / 25.4
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "legend.fontsize": 6.5,
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "pdf.fonttype": 42, "svg.fonttype": "none",
                     "mathtext.fontset": "dejavusans", "axes.spines.top": False, "axes.spines.right": False, "svg.hashsalt": "wbea-e16"})   # fixed SVG ids
INK = "#1F3B57"; GREY = "0.55"
def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf", metadata={"CreationDate": None, "ModDate": None})   # no timestamps: byte-reproducible
    fig.savefig(FIG / f"{name}.svg", metadata={"Date": None})
    fig.savefig(FIG / f"{name}.png", dpi=600, facecolor="white"); plt.close(fig)
def label(ax, s, x=-0.2, y=1.02): ax.text(x, y, f"({s})", transform=ax.transAxes, fontsize=8, fontweight="bold", va="bottom")
co = pd.read_csv(RES / "regional_coefficients.csv"); fit = pd.read_csv(RES / "regional_model_fit.csv"); con = pd.read_csv(RES / "regional_contrasts.csv")
blk = pd.read_csv(RES / "block_length_sensitivity.csv"); w10 = pd.read_csv(RES / "era5_10m_sensitivity.csv")
DEV = "development_2021_2025"

# ---------- Figure A: complementary meteorological associations (M4) and within-cell R^2 (M1-M4)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(180 * MM, 60 * MM), gridspec_kw=dict(width_ratios=[1.0, 1.1], wspace=0.72, left=0.15, right=0.975, bottom=0.2, top=0.9))
m4 = co[(co.period == DEV) & (co.model == "M4")].set_index("term")
terms = [("Sz", "Tower stability $S$"), ("lu", "log($U$ + 0.5)"), ("lb", "log BLH")]
for i, (t, lab) in enumerate(terms):
    r = m4.loc[t]; s = r.sd_absorbed_predictor * 1000                          # ppb per within-cell SD of the predictor
    a1.plot([r.ci_lo * s, r.ci_hi * s], [i, i], color=INK, lw=1.0); a1.plot(r.coef * s, i, "o", ms=4, color=INK)
a1.axvline(0, color="k", lw=0.6); a1.set_yticks(range(3), [t[1] for t in terms]); a1.invert_yaxis(); a1.set_ylim(2.6, -0.6)
a1.set_xlabel("ppb per within-cell SD of predictor (M4, 95% CI)"); fig.text(0.008, 0.95, "(a)", fontsize=8, fontweight="bold", va="top")
f = fit[fit.period == DEV].set_index("model")
mods = [("M1", "$S$ + log($U$ + 0.5)"), ("M2", "log VI*"), ("M3", "$S$ + log VI*"), ("M4", "$S$ + log($U$ + 0.5) + log BLH")]
for i, (m, lab) in enumerate(mods):
    a2.barh(i, f.loc[m, "r2_within"], color=INK if m == "M4" else ("0.45" if m == "M1" else "0.75"), height=0.6)
    a2.text(f.loc[m, "r2_within"] + 0.004, i, f"{f.loc[m, 'r2_within']:.4f}", va="center", fontsize=6.3)
inc = f.loc["M4", "r2_within"] - f.loc["M1", "r2_within"]
a2.annotate("", xy=(f.loc["M4", "r2_within"], 3.42), xytext=(f.loc["M1", "r2_within"], 3.42), arrowprops=dict(arrowstyle="<->", lw=0.7, color="k", shrinkA=0, shrinkB=0))
a2.text((f.loc["M4", "r2_within"] + f.loc["M1", "r2_within"]) / 2, 3.5, f"+{inc:.4f} (log BLH)", ha="center", va="top", fontsize=6.0)
a2.set_yticks(range(4), [f"{m}: {lab}" for m, lab in mods]); a2.invert_yaxis(); a2.set_ylim(3.75, -0.6); a2.set_xlim(0, 0.33)
a2.set_xlabel("Within-cell $R^2$ (development 2021–2025)"); fig.text(0.445, 0.95, "(b)", fontsize=8, fontweight="bold", va="top")
save(fig, "e16_meteorological_associations")

# ---------- Figure B: robustness of the BLH association (CH4 difference per doubling of BLH, ppb)
L = "BLH doubling effect (M4), ppb"
g = lambda df, p: df[(df.period == p) & (df.contrast == L)].iloc[0]
rows = [("Period", None), ("Development 2021–2025", g(con, DEV)), ("Jan–Sep 2021–2025", g(con, "jan_sep_2021_2025_pooled")), ("Jan–Sep 2026 (descriptive)", g(con, "jan_sep_2026")),
        ("Sensitivities", None), ("ERA5 10 m wind", g(w10, DEV)), ("7-day blocks", blk[(blk.block_days == 7) & (blk.contrast == L)].iloc[0]),
        ("30-day blocks", blk[(blk.block_days == 30) & (blk.contrast == L)].iloc[0])]
fig, ax = plt.subplots(figsize=(88 * MM, 64 * MM)); fig.subplots_adjust(left=0.40, right=0.96, bottom=0.19, top=0.97)
ax.axvline(0, color="k", lw=0.6); yt, yl = [], []
for i, (lab, r) in enumerate(rows):
    if r is None:
        ax.text(-0.02, i, lab, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=6.5, fontweight="bold"); continue
    ax.plot([r.ci_lo, r.ci_hi], [i, i], color=INK, lw=1.0); ax.plot(r.estimate, i, "o" if "2026" not in lab else "o", ms=3.8, color=INK, mfc="white" if "2026" in lab else INK)
    yt.append(i); yl.append(lab)
ax.set_yticks(yt, yl); ax.set_ylim(len(rows) - 0.5, -0.7); ax.set_xlim(-30, 2); ax.tick_params(axis="y", length=0)
ax.set_xlabel("CH$_4$ per doubling of BLH (ppb, 95% CI)")
rsd = fit[(fit.period == DEV) & (fit.model == "M4")].resid_sd.iloc[0] * 1000
ax.text(-15, 0, f"Residual SD (M4): {rsd:.0f} ppb", ha="center", va="center", fontsize=5.8, color="0.35")   # placed in the empty heading row
save(fig, "e16_blh_association_robustness")
print("E16 figures written")
