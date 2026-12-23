#!/bin/bash
# PREREG A20, CPU stages on the uiu VM: the authors' pipeline, unchanged, from the NextGen zips to the training cache.
# GPU training runs on the H200 afterwards (a20_h200_train.sh).
set -e
W=$HOME/V2X_SECURITY/a20; mkdir -p $W/zips $W/ng $W/cache; cd $W
log(){ echo "[$(date +%H:%M:%S)] $*"; }
[ -d repo ] || git clone --depth 1 https://github.com/hiwa-1101/veremi-shortcuts repo
git -C repo rev-parse HEAD > repo_commit.txt
[ -x venv/bin/pip ] || { rm -rf venv; python3 -m venv --without-pip venv && python3 -c "import urllib.request; urllib.request.urlretrieve('https://bootstrap.pypa.io/get-pip.py', 'get-pip.py')" && venv/bin/python get-pip.py -q; }
venv/bin/pip install -q numpy pandas pyarrow scipy scikit-learn xgboost lightgbm matplotlib orjson
venv/bin/pip install -q torch --index-url https://download.pytorch.org/whl/cpu
venv/bin/python - <<'EOF'
import json, urllib.request, os, time
rec = json.load(urllib.request.urlopen("https://zenodo.org/api/records/19665762", timeout=120))
for f in rec["files"]:
    k = f["key"]
    if not any(k.startswith(f"InTAS_{s}_") for s in ("highway_2", "urban_2")) or not k.endswith(".zip"): continue
    p = f"zips/{k}"
    if os.path.exists(p) and os.path.getsize(p) == f["size"]: continue
    for a in range(8):
        try:
            urllib.request.urlretrieve(f["links"]["self"], p)
            if os.path.getsize(p) == f["size"]: break
        except Exception as e: print("retry", k, e, flush=True)
        time.sleep(30 * (a + 1))
    print("got", k, os.path.getsize(p), flush=True)
EOF
P=$W/repo/pipeline
log step11; (cd $P && $W/venv/bin/python step11_nextgen.py --nextgen $W/zips --work $W/ng --stage all --workers 6)
log step11c; (cd $P && $W/venv/bin/python step11c_nextgen_subsample.py --features $W/ng/features --out $W/ng/features_sub --fraction 0.25)
log step5a; (cd $P && $W/venv/bin/python step5a_prepare.py --features $W/ng/features_sub --out $W/cache)
log step9a; (cd $P && $W/venv/bin/python step9a_scene_arrays.py --features $W/ng/features_sub --cache $W/cache)
cp $W/ng/nextgen_classes.json $W/cache/ 2>/dev/null || find $W/ng -name nextgen_classes.json -exec cp {} $W/cache/ \;
du -sh $W/cache; ls $W/cache
log "A20 PREP DONE"
