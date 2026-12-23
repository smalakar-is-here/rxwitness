# PREREG A21: combine per-model VehiGAN scores into the registered 15-model ensemble and score it.
# Same rule as a21_vehigan.py: mean of the per-model ECDF-normalised scores, threshold = 99th percentile
# of the validation ensemble score, metrics by rxw_core.eval_scores (sender-cluster bootstrap).
# usage: python a21_combine.py <dir with *_meta.npz and *_s{seed}_L{L}_n{nz}.npz> <out.csv>
import sys, os, glob, itertools
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("RXW_DATA", os.environ.get("TEMP", "/tmp")); os.environ.setdefault("RXW_OUT", os.environ.get("TEMP", "/tmp"))
from rxw_core import eval_scores
D, out = sys.argv[1], sys.argv[2]
LAYERS, NOISE, SEEDS = (3, 4, 5), (8, 16, 32, 48, 64), (0, 1, 2)
rows, missing = [], []
for mf in sorted(glob.glob(os.path.join(D, "*_meta.npz"))):
    base = os.path.basename(mf)[:-9]                     # e.g. highway_2_constantPositionOffset
    scen = "_".join(base.split("_")[:2]); att = base.split("_", 2)[2]
    m = np.load(mf, allow_pickle=True); yt, veh = m["yt"], m["veh"]
    for seed in SEEDS:
        fs = [os.path.join(D, f"{base}_s{seed}_L{L}_n{nz}.npz") for L, nz in itertools.product(LAYERS, NOISE)]
        have = [f for f in fs if os.path.exists(f)]
        if len(have) < len(fs):
            missing.append((base, seed, len(fs) - len(have))); continue
        Z = [np.load(f) for f in fs]
        s_va = np.mean([z["va"] for z in Z], 0); s_te = np.mean([z["te"] for z in Z], 0)
        assert len(s_te) == len(yt)
        r = eval_scores(yt, s_te, np.quantile(s_va, 0.99), veh, n_boot=1000, seed=seed)
        r.update(dict(scen=scen, family=f"dataset:{att}", method="vehigan", seed=seed, n_models=len(Z)))
        rows.append(r)
pd.DataFrame(rows).to_csv(out, index=False)
print(f"{len(rows)} ensembles scored -> {out}")
for b, s, k in missing: print("incomplete:", b, "seed", s, "missing", k)
if rows:
    df = pd.DataFrame(rows)
    print(df.groupby(["scen", "family"])[["auroc", "tpr", "fpr"]].agg(["mean", "min", "max"]).round(3).to_string())
