#!/bin/bash
# PREREG A20 port fix (Linux): NextGen Test inner zips use Windows "\" paths; step11 took the receiver id from
# os.path.basename(name), which on Linux does not split on "\", so all Test receivers collapsed into one.
# Fix: normalise "\" to "/" before basename (the authors already do this for inner-zip names). Rebuild from raw.
set -e
W=$HOME/V2X_SECURITY/a20; P=$W/repo/pipeline; cd $W
log(){ echo "[$(date +%H:%M:%S)] $*"; }
grep -q 'base = os.path.basename(name.replace("\\\\", "/"))' $P/step11_nextgen.py || sed -i 's|            base = os.path.basename(name)$|            base = os.path.basename(name.replace("\\\\", "/"))|' $P/step11_nextgen.py
grep -n 'base = os.path.basename(name' $P/step11_nextgen.py
rm -f ng/raw/*__test.parquet ng/features/*__test.parquet; rm -rf ng/features_sub cache; mkdir -p cache
log step11; (cd $P && $W/venv/bin/python step11_nextgen.py --nextgen $W/zips --work $W/ng --stage all --workers 6)
log step11c; (cd $P && $W/venv/bin/python step11c_nextgen_subsample.py --features $W/ng/features --out $W/ng/features_sub --fraction 0.25)
log step5a; (cd $P && $W/venv/bin/python step5a_prepare.py --features $W/ng/features_sub --out $W/cache)
log step9a; (cd $P && $W/venv/bin/python step9a_scene_arrays.py --features $W/ng/features_sub --cache $W/cache)
cp $W/ng/nextgen_classes.json $W/cache/
du -sh $W/cache
log "A20 FIX DONE"
