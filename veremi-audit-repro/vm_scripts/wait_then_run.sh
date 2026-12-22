#!/bin/bash
# (copy of the gate script created directly on the VM; waits for downloads, checks MD5 gate, runs pipeline)
cd ~/V2X_SECURITY/repro-veremi-audit
while pgrep -f fetch_data.py > /dev/null; do sleep 30; done
n=$(grep -c 'OK$' md5_verification.tsv)
echo "md5 OK count: $n" > logs/gate.log
if [ "$n" -ge 8 ] && ! grep -q 'BAD$' md5_verification.tsv; then bash run_pipeline.sh; else echo 'GATE FAILED: not all archives verified' >> logs/gate.log; fi
