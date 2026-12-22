"""Publication redraw of the CupCarbon detection sweep (scientific-figure-making style)."""
import sys, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
PALETTE = {"blue_main": "#0F4D92", "red_strong": "#B64342", "teal": "#42949E"}
plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans", "sans-serif"], "font.size": 7,
    "axes.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "pdf.fonttype": 42, "svg.fonttype": "none", "xtick.major.width": 0.8, "ytick.major.width": 0.8})
src, out = sys.argv[1], sys.argv[2]
d = pd.read_csv(src); d = d[(d["mode"] == 0) & (d.status == "ok")]
col = {10: PALETTE["blue_main"], 30: PALETTE["red_strong"], 50: PALETTE["teal"]}
mk = {10: "o", 30: "s", 50: "^"}
fig, ax = plt.subplots(1, 2, figsize=(3.5, 1.75))
for (thr, sig), g in d.groupby(["thr_m", "ranging_sigma_m"]):
    g = g.sort_values("offset_m"); ls = "-" if sig == 0 else "--"
    kw = dict(color=col[thr], marker=mk[thr], ms=2.8, lw=1.1, ls=ls, mfc="white" if sig else col[thr], mew=0.8,
              label=f"{thr} m" if sig == 0 else None)
    ax[0].plot(g.offset_m, g.detecting_neighbours, **kw)
    ax[1].plot(g.offset_m, g.false_positive_nodes, **kw)
for a in ax:
    a.set_xscale("log"); a.set_xticks([10, 20, 50, 100, 200]); a.set_xticklabels(["10", "20", "50", "100", "200"])
    a.minorticks_off(); a.set_xlabel("claimed-position offset (m)")
ax[0].set_ylabel("neighbors flagging (of 8)"); ax[0].set_ylim(-0.3, 8.5); ax[0].set_yticks([0, 2, 4, 6, 8])
ax[1].set_ylabel("honest nodes flagged\n(of 24)", linespacing=0.95); ax[1].set_ylim(-0.6, 21)
ax[0].annotate("east side\nblind", xy=(200, 5), xytext=(95, 1.6), fontsize=6, ha="center",
               arrowprops=dict(arrowstyle="->", lw=0.6, color="0.3"), color="0.3")
h = [plt.Line2D([], [], color=col[t], marker=mk[t], ms=2.8, lw=1.1, label=f"thr {t} m") for t in (10, 30, 50)]
h += [plt.Line2D([], [], color="0.3", lw=1.1, ls="-", label="σ = 0 m"), plt.Line2D([], [], color="0.3", lw=1.1, ls="--", label="σ = 5 m")]
fig.legend(handles=h, loc="upper center", ncol=5, fontsize=6, handlelength=1.6, columnspacing=0.9, bbox_to_anchor=(0.5, 1.0))
fig.tight_layout(pad=0.3, rect=(0, 0, 1, 0.87), w_pad=1.2)
for ext in ("pdf", "png"): fig.savefig(f"{out}.{ext}", dpi=300)
