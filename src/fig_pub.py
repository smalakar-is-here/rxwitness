# Publication figures for the TIFS manuscript, drawn only from synced CSVs (light, local).
# Usage: python fig_pub.py <rxwitness_dir> <out_figures_dir>
#   fig_inflation.pdf : protocol inflation (results/inflation.csv)
#   fig_dense_seeds.pdf : (a) 2 AM vs 7 AM AUROC on the constant offset (summary_all.csv, a8_summary_main.csv)
#                         (b) per-seed TPR at the 1% threshold vs per-seed AUROC (kaggle/rxw-a9-* raw CSVs)
import sys, glob, os
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

B, OUT = sys.argv[1], sys.argv[2]; R = f"{B}/results"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"], "font.size": 7,
                     "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "legend.fontsize": 6.5,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6, "pdf.fonttype": 42})
BLUE, RED, TEAL, GREY, LBLUE, LRED = "#1f5fa8", "#c0392b", "#2a9d8f", "#7f7f7f", "#9dbbe0", "#ebaaa3"

# ---------------- inflation ----------------
I = pd.read_csv(f"{R}/inflation.csv")
p = I.label.str.split("\n", expand=True); I["scen"], I["att"], I["m"] = p[0], p[1], p[2]
ATT = [("constantPosi", "Const. pos.\noffset"), ("positionMirr", "Mirroring"), ("suddenStop", "Sudden\nstop"),
       ("randomPositi", "Random pos.\noffset"), ("constantSpee", "Const. speed\noffset")]
fig, axs = plt.subplots(1, 2, figsize=(7.16, 2.0), sharey=True)
w = 0.2
for ax, sc, ttl in zip(axs, ("highway_2", "urban_2"), ("(a) highway_2", "(b) urban_2")):
    x = np.arange(len(ATT))
    for j, (m, mn, cl, cd) in enumerate((("lgbm", "LightGBM", LBLUE, BLUE), ("xgb", "XGBoost", LRED, RED))):
        s = I[(I.scen == sc) & (I.m == m)].set_index("att")
        ax.bar(x + (2 * j - 1.5) * w, [s.loc[a, "random"] for a, _ in ATT], w, color=cl, label=f"{mn}, random split + count/ID")
        ax.bar(x + (2 * j - 0.5) * w, [s.loc[a, "lf"] for a, _ in ATT], w, color=cd, label=f"{mn}, leakage-free")
    ax.axhline(0.5, color=GREY, lw=0.6, ls=":"); ax.text(-0.45, 0.505, "chance", fontsize=6, color=GREY, ha="left", va="bottom")
    ax.set_xticks(x); ax.set_xticklabels([l for _, l in ATT]); ax.set_ylim(0.4, 1.02); ax.set_title(ttl, fontsize=7, loc="left")
axs[0].set_ylabel("AUROC")
h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, ncol=4, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.04))
fig.tight_layout(rect=(0, 0, 1, 0.9)); fig.savefig(f"{OUT}/fig_inflation.pdf"); fig.savefig(f"{OUT}/fig_inflation.png", dpi=200); plt.close(fig)

# ---------------- dense traffic + seeds ----------------
S2 = pd.read_csv(f"{R}/summary_all.csv"); S7 = pd.read_csv(f"{R}/a8_summary_main.csv")
fam = "dataset:constantPositionOffset"
def g(df, sc, m):
    r = df[(df.scen == sc) & (df.family == fam) & (df.method == m) & ((df.subset == "all") if "subset" in df else True)]
    return float(r.auroc.iloc[0])
ME = [("rxw", "RxWitness", BLUE, "o"), ("gbdt_rcv", "GBDT+rcv-dist", TEAL, "s"), ("lgbm", "LightGBM", RED, "^")]
fig, axs = plt.subplots(1, 2, figsize=(3.5, 2.35), gridspec_kw={"width_ratios": [1, 1.15]})
ax = axs[0]
for sc, ls, lab in (("highway", "-", "highway"), ("urban", "--", "urban")):
    for m, mn, c, mk in ME:
        y = [g(S2, f"ng_{sc}_2", m), g(S7, f"ng_{sc}_7", m)]
        ax.plot([0, 1], y, ls=ls, color=c, marker=mk, ms=3, lw=1, label=mn if sc == "highway" else None)
