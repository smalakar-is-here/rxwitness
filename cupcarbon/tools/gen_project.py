"""Write a CupCarbon 8.3 WSN project (same file format CupCarbon itself saves) from Python.

Format was taken from a project created and saved by CupCarbon 8.3 through CCDriver:
  <dir>/<name>.cup, config/nodes/sensor_<id>, config/sensor_radios/sensor_<id>,
  config/simulationParams.cfg, scripts/*.csc, gps/, logs/, results/, ...
"""
import math
import os
import shutil

LAT0, LON0 = 23.7800, 90.4000          # Dhaka (urban grid), WGS84
M_PER_DEG_LAT = 110574.0


def m_per_deg_lon(lat=LAT0):
    return 111320.0 * math.cos(math.radians(lat))


def offset(dx_m, dy_m, lat0=LAT0, lon0=LON0):
    """(lat, lon) of a point dx metres east and dy metres north of (lat0, lon0)."""
    return lat0 + dy_m / M_PER_DEG_LAT, lon0 + dx_m / m_per_deg_lon(lat0)


CUP = """CupCarbon v. Klaines 8.3
----------------
name:{name}
zoom:{zoom}
centerposition_la:{clat}
centerposition_lo:{clon}
map:{map}
display_details:true
draw_radio_links:true
draw_sensor_arrows:true
radio_links_color:2
draw_marker_arrows:false
display_rl_distance:false
propagation:false
display_marker_distance:false
display_radio_messages:{msgs}
draw_script_file_name:true
display_print_messages:true
display_all_routes:false
"""

NODE = """List of parameters
------------------------------------------
device_type:1
device_id:{id}
device_longitude:{lon}
device_latitude:{lat}
device_elevation:0.0
device_radius:0.0
device_hide:0
device_pic:0
device_draw_battery:false
device_sensor_unit_radius:20.0
device_script_file_name:{script}
"""

RADIO = """ List of radio Modules for the Sensor{id}
------------------------------------------
current_radio_name:radio1
radio_standard:ZIGBEE
radio_my:0
radio_channel:0
radio_network_id:13108
radio_radius:{range}
radio_etx:5.92E-5
radio_erx:2.86E-5
radio_esleep:1.0E-7
radio_elisten:1.0E-6
radio_data_rate:250000
conso_tx_model:Classical (Tx)
conso_rx_model:Classical (Rx)
"""

PARAMS = """simulationtime:{simtime}
mobility:true
simulationspeed:{speed}
arrowspeed:{aspeed}
log:false
results:false
acktype:0.0
ackproba:1.0
acklinks:false
ack:false
symmetricalinks:true
clockdrift:false
visibility:false
results_writing_period:0.1
mac_layer:false
macproba:1.0
"""

SUBDIRS = ["config/nodes", "config/sensor_radios", "gps", "logs", "results", "scripts",
           "natevents", "network", "tmp", "xbee", "agents"]


def write_project(pdir, name, nodes, scripts, simtime=60.0, speed=0, aspeed=0,
                  zoom=2, center=None, map_id=1, msgs=False):
    """nodes: list of dict(id, lat, lon, script, range). scripts: {filename: text}."""
    for sub in ("config/nodes", "config/sensor_radios", "results"):
        d = os.path.join(pdir, sub)
        if os.path.isdir(d):
            for fn in os.listdir(d):
                try:
                    os.remove(os.path.join(d, fn))
                except OSError:
                    pass  # file held open by CupCarbon (e.g. results of the open project)
    for d in SUBDIRS:
        os.makedirs(os.path.join(pdir, d), exist_ok=True)
    if center is None:
        center = (sum(n["lat"] for n in nodes) / len(nodes), sum(n["lon"] for n in nodes) / len(nodes))
    with open(os.path.join(pdir, name + ".cup"), "w", newline="\n") as f:
        f.write(CUP.format(name=name, zoom=zoom, clat=center[0], clon=center[1], map=map_id,
                           msgs="true" if msgs else "false"))
    for n in nodes:
        with open(os.path.join(pdir, "config/nodes/sensor_%d" % n["id"]), "w", newline="\n") as f:
            f.write(NODE.format(id=n["id"], lat=n["lat"], lon=n["lon"], script=n["script"]))
        with open(os.path.join(pdir, "config/sensor_radios/sensor_%d" % n["id"]), "w", newline="\n") as f:
            f.write(RADIO.format(id=n["id"], range=float(n.get("range", 150))))
    with open(os.path.join(pdir, "config/simulationParams.cfg"), "w", newline="\n") as f:
        f.write(PARAMS.format(simtime=float(simtime), speed=speed, aspeed=aspeed))
    for fn, txt in scripts.items():
        with open(os.path.join(pdir, "scripts", fn), "w", newline="\n") as f:
            f.write(txt)
    return os.path.join(pdir, name + ".cup")


def grid_nodes(rows=5, cols=5, spacing=100.0, attacker_ids=(13,), rng=150,
               honest="honest.csc", attacker="attacker.csc"):
    nodes, i = [], 1
    x0 = -(cols - 1) * spacing / 2
    y0 = (rows - 1) * spacing / 2
    for r in range(rows):
        for c in range(cols):
            lat, lon = offset(x0 + c * spacing, y0 - r * spacing)
            nodes.append(dict(id=i, lat=round(lat, 7), lon=round(lon, 7),
                              script=attacker if i in attacker_ids else honest, range=rng))
            i += 1
    return nodes
