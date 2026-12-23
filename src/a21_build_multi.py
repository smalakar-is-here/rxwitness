# Build a Kaggle kernel that runs PREREG A21 jobs on both T4 GPUs of one session.
# usage: python a21_build_multi.py <kaggle_user> <slug> "<job0>" "<job1>"
#   job = SCEN|ATTACK|SEEDS|ONLY   (ONLY = "L:noise,..." or empty for all 15 models)
# Each GPU runs its job in its own process, with its own data and output folders.
import sys, os, base64, hashlib, json
D = os.path.dirname(os.path.abspath(__file__))
user, slug, jobs = sys.argv[1], sys.argv[2], sys.argv[3:]
body = "import os\n" + "".join(open(os.path.join(D, f), encoding="utf-8").read() + "\n" for f in ("rxw_core.py", "rxw_exp.py", "a21_vehigan.py"))
ver = hashlib.sha256(body.encode()).hexdigest()[:12]
wrapper = f'''# PREREG A21 VehiGAN, two-GPU runner. Code version: {ver}
import os, sys, base64, subprocess, threading, time
JOBS = {json.dumps(jobs)}
os.makedirs("/kaggle/tmp", exist_ok=True)
open("/kaggle/tmp/child.py", "w").write(base64.b64decode("{base64.b64encode(body.encode()).decode()}").decode())
def run(g, job):
    scen, att, seeds, only = job.split("|")
    env = dict(os.environ, CUDA_VISIBLE_DEVICES=str(g), TF_FORCE_GPU_ALLOW_GROWTH="true", RXW_SCEN=scen, A21_ATTACKS=att,
               RXW_SEEDS=seeds, A21_ONLY=only, RXW_DATA=f"/kaggle/tmp/d{{g}}", RXW_OUT=f"/kaggle/working/g{{g}}", PYTHONUNBUFFERED="1")
    os.makedirs(env["RXW_DATA"], exist_ok=True); os.makedirs(env["RXW_OUT"], exist_ok=True)
    with open(f"/kaggle/working/g{{g}}.log", "w") as lf:
        p = subprocess.Popen([sys.executable, "-u", "/kaggle/tmp/child.py"], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for line in p.stdout:
            if "Warning" in line or "gpu_timer" in line: continue
            lf.write(line); lf.flush()
            if line.startswith("["): print(f"g{{g}}", line, end="", flush=True)
        p.wait(); print(f"g{{g}} exit", p.returncode, flush=True)
th = [threading.Thread(target=run, args=(g, j)) for g, j in enumerate(JOBS)]
[t.start() for t in th]; [t.join() for t in th]
print("A21 MULTI DONE")
'''
kd = os.path.join(D, "kernels", slug); os.makedirs(kd, exist_ok=True)
open(os.path.join(kd, "run.py"), "w", encoding="utf-8").write(wrapper)
json.dump({"id": f"{user}/{slug}", "title": slug, "code_file": "run.py", "language": "python", "kernel_type": "script",
           "is_private": True, "enable_gpu": True, "enable_internet": True, "dataset_sources": [],
           "competition_sources": [], "kernel_sources": []}, open(os.path.join(kd, "kernel-metadata.json"), "w"))
compile(wrapper, "run.py", "exec"); compile(body, "child.py", "exec")
print("built", user, slug, ver, jobs)
