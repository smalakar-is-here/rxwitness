# PREREG A20 scoring: AUROC and TPR at the 1% FPR threshold set on validation genuine messages,
# per scenario, attack archive and seed; sender-cluster bootstrap CIs via rxw_core.eval_scores.
# Primary (H20): constantPositionOffset. The other four official attacks are secondary.
# usage: python a20_score.py <reduced.npz> <out.csv>
import sys, os
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("RXW_DATA", "/tmp"); os.environ.setdefault("RXW_OUT", "/tmp")
from rxw_core import eval_scores
Z = np.load(sys.argv[1]); keys = sorted({k.rsplit("|", 2)[0] for k in Z.files if "|eval|" in k})
rows = []
for k in keys:
    scen, att, seed = k.split("|")
    s, y, g = Z[k + "|eval|s"], Z[k + "|eval|y"], Z[k + "|eval|g"]
    sv, yv = Z[f"{k}|valdev|s"], Z[f"{k}|valdev|y"]
    thr = np.quantile(sv[yv == 0], 0.99)
    r = eval_scores(y, s, thr, g, n_boot=1000, seed=int(seed))
    r.update(dict(scen=scen, family=f"dataset:{att}", method="hassanzadeh_tf", seed=int(seed), n_val_genuine=int((yv == 0).sum())))
    rows.append(r); print(scen, att, seed, round(r["auroc"], 4), round(r["tpr"], 4), round(r["fpr"], 4), flush=True)
df = pd.DataFrame(rows); df.to_csv(sys.argv[2], index=False)
print(df.groupby(["scen", "family"])[["auroc", "tpr", "fpr"]].agg(["mean", "min", "max"]).round(3).to_string())
