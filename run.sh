#!/bin/bash
# Run one experiment. The drivers are written as one script: rxw_core.py + rxw_exp.py + driver(s) are concatenated.
# usage: ./run.sh <tag> "<driver files>" "<ENV=VAL ...>"
#   ./run.sh ng_highway_2 run_ng_data.py "RXW_SCEN=highway_2 RXW_SEEDS=0,1,2"
#   ./run.sh hw2_a3 "run_ng_data.py recal.py" "RXW_SCEN=highway_2"
set -e; cd "$(dirname "$0")"; tag=$1; drv=$2; envs=$3
mkdir -p runs/$tag/results
{ echo "import os"; for kv in $envs; do echo "os.environ.setdefault(\"${kv%%=*}\", \"${kv#*=}\")"; done
  echo "os.environ.setdefault(\"RXW_DATA\", \"$(pwd)/data\")"
  echo "os.environ.setdefault(\"RXW_OUT\", \"$(pwd)/runs/$tag\")"
  cat src/rxw_core.py src/rxw_exp.py; for f in $drv; do cat src/$f; done; } > runs/$tag/run.py
cd runs/$tag && python -u run.py 2>&1 | tee run.log
