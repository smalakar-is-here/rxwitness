# Summarize PREREG A11 outputs. Usage: python analyze_a11.py <results/a11/runs> <out_dir>
import sys, glob, os
import pandas as pd, numpy as np
src, out = sys.argv[1], sys.argv[2]
sw = pd.concat([pd.read_csv(f) for f in glob.glob(f"{src}/a11_*/results/*_a11_sweep.csv") if "probe" not in f])
sw["delta"] = sw.delta.astype(str)
num = [c for c in ("auroc", "tpr", "fpr", "fpr_test") if c in sw]
S = sw.groupby(["scen", "method", "delta"])[num].agg(["mean", "std"]).reset_index()
S.columns = ["_".join(c).strip("_") for c in S.columns]
S.to_csv(f"{out}/a11_summary_sweep.csv", index=False)
co = pd.concat([pd.read_csv(f) for f in glob.glob(f"{src}/a11_*/results/*_a11_colluders.csv") if "probe" not in f])
C = co.groupby(["scen", "mode", "delta", "colluders"]).mean(numeric_only=True).drop(columns="seed").reset_index()
C.to_csv(f"{out}/a11_summary_colluders.csv", index=False)
B = []
for f in glob.glob(f"{src}/a11_*/results/*_a11_bound_raw.csv"):
    if "probe" in f: continue
    b = pd.read_csv(f)
    g = b.groupby(["scen", "seed", "f", "delta"]).agg(pred=("pred_evade_pb", "mean"), obs=("obs_evade", "mean")).reset_index()
    g["abs_err"] = (g.pred - g.obs).abs(); B.append(g)
B = pd.concat(B)
M = B.groupby(["scen", "f"]).agg(mae=("abs_err", "mean"), max_err=("abs_err", "max"), mean_signed=("pred", "mean")).reset_index()
M["mean_signed"] = B.assign(d=B.pred - B.obs).groupby(["scen", "f"]).d.mean().values
B.to_csv(f"{out}/a11_bound_by_delta.csv", index=False); M.to_csv(f"{out}/a11_summary_bound.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print(S[S.method.isin(["rxw", "gbdt_rcv"])].pivot_table(index=["method", "delta"], columns="scen", values="tpr_mean").round(3))
print(S[S.method.isin(["rxw", "gbdt_rcv"]) & (S.delta == "all")][["scen", "method", "auroc_mean", "tpr_mean", "fpr_mean"]].round(3))
print(S[S.method.str.startswith("count")].pivot_table(index=["method", "delta"], columns="scen", values="tpr_mean").round(3).loc[["count_f0", "count_f1"]])
print(S[S.method.str.startswith("count") & (S.delta == "5")][["scen", "method", "fpr_test_mean"]].round(4))
print(M.round(4))
print(C.round(3).to_string())