ax.axhline(0.5, color=GREY, lw=0.6, ls=":")
ax.set_xticks([0, 1]); ax.set_xticklabels(["2 AM\n(2–3 rx/msg)", "7 AM\n(43–57 rx/msg)"]); ax.set_xlim(-0.25, 1.25)
ax.set_ylim(0.2, 1.0); ax.set_ylabel("AUROC, const. pos. offset"); ax.set_title("(a) traffic density", fontsize=7, loc="left")
ax.plot([], [], color="k", ls="-", lw=1, label="highway"); ax.plot([], [], color="k", ls="--", lw=1, label="urban")
ax.legend(frameon=False, fontsize=5.2, loc="upper center", bbox_to_anchor=(0.42, -0.24), ncol=2, handlelength=1.6, columnspacing=0.6)

ax = axs[1]
cells = [("rxw-a9-a3-highway-2", "_a3_main.csv", "dataset:constantPositionOffset", "rxw", "a3ref", "RxW, const. offset (hw, A3-ref)", BLUE, "o"),
         ("rxw-a9-a3-urban-2", "_a3_main.csv", "dataset:randomPositionOffset", "rxw", "a3ref", "RxW, rand. offset (urban, A3-ref)", TEAL, "s"),
         ("rxw-a9-highway-2-suddenstop", "_main.csv", "dataset:suddenStop", "lgbm", None, "LightGBM, sudden stop (hw)", RED, "^")]
rows = []
for k, suf, fm, m, proto, lab, c, mk in cells:
    f = [x for x in glob.glob(f"{R}/kaggle/{k}/results/*{suf}") if (suf != "_main.csv" or "_a3_" not in x)][0]
    d = pd.read_csv(f); d = d[(d.family == fm) & (d.method == m) & (d.subset == "all")]
    if proto: d = d[d.protocol == proto]
    ax.scatter(d.auroc, d.tpr, s=12, color=c, marker=mk, label=lab, zorder=3, edgecolor="white", linewidth=0.4)
    rows.append(d.assign(cell=lab.replace("\n", " "))[["cell", "seed", "auroc", "tpr", "fpr"]])
pd.concat(rows).to_csv(f"{R}/fig_dense_seeds_panel_b.csv", index=False)
ax.set_xlabel("AUROC (per seed)"); ax.set_ylabel("TPR at 1% val. FPR (per seed)"); ax.set_ylim(-0.03, 1.0)
ax.set_title("(b) five seeds", fontsize=7, loc="left"); ax.legend(frameon=False, fontsize=5.2, loc="upper center", bbox_to_anchor=(0.45, -0.24), handletextpad=0.2)
fig.tight_layout(w_pad=0.6); fig.savefig(f"{OUT}/fig_dense_seeds.pdf"); fig.savefig(f"{OUT}/fig_dense_seeds.png", dpi=200); plt.close(fig)
print("figures done")

# ---------------- figures previously drawn on the VM by analyze.py (redrawn here in the same style, TrueType fonts) ----------------
import json
MS = [("rxw", "RxWitness", BLUE, "o", 1.4), ("fused", "RxW+GBDT", "#6a3d9a", "D", 1.0), ("vote", "Neighbor vote", "#e6a817", "v", 0.9),
      ("gbdt_rcv", "GBDT+rcv-dist", TEAL, "s", 0.9), ("lgbm", "LightGBM", RED, "^", 0.9), ("lstm", "LSTM", "#8c564b", "<", 0.9),
      ("pampos", "PAMPOS-style", GREY, ">", 0.9)]
A = pd.read_csv(f"{R}/summary_all.csv")
# offset sweep, highway_2
S = A[(A.scen == "ng_highway_2") & (A.family == "offset") & A.subset.str.startswith("offset=")].copy()
S["d"] = S.subset.str.split("=").str[1].astype(float)
fig, ax = plt.subplots(figsize=(3.5, 2.2))
for m, mn, c, mk, lw in MS:
    s = S[S.method == m].sort_values("d")
    if not len(s): continue
    if m == "rxw":
        ax.fill_between(s.d, s.tpr_lo, s.tpr_hi, color=c, alpha=0.15, lw=0)
    ax.plot(s.d, s.tpr, color=c, marker=mk, ms=2.8, lw=lw, label=mn)
ax.axhline(0.01, color=GREY, lw=0.6, ls=":")
ax.set_xscale("log"); ax.set_xticks([5, 10, 20, 50, 100, 200, 300]); ax.set_xticklabels(["5", "10", "20", "50", "100", "200", "300"])
ax.set_xlabel("offset $\\delta$ (m)"); ax.set_ylabel("TPR at 1% val. FPR"); ax.set_ylim(-0.02, 1.0)
ax.legend(frameon=False, ncol=2, fontsize=5.6, loc="upper left", handlelength=1.6, columnspacing=0.8)
fig.tight_layout(); fig.savefig(f"{OUT}/fig_offset_sweep_ng_highway_2.pdf"); plt.close(fig)

