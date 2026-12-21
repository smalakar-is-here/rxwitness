# Summarize PREREG A12 (trimmed learner, bound p(d) source) and A12c (A11 with seeds 0-4).
# Usage: python analyze_a12.py <results_dir>   (expects a12/runs/a12_*, a11/runs/a11_*, a12/runs/a11s34_*)
import sys, glob
import pandas as pd, numpy as np
R = sys.argv[1]; pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
def cat(pat): return pd.concat([pd.read_csv(f) for f in glob.glob(pat) if "probe" not in f])
# (a) trimmed learner
sw = cat(f"{R}/a12/runs/a12_*/results/*_a12_sweep.csv"); sw["delta"] = sw.delta.astype(str)
S = sw.groupby(["scen", "method", "delta"])[["auroc", "tpr", "fpr"]].agg(["mean", "std"]).reset_index()
S.columns = ["_".join(c).strip("_") for c in S.columns]; S.to_csv(f"{R}/a12_summary_sweep.csv", index=False)
co = cat(f"{R}/a12/runs/a12_*/results/*_a12_colluders.csv")
C = co.groupby(["scen", "method", "colluders"]).framing.agg(["mean", "std"]).reset_index(); C.to_csv(f"{R}/a12_summary_colluders.csv", index=False)
print(S[S.delta.isin(["all", "50", "100"])].pivot_table(index=["method", "delta"], columns="scen", values=["auroc_mean", "tpr_mean"]).round(3))
print(C.pivot_table(index=["method", "colluders"], columns="scen", values="mean").round(3))
# (b) bound with two p(d) sources
b = cat(f"{R}/a12/runs/a12_*/results/*_a12_bound_raw.csv")
g = b.groupby(["scen", "pd", "seed", "f", "delta"]).agg(pred=("pred_evade_pb", "mean"), obs=("obs_evade", "mean")).reset_index()
g["err"] = g.pred - g.obs
M = g.groupby(["scen", "pd", "f"]).agg(mae=("err", lambda e: e.abs().mean()), signed=("err", "mean")).reset_index()
M.to_csv(f"{R}/a12_summary_bound.csv", index=False)
print(M.pivot_table(index=["pd", "f"], columns="scen", values=["mae", "signed"]).round(4))
# (c) A11 seeds 0-4
sw5 = pd.concat([cat(f"{R}/a11/runs/a11_*/results/*_a11_sweep.csv"), cat(f"{R}/a12/runs/a11s34_*/results/*_a11_sweep.csv")]); sw5["delta"] = sw5.delta.astype(str)
co5 = pd.concat([cat(f"{R}/a11/runs/a11_*/results/*_a11_colluders.csv"), cat(f"{R}/a12/runs/a11s34_*/results/*_a11_colluders.csv")])
out = []
for nm, seeds in (("s012", [0, 1, 2]), ("s01234", [0, 1, 2, 3, 4])):
    s = sw5[sw5.seed.isin(seeds)]
    for m in ("rxw", "count_f1", "gbdt_rcv"):
        for sc, v in s[(s.method == m) & (s.delta == "50")].groupby("scen").tpr.mean().items(): out.append({"set": nm, "stat": f"{m}_tpr50", "scen": sc, "v": v})
    c = co5[co5.seed.isin(seeds) & (co5["mode"] == "framing") & (co5.colluders == 1)]
    for sc, v in c.groupby("scen").gbdt_rcv.mean().items(): out.append({"set": nm, "stat": "gbdt_frame_c1", "scen": sc, "v": v})
    for sc, v in c.groupby("scen").count_f1.mean().items(): out.append({"set": nm, "stat": "count_f1_frame_c1", "scen": sc, "v": v})
    print(nm, "seeds present:", sorted(s.seed.unique()))
O = pd.DataFrame(out).pivot_table(index=["stat", "scen"], columns="set", values="v"); O["diff"] = O.s01234 - O.s012
O.to_csv(f"{R}/a12c_seed_check.csv"); print(O.round(3)); print("max |diff|", round(O["diff"].abs().max(), 4))
