"""Offset x threshold sweep in CupCarbon (one fresh CupCarbon JVM per run), logged to results/detection_sweep.csv.

Each run: 5x5 static grid (100 m spacing, 150 m radio range), attacker = centre node S13,
honest nodes run honest.csc with threshold thr, attacker runs attacker.csc with the given
mode/offset. Outcome per run is parsed from the printfile output of every node.
"""
import csv
import glob
import os
import re
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
import build_scenarios as B
import driver as D

RES = os.path.join(D.ROOT, "results")
ATT = 13
SPEED = int(os.environ.get("CC_SPEED", "1"))
NEIGH = {7, 8, 9, 12, 14, 17, 18, 19}          # 1-hop neighbours of S13 in the grid


def run_one(tag, mode, off, thr, sig=0, kv=2, simtime=20, wall_max=150):
    cup = B.build(os.path.join("sweep", tag), mode=mode, off=off, thr=thr, sig=sig, kv=kv,
                  simtime=simtime, speed=SPEED, aspeed=0)
    D.restart()
    D.do("open " + cup, "sleep 3000", "closepopups", "sleep 7000", "cmd sim start")
    t0, txt = time.time(), ""
    while time.time() - t0 < wall_max:
        time.sleep(3)
        txt = D.console_text()
        if "End of Simulation" in txt or "Exception" in txt:
            break
    D.do("cmd sim stop", "sleep 1000")
    txt = D.console_text()
    out = os.path.join(RES, "sweep", tag)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "console.txt"), "w", encoding="utf-8") as f:
        f.write(txt)
    for fn in glob.glob(os.path.join(os.path.dirname(cup), "results", "*")):
        shutil.copy2(fn, out)
    return out, txt


def parse(out):
    """Return metrics from the per-node printfile logs."""
    det_first, checks, sus_rows, fp_nodes, conf = {}, 0, 0, set(), {}
    honest_checks = honest_fp = 0
    for fn in glob.glob(os.path.join(out, "S*.txt")):
        nid = int(re.findall(r"S(\d+)\.txt", fn)[0])
        for ln in open(fn, encoding="utf-8", errors="replace"):
            p = ln.split()
            if not p:
                continue
            if p[0] == "R" and len(p) >= 8:
                t, me, rid, e, verdict = float(p[1]), int(p[2]), int(float(p[3])), float(p[6]), p[7]
                if rid == ATT:
                    checks += 1
                    if verdict == "SUSPECT":
                        sus_rows += 1
                        det_first.setdefault(me, t)
                else:
                    honest_checks += 1
                    if verdict == "SUSPECT":
                        honest_fp += 1
                        fp_nodes.add(me)
            elif p[0] == "V" and len(p) >= 6:
                t, me, sus, c = float(p[1]), int(p[2]), int(float(p[3])), float(p[5])
                if sus == ATT and c >= 2:
                    conf.setdefault(me, t)
    return dict(
        attacker_checks=checks,
        attacker_flag_rate=round(sus_rows / checks, 3) if checks else "",
        detecting_neighbours=len(det_first),
        detecting_ids=" ".join(map(str, sorted(det_first))),
        first_detection_s=round(min(det_first.values()), 3) if det_first else "",
        nodes_confirming=len(conf),
        honest_checks=honest_checks,
        false_positive_checks=honest_fp,
        false_positive_nodes=len(fp_nodes),
        detected=int(len(det_first) > 0),
        confirmed=int(len(conf) > 0),
    )


FIELDS = ["run", "mode", "offset_m", "thr_m", "ranging_sigma_m", "kv", "simtime_s", "status",
          "attacker_checks", "attacker_flag_rate", "detecting_neighbours", "detecting_ids",
          "first_detection_s", "nodes_confirming", "honest_checks", "false_positive_checks",
          "false_positive_nodes", "detected", "confirmed"]


def main(grid):
    path = os.path.join(RES, "detection_sweep.csv")
    done = set()
    if os.path.exists(path):
        done = {r["run"] for r in csv.DictReader(open(path, encoding="utf-8"))}
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS)
        if new:
            w.writeheader()
        for mode, off, thr, sig in grid:
            tag = "m%d_off%d_thr%d_sig%g" % (mode, off, thr, sig)
            if tag in done:
                continue
            out, txt = run_one(tag, mode, off, thr, sig)
            status = "exception" if "Exception" in txt else ("ok" if "End of Simulation" in txt else "stopped")
            row = dict(run=tag, mode=mode, offset_m=off, thr_m=thr, ranging_sigma_m=sig, kv=2,
                       simtime_s=20, status=status, **parse(out))
            w.writerow(row)
            f.flush()
            print(row, flush=True)


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "test"
    if which == "test":
        grid = [(0, 50, 30, 0)]
    elif which == "const":
        grid = [(0, off, thr, 0) for thr in (10, 30, 50) for off in (10, 20, 50, 100, 200)]
    elif which == "noise":
        grid = [(0, off, thr, 5) for thr in (10, 30) for off in (10, 20, 50, 100)]
    elif which == "random":
        grid = [(1, off, 30, 0) for off in (20, 50, 100, 200)]
    main(grid)
    D.stop()
