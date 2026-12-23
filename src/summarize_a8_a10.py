# Rebuild a8_summary_main.csv, a8_summary_a3.csv and a10_summary.csv from run outputs (light aggregation).
# usage: python summarize_a8_a10.py <a8_runs_dir> <a10_runs_dir> <out_dir>
#   a8 runs: ng_{highway,urban}_7_{cpo,rpo}[_lstm]/results/*_main.csv and *_a3_main.csv
#   a10 runs: a10_<scen>/results/*_a10_main.csv
import sys, glob, os
import pandas as pd
A8, A10, OUT = sys.argv[1:4]
def scen_of(f): return "ng_" + os.path.basename(f).split("_a")[0].replace("ng_", "").split("_main")[0]
m = pd.concat([pd.read_csv(f).assign(scen=scen_of(f)) for f in glob.glob(f"{A8}/*/results/*_main.csv") if "_a3_" not in f])
m = m[m.family.str.startswith("dataset:") & ~m.method.str.startswith("DELONG")]
m = m.drop_duplicates(["scen", "family", "method", "seed"])
g = m.groupby(["scen", "family", "method"])
S = pd.DataFrame({"auroc": g.auroc.mean(), "auroc_sd": g.auroc.std(ddof=1).fillna(0.0), "tpr": g.tpr.mean(), "fpr": g.fpr.mean(), "n": g.seed.nunique()}).reset_index()
S.to_csv(f"{OUT}/a8_summary_main.csv", index=False)
a = pd.concat([pd.read_csv(f).assign(scen=scen_of(f)) for f in glob.glob(f"{A8}/*/results/*_a3_main.csv")])
a = a.drop_duplicates(["scen", "protocol", "family", "method", "seed"])
g = a.groupby(["scen", "protocol", "family", "method"])
S3 = pd.DataFrame({"auroc": g.auroc.mean(), "tpr": g.tpr.mean(), "tpr_sd": g.tpr.std(ddof=1), "fpr": g.fpr.mean(), "n": g.seed.nunique()}).reset_index()
S3.to_csv(f"{OUT}/a8_summary_a3.csv", index=False)
t = pd.concat([pd.read_csv(f).assign(scen=os.path.basename(f).replace("ng_", "").replace("_a10_main.csv", "")) for f in glob.glob(f"{A10}/*/results/*_a10_main.csv") if "probe" not in f])
t["att"] = t.family.str.replace("dataset:", "").map({"constantPositionOffset": "cpo", "randomPositionOffset": "rpo"}).fillna(t.family)
g = t.groupby(["att", "protocol", "method", "scen"])
T = pd.DataFrame({"auroc": g.auroc.mean(), "tpr": g.tpr.mean(), "tpr_sd": g.tpr.std(ddof=1), "fpr": g.fpr.mean(), "n": g.seed.nunique()}).reset_index()
T.to_csv(f"{OUT}/a10_summary.csv", index=False)
print(len(S), len(S3), len(T))
