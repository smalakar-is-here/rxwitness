# PREREG A20: reduce the adapter's probabilities to per-reception scores for scoring (array slicing only).
# Score = 1 - P(genuine). For each scenario (period) and each official attack archive, keep the archive's
# genuine and attack messages: test rows for metrics, validation-dev rows for the 1% FPR threshold.
# usage: python a20_reduce.py <cache> <results> <out.npz>
import sys, os, glob, json
import numpy as np, pandas as pd
cache, res, out = sys.argv[1:4]
names = json.load(open(os.path.join(cache, "nextgen_classes.json")))
meta = pd.read_parquet(os.path.join(cache, "meta.parquet"))
folder = meta["attack_folder"].astype(str).to_numpy(); period = meta["period"].astype(str).to_numpy()
sender = np.load(os.path.join(cache, "sender.npy"))
ATT = ["constantPositionOffset", "randomPositionOffset", "positionMirroring", "suddenStop", "constantSpeedOffset"]
D = {}
for f in sorted(glob.glob(os.path.join(res, "*_a20_proba.npz"))):
    z = np.load(f); seed = int(f.split("_seed")[1].split("_")[0]); g = int(z["genuine_index"])
    classes = [int(c) for c in z["classes"]]
    for part in ("eval", "valdev"):
        rows = z["rows_" + part]; s = 1.0 - z["p_" + part][:, g]; y = z["y_" + part]
        for scen in ("highway_2", "urban_2"):
            for att in ATT:
                k = classes.index(int([c for c, n in names.items() if n == att][0]))
                m = (period[rows] == scen) & (folder[rows] == att) & ((y == classes.index(0)) | (y == k))
                key = f"{scen}|{att}|{seed}|{part}"
                D[key + "|s"] = s[m].astype(np.float32); D[key + "|y"] = (y[m] == k).astype(np.int8)
                D[key + "|g"] = sender[rows[m]]
                print(key, int(m.sum()), "attack", int((y[m] == k).sum()))
np.savez_compressed(out, **D)
print("wrote", out)
