# Download the VeReMi NextGen (Zenodo 19665762) and VeReMi Extension (Zenodo 20090854) archives used here,
# and check each against the MD5 published by Zenodo. Usage: python src/fetch.py [data_dir]
import urllib.request, os, sys, time, hashlib, json
D = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("RXW_DATA", "data"); os.makedirs(D, exist_ok=True)
NG = [(s, a) for s in ("highway_2", "urban_2") for a in ("", "_constantPositionOffset", "_randomPositionOffset", "_positionMirroring", "_suddenStop", "_constantSpeedOffset")]
NG += [(s, a) for s in ("highway_7", "urban_7") for a in ("", "_constantPositionOffset", "_randomPositionOffset")]
jobs = [(19665762, f"InTAS_{s}{a}.zip") for s, a in NG]
jobs += [(20090854, f"{a}_1416.zip") for a in ("ConstPosOffset", "ConstPos", "RandomPos", "RandomPosOffset", "EventualStop", "DataReplay")]
meta = {}
for r in (19665762, 20090854):
    for f in json.load(urllib.request.urlopen(f"https://zenodo.org/api/records/{r}", timeout=60))["files"]: meta[f["key"]] = f["checksum"]
for rec, key in jobs:
    p = f"{D}/{key}"
    for k in range(5):
        if not os.path.exists(p):
            try:
                urllib.request.urlretrieve(f"https://zenodo.org/records/{rec}/files/{key}?download=1", p + ".part"); os.replace(p + ".part", p)
            except Exception as e: print("retry", key, e, flush=True); time.sleep(20); continue
        h = hashlib.md5(open(p, "rb").read()).hexdigest(); ok = ("md5:" + h) == meta.get(key)
        print(key, os.path.getsize(p), h, "OK" if ok else "MISMATCH", flush=True)
        if ok: break
        os.remove(p)
print("FETCH DONE", flush=True)
