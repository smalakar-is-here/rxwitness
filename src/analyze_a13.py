# Summarize PREREG A13 (witness-density sweep) and test its four predictions.
# Usage: python analyze_a13.py <results_dir>   (expects <results_dir>/a13/runs/a13_<scen>_k<keep>/results/*)
import sys, glob
import pandas as pd, numpy as np
from scipy.stats import spearmanr
R = sys.argv[1]; pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
def cat(p): return pd.concat([pd.read_csv(f) for f in glob.glob(p)])
sw = cat(f"{R}/a13/runs/a13_*_k*/results/*_a13_*_sweep.csv"); sw["delta"] = sw.delta.astype(str)
co = cat(f"{R}/a13/runs/a13_*_k*/results/*_a13_*_colluders.csv")
bd = cat(f"{R}/a13/runs/a13_*_k*/results/*_a13_*_bound_raw.csv")
S = sw.groupby(["scen", "keep", "method", "delta"]).agg(rpm=("rcv_per_msg", "mean"), auroc=("auroc", "mean"), tpr=("tpr", "mean"),
                                                      fpr=("fpr", "mean"), auroc_sd=("auroc", "std"), n_seeds=("seed", "nunique")).reset_index()
S.to_csv(f"{R}/a13_summary_sweep.csv", index=False)
C = co.groupby(["scen", "keep", "colluders"]).mean(numeric_only=True).drop(columns="seed").reset_index(); C.to_csv(f"{R}/a13_summary_colluders.csv", index=False)
g = bd.groupby(["scen", "keep", "seed", "f", "delta"]).agg(p=("pred_evade_pb", "mean"), o=("obs_evade", "mean")).reset_index(); g["e"] = g.p - g.o
B = g.groupby(["scen", "keep", "f"]).agg(mae=("e", lambda x: x.abs().mean()), signed=("e", "mean")).reset_index(); B.to_csv(f"{R}/a13_summary_bound.csv", index=False)
a = S[S.delta == "all"].pivot_table(index=["scen", "keep"], columns="method", values=["auroc", "tpr", "rpm"])
a.columns = ["_".join(c) for c in a.columns]; a["gap"] = a.auroc_gbdt_rcv - a.auroc_rxw
t50 = S[(S.delta == "50")].pivot_table(index=["scen", "keep"], columns="method", values="tpr")
b0 = B[B.f == 0].set_index(["scen", "keep"]).mae
fr = C[C.colluders == 1].set_index(["scen", "keep"])
T = pd.DataFrame({"rcv_per_msg": a.rpm_rxw, "auroc_rxw": a.auroc_rxw, "auroc_gbdt": a.auroc_gbdt_rcv, "gap": a.gap, "tpr_rxw": a.tpr_rxw, "tpr_gbdt": a.tpr_gbdt_rcv,
                  "tpr50_rxw": t50.rxw, "tpr50_gbdt": t50.gbdt_rcv, "tpr50_count_f1": t50.count_f1, "bound_mae_f0": b0,
                  "frame_c1_gbdt": fr.gbdt_rcv, "frame_c1_count_f1": fr.count_f1})
T.to_csv(f"{R}/a13_table.csv"); print(T.round(3).to_string())
print("seeds per cell:", S.n_seeds.min(), "-", S.n_seeds.max())
# predictions
r1 = spearmanr(T.rcv_per_msg, T.gap); print(f"P(i) Spearman(rcv/msg, AUROC gap) = {r1.correlation:.3f} p={r1.pvalue:.3g}")
for sc, d in T.groupby(level=0): print("  sign change", sc, bool((d.gap > 0).any() and (d.gap < 0).any()), d.gap.round(3).tolist())
for sc, d in T.groupby(level=0): print("P(ii) monotone count f1 TPR50", sc, bool(np.all(np.diff(d.tpr50_count_f1.values) >= 0)), d.tpr50_count_f1.round(3).tolist())
r3 = spearmanr(T.rcv_per_msg, T.bound_mae_f0); print(f"P(iii) Spearman(rcv/msg, bound MAE f0) = {r3.correlation:.3f} p={r3.pvalue:.3g}")
print("P(iv) min gbdt framing c=1:", round(T.frame_c1_gbdt.min(), 3))