# ROC, official constant offset, highway_2
RJ = json.load(open(f"{R}/raw/ng_highway_2_ds/ng_highway_2_roc.json"))
fig, ax = plt.subplots(figsize=(3.5, 2.4))
for m, mn, c, mk, lw in MS + [("catch", "CaTCH-style", "#17becf", "x", 0.9), ("art", "ART", "#bcbd22", "+", 0.9)]:
    k = f"dataset:constantPositionOffset|{m}"
    if k not in RJ: continue
    fp, tp = RJ[k]; ax.plot(np.maximum(fp, 1e-4), tp, color=c, lw=lw, label=mn)
ax.plot([1e-4, 1], [1e-4, 1], color=GREY, lw=0.5, ls="--")
ax.axvline(0.01, color=GREY, lw=0.6, ls=":"); ax.set_xscale("log"); ax.set_xlim(1e-4, 1); ax.set_ylim(0, 1.0)
ax.set_xlabel("FPR (test, log scale)"); ax.set_ylabel("TPR"); ax.legend(frameon=False, fontsize=5.6, ncol=1, loc="upper left")
fig.tight_layout(); fig.savefig(f"{OUT}/fig_roc_ng_highway_2_dataset_constantPositionOffset.pdf"); plt.close(fig)

# bound vs empirical, highway_2, simulator channel
Bd = pd.read_csv(f"{R}/bound_vs_empirical.csv"); Bd = Bd[(Bd.src == "ng_highway_2") & (Bd.sigma == -1) & (Bd.delta > 0)]
fig, ax = plt.subplots(figsize=(3.5, 2.2)); cols = plt.cm.viridis(np.linspace(0, 0.85, 4))
for f_, c in zip(range(4), cols):
    s = Bd[Bd.f == f_].sort_values("delta")
    ax.plot(s.delta, s.pred, color=c, ls="--", lw=1)
    ax.errorbar(s.delta, s.obs, yerr=[s.obs - s.obs_lo, s.obs_hi - s.obs], color=c, marker="o", ms=2.5, lw=0, elinewidth=0.7, label=f"$f={f_}$")
    ax.plot(s.delta, s.disk1d, color=c, ls=":", lw=0.7)
ax.set_xscale("log"); ax.set_xlabel("offset $\\delta$ (m)"); ax.set_ylabel("P[evade] under $C_f$"); ax.set_ylim(-0.02, 1.02)
ax.plot([], [], color="k", ls="--", lw=1, label="T2 prediction"); ax.plot([], [], color="k", ls=":", lw=0.7, label="1-D disk bound"); ax.plot([], [], color="k", marker="o", ms=2.5, lw=0, label="observed (95% CI)")
ax.legend(frameon=False, fontsize=5.6, ncol=2, loc="lower left")
fig.tight_layout(); fig.savefig(f"{OUT}/fig_bound_ng_highway_2_s-1.pdf"); plt.close(fig)

# colluders, highway_2
Cd = pd.read_csv(f"{R}/colluders.csv"); Cd = Cd[Cd.src == "ng_highway_2"]
fig, axs = plt.subplots(1, 2, figsize=(3.5, 2.15))
for d, c in ((50, BLUE), (100, RED)):
    s = Cd[(Cd["mode"] == "evasion") & (Cd.delta == d)].sort_values("f_trim")
    axs[0].plot(s.f_trim, s.count_rule, color=c, marker="s", ms=2.8, lw=1, label=f"count rule, $\\delta$={d} m")
    axs[0].plot(s.f_trim, s.rate, color=c, marker="o", ms=2.8, lw=0.8, ls="--", label=f"trimmed, $\\delta$={d} m")
axs[0].set_xlabel("tolerance $f$"); axs[0].set_ylabel("evasion rate"); axs[0].set_ylim(-0.02, 1.05); axs[0].set_title("(a) evasion", fontsize=7, loc="left")
axs[0].legend(frameon=False, fontsize=5, loc="upper center", bbox_to_anchor=(0.42, -0.34), ncol=2, handlelength=1.8, columnspacing=0.6)
for f_, c in zip(range(4), cols):
    s = Cd[(Cd["mode"] == "framing") & (Cd.f_trim == f_)].sort_values("colluders")
    axs[1].plot(s.colluders, s.count_rule, color=c, marker="o", ms=2.8, lw=1, label=f"$f={f_}$")
axs[1].set_xlabel("framing colluders $c$"); axs[1].set_ylabel("honest sender flagged"); axs[1].set_ylim(-0.02, 1.05)
axs[1].set_title("(b) framing, count rule", fontsize=7, loc="left"); axs[1].legend(frameon=False, fontsize=5, loc="upper center", bbox_to_anchor=(0.5, -0.34), ncol=2, handlelength=1.8, columnspacing=0.8)
fig.tight_layout(w_pad=0.5); fig.savefig(f"{OUT}/fig_colluder_ng_highway_2.pdf"); plt.close(fig)

