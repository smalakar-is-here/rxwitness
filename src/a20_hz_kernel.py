# PREREG A20: the authors' scene-spoofing pipeline (hiwa-1101/veremi-shortcuts, MIT), run unchanged on VeReMi NextGen.
# The single adapter saves P(genuine) on the test rows and on the held-out validation half.
import os, sys, json, time, subprocess, urllib.request, glob, shutil
import numpy as np
T0 = time.time()
def log(*a): print(f"[{time.time() - T0:8.0f}s]", *a, flush=True)
def sh(cmd, cwd=None):
    log("$", cmd); r = subprocess.run(cmd, shell=True, cwd=cwd)
    if r.returncode: raise SystemExit(f"FAILED ({r.returncode}): {cmd}")
SCENS = os.environ.get("A20_SCENS", "highway_2,urban_2").split(",")
ATTS = [a for a in os.environ.get("A20_ATTACKS", "").split(",") if a]
SEEDS = os.environ.get("A20_SEEDS", "0"); EPOCHS = os.environ.get("A20_EPOCHS", "")
W = "/tmp/a20"; Z = f"{W}/zips"; NG = f"{W}/ng"; C = f"{W}/cache"; RES = "/kaggle/working/a20"
for d in (Z, NG, C, RES): os.makedirs(d, exist_ok=True)
sh("pip install -q orjson pyarrow 2>&1 | tail -1")
sh(f"git clone --depth 1 https://github.com/hiwa-1101/veremi-shortcuts {W}/repo")
sh(f"git -C {W}/repo rev-parse HEAD > {RES}/repo_commit.txt")
P = f"{W}/repo/pipeline"
# adapter (pre-registered): save P(genuine) for eval rows and for the held-out validation half
s5 = open(f"{P}/step5b_train_model.py").read()
anchor = '        np.save(os.path.join(args.out, tag + "_pred.npy"), pred.astype(np.int8))\n'
assert s5.count(anchor) == 1
s5 = s5.replace(anchor, anchor + '        _g = classes.index(0); _vr = np.where((split == 1) & ~half)[0]\n'
                '        _pv = predict(model, data, torch.from_numpy(_vr).to(device), args)\n'
                '        np.savez_compressed(os.path.join(args.out, tag + "_a20.npz"), rows=rows_eval, p_gen=proba[:, _g].astype(np.float32), '
                'vrows=_vr, vp_gen=_pv[:, _g].astype(np.float32))\n')
open(f"{P}/step5b_train_model.py", "w").write(s5)
# NextGen archives from Zenodo (record 19665762), attack zips only, as in their step11
rec = json.load(urllib.request.urlopen("https://zenodo.org/api/records/19665762", timeout=120))
files = {f["key"]: f["links"]["self"] for f in rec["files"]}
want = [k for k in files for sc in SCENS if k.startswith(f"InTAS_{sc}_") and k.endswith(".zip")
        and (not ATTS or k[len(f"InTAS_{sc}_"):-4] in ATTS)]
log("archives", len(want), want)
for k in want:
    for a in range(8):
        try:
            urllib.request.urlretrieve(files[k], f"{Z}/{k}"); break
        except Exception as e:
            log("retry", k, repr(e)); time.sleep(30 * (a + 1))
    else:
        raise SystemExit("download failed " + k)
sh(f"python step11_nextgen.py --nextgen {Z} --work {NG} --stage all --workers 4", cwd=P)
shutil.rmtree(Z, ignore_errors=True)
sh(f"python step11c_nextgen_subsample.py --features {NG}/features --out {NG}/features_sub --fraction 0.25", cwd=P)
sh(f"python step5a_prepare.py --features {NG}/features_sub --out {C}", cwd=P)
sh(f"python step9a_scene_arrays.py --features {NG}/features_sub --cache {C}", cwd=P)
ep = f" --epochs {EPOCHS}" if EPOCHS else ""
sh(f"python step9_train_mixed.py --cache {C} --out {RES} --eval-split test --seeds {SEEDS} --lr 0.001 --name ngmix "
   f"--mix-q 0.5 --zero-features n_msgs_1s,n_pseudos_1s,m_road_log_density{ep}", cwd=P)
# copy what scoring needs: labels, splits, scene ids, class names and the list of cache files
for f in ("y.npy", "split.npy", "gs_id.npy"):
    if os.path.exists(f"{C}/{f}"): shutil.copy(f"{C}/{f}", RES)
for f in glob.glob(f"{NG}/**/nextgen_classes.json", recursive=True) + glob.glob(f"{C}/*.json"): shutil.copy(f, RES)
json.dump({"cache_files": sorted(os.listdir(C)), "features_sub": sorted(os.listdir(f"{NG}/features_sub"))[:200]},
          open(f"{RES}/listing.json", "w"), indent=1)
log("A20 DONE")
