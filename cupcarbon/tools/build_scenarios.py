"""Generate the v2x-posverify CupCarbon projects under ../sim/ from the tested scripts in ../scripts/."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import gen_project as G

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SIM = os.path.join(ROOT, "sim")


def script(name, **params):
    txt = open(os.path.join(ROOT, "scripts", name), encoding="utf-8").read()
    for k, v in params.items():
        txt, n = re.subn(r"^set %s .*$" % k, "set %s %s" % (k, v), txt, count=1, flags=re.M)
        assert n == 1, (name, k)
    return txt


def build(tag, mode, off, thr=30, sig=0, kv=2, rate=2, simtime=40, speed=100, aspeed=100,
          attacker_ids=(13,), honest_name="honest.csc", nodes=None, extra_scripts=None, zoom=2):
    name = os.path.basename(tag)
    nodes = nodes or G.grid_nodes(attacker_ids=attacker_ids)
    scripts = {honest_name: script("honest.csc", thr=thr, sig=sig, kv=kv),
               "attacker.csc": script("attacker.csc", off=off, mode=mode, rate=rate)}
    if extra_scripts:
        scripts.update(extra_scripts)
    return G.write_project(os.path.join(SIM, tag), name, nodes, scripts, simtime=simtime,
                           speed=speed, aspeed=aspeed, zoom=zoom)


if __name__ == "__main__":
    print(build("A_static_const", mode=0, off=50))
    print(build("B_static_random", mode=1, off=100))
    print(build("C_static_drift", mode=2, off=100, rate=2, simtime=80))


MOVE_HDR = """// --- mobility (D scenario): drive east along the road at v m/s (non-blocking move) ---
randb v {vmin} {vmax}
set tl x+0.03
move tl y 0 v
"""


def mobile_script(base, vmin, vmax, **params):
    txt = script(base, **params)
    i = txt.index("getpos2 x y\n") + len("getpos2 x y\n")
    return txt[:i] + MOVE_HDR.format(vmin=vmin, vmax=vmax) + txt[i:]


def road_nodes(n_per_lane=7, gap=60.0, lane_gap=30.0, x_start=-360.0, attacker_id=8, rng=200):
    nodes, i = [], 1
    for lane in range(2):
        for k in range(n_per_lane):
            x = x_start + k * gap + (gap / 2 if lane else 0)
            y = lane_gap / 2 if lane == 0 else -lane_gap / 2
            lat, lon = G.offset(x, y)
            nodes.append(dict(id=i, lat=round(lat, 7), lon=round(lon, 7),
                              script="attacker_mobile.csc" if i == attacker_id else "honest_mobile.csc",
                              range=rng))
            i += 1
    return nodes


def build_mobile(tag, off=100, rate=2, thr=30, kv=2, sig=0, simtime=35, speed=100, aspeed=100,
                 vmin=9, vmax=11, zoom=2, mode=2):
    scripts = {"honest_mobile.csc": mobile_script("honest.csc", vmin, vmax, thr=thr, sig=sig, kv=kv),
               "attacker_mobile.csc": mobile_script("attacker.csc", 10, 10, off=off, mode=mode, rate=rate)}
    nodes = road_nodes()
    return G.write_project(os.path.join(SIM, tag), os.path.basename(tag), nodes, scripts,
                           simtime=simtime, speed=speed, aspeed=aspeed, zoom=zoom,
                           center=G.offset(0, 0))
