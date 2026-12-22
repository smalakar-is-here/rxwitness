"""Start/stop our own CupCarbon instance (CCDriver) and helpers to run a scenario with snapshots."""
import os
import shutil
import socket
import subprocess
import time

import cc

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
WS = os.path.abspath(os.path.join(ROOT, "..", ".."))
JAR = os.path.join(WS, "CupCarbon", "cupcarbon_windows", "cupcarbon.jar")
CLASSES = os.path.join(ROOT, "tools", "classes")
PORT = int(os.environ.get("CC_PORT", "47123"))


def alive():
    try:
        return cc.send(["ping"], PORT, timeout=10)[0] == "pong"
    except OSError:
        return False


def start():
    if alive():
        return
    log = open(os.path.join(ROOT, "results", "ccdriver_launch.log"), "a")
    subprocess.Popen(["java", "-Xmx2g", "-cp", JAR + ";" + CLASSES, "CCDriver", str(PORT),
                      os.path.join(ROOT, "results", "ccdriver_stdout.log")],
                     cwd=os.path.join(ROOT, "runtime"), stdout=log, stderr=subprocess.STDOUT,
                     creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
    for _ in range(120):
        time.sleep(1)
        if alive():
            time.sleep(3)
            return
    raise RuntimeError("CCDriver did not start")


def stop():
    if alive():
        try:
            cc.send(["quit"], PORT, timeout=10)
        except OSError:
            pass
        time.sleep(3)


def restart():
    stop()
    start()


def do(*cmds, timeout=600):
    return cc.send(list(cmds), PORT, timeout=timeout)


def console_text():
    t = do("texts")[0]
    out, grab = [], False
    for ln in t.splitlines():
        if ln.startswith("=== WINDOW Console"):
            grab = True
            continue
        if ln.startswith("=== WINDOW") and grab:
            break
        if grab:
            out.append(ln)
    # the Console window holds the textOut/textErr pair twice (two views); keep the first pair
    txt = "\n".join(out)
    half = txt.find("--- TextArea id=textOut", 10)
    return txt[:half] if half > 0 else txt
