#!/bin/bash
# usage: build_pool_kernel.sh <kaggle_user> <slug> "<driver files>" "<ENV=VAL ...>"  -> kernels/<slug>/{run.py,kernel-metadata.json}
set -e
D="$(cd "$(dirname "$0")" && pwd)"; user=$1; slug=$2; drv=$3; envs=$4
mkdir -p "$D/kernels/$slug"
{ echo "import os"; for kv in $envs; do echo "os.environ.setdefault('${kv%%=*}', '${kv#*=}')"; done
  echo "# code version: $( { cat "$D/rxw_core.py" "$D/rxw_exp.py"; for f in $drv; do cat "$D/$f"; done; } | sha256sum | cut -c1-12)"
  cat "$D/rxw_core.py" "$D/rxw_exp.py"; for f in $drv; do cat "$D/$f"; done; } > "$D/kernels/$slug/run.py"
cat > "$D/kernels/$slug/kernel-metadata.json" <<EOT
{"id": "$user/$slug", "title": "$slug", "code_file": "run.py", "language": "python",
 "kernel_type": "script", "is_private": true, "enable_gpu": false, "enable_internet": true,
 "dataset_sources": [], "competition_sources": [], "kernel_sources": []}
EOT
python -m py_compile "$D/kernels/$slug/run.py" && echo "built $user/$slug"