# overhead
O = pd.read_csv(f"{R}/overhead.csv").set_index("src")
rows = [("highway, 2 AM", O.loc["ng_highway_2_ds"]), ("urban, 2 AM", O.loc["ub2_stress_v2"])]
for sc, lab in (("highway_7", "highway, 7 AM"), ("urban_7", "urban, 7 AM")):
    rows.append((lab, pd.Series(json.load(open(glob.glob(f"{R}/a8/runs/ng_{sc}_cpo/results/*overhead.json")[0])))))
fig, ax = plt.subplots(figsize=(3.5, 1.9)); x = np.arange(len(rows))
for i, (c, lab, cl) in enumerate((("bloom_bytes_fp1pct_mean", "Bloom 1%, mean", LBLUE), ("bloom_bytes_fp1pct_p95", "Bloom 1%, p95", BLUE), ("hash32_bytes_p95", "32-bit hashes, p95", RED))):
    ax.bar(x + (i - 1) * 0.26, [r[c] for _, r in rows], 0.26, color=cl, label=lab)
ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels([l for l, _ in rows]); ax.set_ylabel("bytes per 1-s beacon")
ax.legend(frameon=False, fontsize=5.6, loc="upper left")
fig.tight_layout(); fig.savefig(f"{OUT}/fig_overhead.pdf"); plt.close(fig)
print("vm figures redrawn")

# ---------------- witness-density sweep (A13) ----------------
# results/a13_summary_sweep.csv: per scenario x keep x method x delta, means over 5 seeds (auroc_sd = seed SD)
D13 = pd.read_csv(f"{R}/a13_summary_sweep.csv"); D13["delta"] = D13.delta.astype(str)
fig, axs = plt.subplots(1, 2, figsize=(3.5, 2.0))
LS = {"highway_7": ("-", "o", "highway"), "urban_7": ("--", "s", "urban")}
for sc, (ls, mk, nm) in LS.items():
    for m, c, lab in (("rxw", BLUE, "RxWitness"), ("gbdt_rcv", RED, "GBDT+rcv-dist")):
        d = D13[(D13.scen == sc) & (D13.method == m) & (D13.delta == "all")].sort_values("rpm")
        axs[0].plot(d.rpm, d.auroc, ls=ls, marker=mk, ms=2.5, lw=0.9, color=c, label=f"{lab}, {nm}")
        axs[0].fill_between(d.rpm, d.auroc - d.auroc_sd, d.auroc + d.auroc_sd, color=c, alpha=0.12, lw=0)
    for m, c in (("count_f1", TEAL), ("rxw", BLUE), ("gbdt_rcv", RED)):
        d = D13[(D13.scen == sc) & (D13.method == m) & (D13.delta == "50")].sort_values("keep")
        x = D13[(D13.scen == sc) & (D13.method == "rxw") & (D13.delta == "all")].sort_values("keep").rpm.values
        axs[1].plot(x, d.tpr, ls=ls, marker=mk, ms=2.5, lw=0.9, color=c)
for ax in axs:
    ax.set_xscale("log"); ax.set_xticks([2, 5, 10, 20, 50]); ax.set_xticklabels(["2", "5", "10", "20", "50"])
    ax.set_xlabel("Receivers per message")
axs[0].set_ylabel("AUROC (rigid offset)"); axs[0].set_title("(a) ranking", fontsize=7, loc="left")
axs[1].set_ylabel("TPR at $\\delta=50$ m"); axs[1].set_title("(b) detection at 50 m", fontsize=7, loc="left")
from matplotlib.lines import Line2D
hd = [Line2D([], [], color=BLUE, lw=0.9, label="RxWitness"), Line2D([], [], color=RED, lw=0.9, label="GBDT+rcv-dist"),
      Line2D([], [], color=TEAL, lw=0.9, label="count rule, $f=1$"), Line2D([], [], color=GREY, ls="-", marker="o", ms=2.5, lw=0.9, label="highway (7 AM)"),
      Line2D([], [], color=GREY, ls="--", marker="s", ms=2.5, lw=0.9, label="urban (7 AM)")]
fig.legend(handles=hd, ncol=3, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.0), fontsize=6, handlelength=1.8, columnspacing=0.8)
fig.tight_layout(rect=(0, 0, 1, 0.80), w_pad=0.8); fig.savefig(f"{OUT}/fig_density.pdf"); fig.savefig(f"{OUT}/fig_density.png", dpi=250); plt.close(fig)
