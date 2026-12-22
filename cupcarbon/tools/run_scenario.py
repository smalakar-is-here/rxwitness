"""Open a generated project in our CupCarbon instance, run it, take snapshots, save console + results."""
import os
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
import driver as D

SNAP = os.path.join(D.ROOT, "snapshots")
RES = os.path.join(D.ROOT, "results")


def simtime():
    v = float(D.do("getstatic simulation.WisenSimulation time")[0])
    return v / 1000.0 if v > 1e4 else v


def run(cup, tag, snaps=(), run_s=15, pre_s=4, restart=True, snap_start=True, view="displayConnections", scale=1.5, setup=(), wall_max=400, console_snap=True):
    """snaps: list of (wall_seconds_after_start, suffix). Returns console text."""
    os.makedirs(SNAP, exist_ok=True)
    os.makedirs(os.path.join(RES, tag), exist_ok=True)
    if restart:
        D.restart()
    D.do("open " + cup, "sleep 1500", "closepopups")
    if view:
        D.do("ctl " + view)
    if setup:
        D.do(*setup)
    time.sleep(pre_s)                       # let the map tiles load
    if snap_start:
        print(D.do("snaphi %s " % scale + os.path.join(SNAP, tag + "_00_start.png"))[0])
    D.do("cmd sim start")
    t0 = time.time()
    for ts, suf in sorted(snaps):          # ts = SIMULATED seconds
        while time.time() - t0 < wall_max and simtime() < ts:
            time.sleep(0.3)
        print("sim t=%.2f" % simtime(), D.do("snaphi %s " % scale + os.path.join(SNAP, "%s_%s.png" % (tag, suf)))[0])
    while time.time() - t0 < wall_max and simtime() < run_s:
        time.sleep(0.5)
    if console_snap:
        D.do("sleep 500")
        print(D.do("snapwin Console|" + os.path.join(SNAP, "%s_console.png" % tag))[0])
    D.do("cmd sim stop", "sleep 1500")
    txt = D.console_text()
    with open(os.path.join(RES, tag, "console.txt"), "w", encoding="utf-8") as f:
        f.write(txt)
    pres = os.path.join(os.path.dirname(cup), "results")
    for fn in os.listdir(pres):
        shutil.copy2(os.path.join(pres, fn), os.path.join(RES, tag, fn))
    return txt
