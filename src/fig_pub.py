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
fig, axs = plt.subplots(1, 2, figsize=(3.5, 1.9), gridspec_kw={"width_ratios": [1, 1.15]})
ax = axs[0]
for sc, ls, lab in (("highway", "-", "highway"), ("urban", "--", "urban")):
    for m, mn, c, mk in ME:
        y = [g(S2, f"ng_{sc}_2", m), g(S7, f"ng_{sc}_7", m)]
        ax.plot([0, 1], y, ls=ls, color=c, marker=mk, ms=3, lw=1, label=mn if sc == "highway" else None)
ax.axhline(0.5, color=GREY, lw=0.6, ls=":")
ax.set_xticks([0, 1]); ax.set_xticklabels(["2 AM\n(2–3 rx/msg)", "7 AM\n(43–57 rx/msg)"]); ax.set_xlim(-0.25, 1.25)
ax.set_ylim(0.2, 1.0); ax.set_ylabel("AUROC, const. pos. offset"); ax.set_title("(a) traffic density", fontsize=7, loc="left")
ax.plot([], [], color="k", ls="-", lw=1, label="highway"); ax.plot([], [], color="k", ls="--", lw=1, label="urban")
ax.legend(frameon=False, fontsize=5.2, loc="lower center", ncol=2, handlelength=1.6, columnspacing=0.6, borderaxespad=0.1)

ax = axs[1]
cells = [("rxw-a9-a3-highway-2", "_a3_main.csv", "dataset:constantPositionOffset", "rxw", "a3ref", "RxW, const. off.\n(hw, A3-ref)", BLUE, "o"),
         ("rxw-a9-a3-urban-2", "_a3_main.csv", "dataset:randomPositionOffset", "rxw", "a3ref", "RxW, rand. off.\n(urban, A3-ref)", TEAL, "s"),
         ("rxw-a9-highway-2-suddenstop", "_main.csv", "dataset:suddenStop", "lgbm", None, "LightGBM, sudden\nstop (hw)", RED, "^")]
rows = []
for k, suf, fm, m, proto, lab, c, mk in cells:
    f = [x for x in glob.glob(f"{R}/kaggle/{k}/results/*{suf}") if (suf != "_main.csv" or "_a3_" not in x)][0]
    d = pd.read_csv(f); d = d[(d.family == fm) & (d.method == m) & (d.subset == "all")]
    if proto: d = d[d.protocol == proto]
    ax.scatter(d.auroc, d.tpr, s=12, color=c, marker=mk, label=lab, zorder=3, edgecolor="white", linewidth=0.4)
    rows.append(d.assign(cell=lab.replace("\n", " "))[["cell", "seed", "auroc", "tpr", "fpr"]])
pd.concat(rows).to_csv(f"{R}/fig_dense_seeds_panel_b.csv", index=False)
ax.set_xlabel("AUROC (per seed)"); ax.set_ylabel("TPR at 1% val. FPR (per seed)"); ax.set_ylim(-0.03, 1.0)
ax.set_title("(b) five seeds", fontsize=7, loc="left"); ax.legend(frameon=False, fontsize=5.2, loc="center right", bbox_to_anchor=(1.02, 0.5), handletextpad=0.2)
fig.tight_layout(w_pad=0.6); fig.savefig(f"{OUT}/fig_dense_seeds.pdf"); fig.savefig(f"{OUT}/fig_dense_seeds.png", dpi=200); plt.close(fig)
print("figures done")
