"""Download the 8 VeReMi Extension Sybil archives (Zenodo 20090854, CC-BY-4.0) and verify MD5.
Writes to veremi-audit/workspace/datasets/VeReMi_Extension_sybil/ (the path loader.py expects).
Resumable; re-downloads on MD5 failure (up to 3 times)."""
import hashlib, json, os, sys, time, urllib.request
REC = "20090854"
ARCH = ["GridSybil_0709","GridSybil_1416","DataReplaySybil_0709","DataReplaySybil_1416",
        "DoSRandomSybil_0709","DoSRandomSybil_1416","DoSDisruptiveSybil_0709","DoSDisruptiveSybil_1416"]
D = os.path.expanduser("~/V2X_SECURITY/repro-veremi-audit/veremi-audit/workspace/datasets/VeReMi_Extension_sybil")
os.makedirs(D, exist_ok=True)
H = {"User-Agent": "research-repro/1.0"}
rec = json.load(urllib.request.urlopen(urllib.request.Request(f"https://zenodo.org/api/records/{REC}", headers=H), timeout=60))
json.dump(rec["metadata"], open(os.path.join(D, "_zenodo_metadata.json"), "w"), indent=1)
files = {f["key"]: f for f in rec["files"]}
print("record files:", sorted(files), flush=True)
def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""): h.update(c)
    return h.hexdigest()
def fetch(url, path, size):
    for attempt in range(10):
        done = os.path.getsize(path) if os.path.exists(path) else 0
        if done == size: return True
        if done > size: os.remove(path); done = 0
        hdr = dict(H)
        if done: hdr["Range"] = f"bytes={done}-"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=hdr), timeout=120) as r:
                mode = "ab" if (done and r.status == 206) else "wb"
                with open(path, mode) as f:
                    while True:
                        c = r.read(1 << 20)
                        if not c: break
                        f.write(c)
        except Exception as e:
            print(f"  retry {attempt+1}: {type(e).__name__}: {e}", flush=True); time.sleep(5 * (attempt + 1))
    return os.path.exists(path) and os.path.getsize(path) == size
rows = []
for a in (sys.argv[1:] or ARCH):
    k = a + ".zip"; f = files[k]; p = os.path.join(D, k)
    want = f["checksum"].split(":")[1]
    for tries in range(3):
        t0 = time.time()
        ok = fetch(f"https://zenodo.org/records/{REC}/files/{k}?download=1", p, f["size"])
        got = md5(p) if ok else "incomplete"
        status = "OK" if got == want else "BAD"
        print(f"{status} {k} size={f['size']} md5={got} expected={want} ({time.time()-t0:.0f}s)", flush=True)
        if status == "OK": break
        if os.path.exists(p): os.remove(p)
    rows.append(f"{k}\t{f['size']}\t{want}\t{got}\t{status}")
open(os.path.join(os.path.dirname(D), "..", "..", "..", "md5_verification.tsv"), "a").write("\n".join(rows) + "\n")
print("FETCH DONE", flush=True)
