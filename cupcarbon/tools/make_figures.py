"""Build the figure scenarios and run them in our own CupCarbon instance, saving snapshots.
Snapshot times are SIMULATED seconds. Usage: python make_figures.py [A A_arrows B C D]"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import build_scenarios as B
import run_scenario as R

SETUP = ()   # view tweaks after opening (the .cup already hides message labels)


def cup_of(tag):
    return os.path.join(B.SIM, tag, tag + ".cup")


SCEN = {
    "A": dict(build=lambda: B.build("A_static_const", mode=0, off=50, thr=30, simtime=60, speed=100, aspeed=0),
              snaps=[(1.2, "t01_first_checks"), (10, "t10_detection")], run_s=15),
    "A_arrows": dict(build=lambda: B.build("A_static_const_arrows", mode=0, off=50, thr=30, simtime=60, speed=100, aspeed=100),
                     snaps=[(0.6, "t00_beacons"), (2.2, "t02_beacons_accusations")], run_s=3, console=False),
    "B": dict(build=lambda: B.build("B_static_random", mode=1, off=100, thr=30, simtime=60, speed=100, aspeed=0),
              snaps=[(3, "t03"), (15, "t15")], run_s=20),
    "C": dict(build=lambda: B.build("C_static_drift", mode=2, off=100, rate=2, thr=30, simtime=90, speed=100, aspeed=0),
              snaps=[(6, "t06_below_thr"), (18, "t18_first_detection"), (45, "t45_confirmed")], run_s=50),
    "D": dict(build=lambda: B.build_mobile("D_mobile_drift", off=100, rate=2, thr=30, simtime=60, speed=10, aspeed=0),
              snaps=[(6, "t06_below_thr"), (18, "t18_first_detection"), (32, "t32_confirmed")], run_s=34),
}

if __name__ == "__main__":
    which = sys.argv[1:] or list(SCEN)
    for k in which:
        s = SCEN[k]
        s["build"]()
        tag = os.path.basename(os.path.dirname(cup_of({"A": "A_static_const", "A_arrows": "A_static_const_arrows",
                                                       "B": "B_static_random", "C": "C_static_drift",
                                                       "D": "D_mobile_drift"}[k])))
        print("==", k, tag, flush=True)
        R.run(cup_of(tag), tag, snaps=s["snaps"], run_s=s["run_s"], pre_s=8, setup=SETUP,
              console_snap=s.get("console", True))
    R.D.stop()
