# A9: five-seed replication summary. Light analysis over the Kaggle A9 outputs (no model fitting).
# Usage: python analyze_a9.py <results_dir>   (results_dir = experiments/rxwitness/results)
import sys, glob, json, os
import numpy as np, pandas as pd

R = sys.argv[1]
K = f"{R}/kaggle"


def scen(path):
    k = os.path.basename(os.path.dirname(os.path.dirname(path)))
    if "-ext-" in k: return "ext"
    if "highway-2" in k or "hw2" in k: return "ng_highway_2"
    if "urban-2" in k: return "ng_urban_2"
    return k


def ci(s):
    return json.loads(s.replace("nan", "NaN")) if isinstance(s, str) else [np.nan, np.nan]


def agg(df, keys):
    rows = []
    for k, g in df.groupby(keys):
        r = dict(zip(keys, k)); r["seeds"] = g.seed.nunique()
        for m in ("auroc", "tpr", "fpr"):
            r[m] = g[m].mean(); r[f"{m}_sd"] = g.groupby("seed")[m].mean().std(ddof=1)
            c = g[f"{m}_ci"].apply(ci)
            r[f"{m}_lo"] = min(x[0] for x in c); r[f"{m}_hi"] = max(x[1] for x in c)
            g3 = g[g.seed <= 2]; r[f"{m}_s012"] = g3[m].mean()
        rows.append(r)
    return pd.DataFrame(rows)


# main (orig protocol). Drop duplicate copies (A3 kernel re-emits the constantPositionOffset main csv).
fs = [f for f in glob.glob(f"{K}/rxw-a9-*/results/*_main.csv") if "_a3_" not in f]
M = pd.concat([pd.read_csv(f).assign(scen=scen(f), src=f) for f in fs], ignore_index=True)
M = M[~M.method.astype(str).str.startswith("DELONG") & ~M.family.astype(str).str.startswith("inflation")]
M = M.drop_duplicates(subset=["scen", "family", "subset", "method", "seed"])
A = agg(M, ["scen", "family", "subset", "method"]); A.to_csv(f"{R}/a9_summary_main.csv", index=False)

fs3 = glob.glob(f"{K}/rxw-a9-a3-*/results/*_a3_main.csv")
A3 = pd.concat([pd.read_csv(f).assign(scen=scen(f)) for f in fs3], ignore_index=True)
S3 = agg(A3, ["scen", "protocol", "family", "subset", "method"]); S3.to_csv(f"{R}/a9_summary_a3.csv", index=False)

# consistency vs the 3-seed tables used in the paper
old = pd.read_csv(f"{R}/summary_all.csv"); old3 = pd.read_csv(f"{R}/a3_summary.csv")
old3["scen"] = old3.scen.map({"hw2_a3": "ng_highway_2", "ub2_a3": "ng_urban_2"}).fillna(old3.scen)
cmpm = A.merge(old, on=["scen", "family", "subset", "method"], suffixes=("", "_3s"))
cmp3 = S3.merge(old3, on=["scen", "protocol", "family", "subset", "method"], suffixes=("", "_3s"))
for nm, c in (("main", cmpm), ("a3", cmp3)):
    c["d_auroc_5v3"] = c.auroc - c.auroc_3s; c["d_tpr_5v3"] = c.tpr - c.tpr_3s
    c["repro_auroc"] = (c.auroc_s012 - c.auroc_3s).abs(); c["repro_tpr"] = (c.tpr_s012 - c.tpr_3s).abs()
    c.to_csv(f"{R}/a9_vs_3seed_{nm}.csv", index=False)
    print(f"[{nm}] matched rows {len(c)}; seeds0-2 reproduce 3-seed: max|dAUROC|={c.repro_auroc.max():.4g} max|dTPR|={c.repro_tpr.max():.4g}")
    print(f"[{nm}] 5 vs 3 seeds: max|dAUROC|={c.d_auroc_5v3.abs().max():.4f} max|dTPR|={c.d_tpr_5v3.abs().max():.4f}")
    big = c[c.d_tpr_5v3.abs() > 0.05]
    if len(big): print(big[[x for x in ("scen", "protocol", "family", "subset", "method", "tpr_3s", "tpr", "tpr_sd") if x in big]].to_string(index=False))
print("a9 done")
