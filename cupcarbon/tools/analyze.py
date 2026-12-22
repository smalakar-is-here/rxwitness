"""Summaries from the CupCarbon runs: sweep plot + drift time-to-detection table."""
import csv
import glob
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RES = os.path.join(ROOT, "results")


def sweep_plot():
    rows = list(csv.DictReader(open(os.path.join(RES, "detection_sweep.csv"), encoding="utf-8")))
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
    for sig, ls in (("0", "-"), ("5", "--")):
        for thr, c in (("10", "#1b9e77"), ("30", "#d95f02"), ("50", "#7570b3")):
            r = sorted([x for x in rows if x["mode"] == "0" and x["thr_m"] == thr and x["ranging_sigma_m"] == sig],
                       key=lambda x: float(x["offset_m"]))
            if not r:
                continue
            off = [float(x["offset_m"]) for x in r]
            lab = "thr=%s m, σ=%s m" % (thr, sig)
            ax[0].plot(off, [int(x["detecting_neighbours"]) for x in r], ls, marker="o", color=c, label=lab)
            ax[1].plot(off, [int(x["false_positive_nodes"]) for x in r], ls, marker="o", color=c, label=lab)
    for a, yl in zip(ax, ("neighbours of attacker flagging it (of 8)", "honest nodes wrongly flagged (of 24)")):
        a.set_xscale("log")
        a.set_xlabel("attacker position offset (m)")
        a.set_ylabel(yl)
        a.grid(alpha=.3)
    ax[0].legend(fontsize=7)
    fig.tight_layout()
    out = os.path.join(ROOT, "snapshots", "plot_detection_sweep.png")
    fig.savefig(out, dpi=200)
    print("saved", out)


def drift_table(tag):
    """First time each honest node flagged the attacker + attacker offset at that time."""
    d = os.path.join(RES, tag)
    att = None
    offs = []
    for fn in glob.glob(os.path.join(d, "S*.txt")):
        for ln in open(fn, encoding="utf-8", errors="replace"):
            p = ln.split()
            if p and p[0] == "B":
                att = int(p[2])
                offs.append((float(p[1]), float(p[3])))
    offs.sort()
    first = {}
    for fn in glob.glob(os.path.join(d, "S*.txt")):
        for ln in open(fn, encoding="utf-8", errors="replace"):
            p = ln.split()
            if p and p[0] == "R" and p[7] == "SUSPECT" and int(float(p[3])) == att:
                first.setdefault(int(p[2]), float(p[1]))
    rows = []
    for nid, t in sorted(first.items(), key=lambda kv: kv[1]):
        o = max([v for (tt, v) in offs if tt <= t] or [0])
        rows.append((nid, round(t, 2), o))
    out = os.path.join(RES, tag, "first_detection.csv")
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["node", "first_flag_time_s", "attacker_offset_at_that_time_m"])
        w.writerows(rows)
    print(tag, rows[:10])
    return rows


if __name__ == "__main__":
    if os.path.exists(os.path.join(RES, "detection_sweep.csv")):
        sweep_plot()
    for tag in ("A_static_const", "B_static_random", "C_static_drift", "D_mobile_drift"):
        if os.path.isdir(os.path.join(RES, tag)):
            drift_table(tag)
