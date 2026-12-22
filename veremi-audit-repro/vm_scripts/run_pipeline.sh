#!/bin/bash
# Full reproduction pipeline on the uiu VM, following workspace/REPRODUCE.md steps 1,2,3(subset),4,5(subset).
# Each step logs to ../logs/<step>.log and its wall time to ../logs/timing.tsv
cd ~/V2X_SECURITY/repro-veremi-audit/veremi-audit
PY=~/V2X_SECURITY/repro-veremi-audit/.venv/bin/python
L=~/V2X_SECURITY/repro-veremi-audit/logs
mkdir -p $L workspace/sybilbench/cache
step () {
  name=$1; shift
  echo "== $(date -Is) START $name: $*" | tee -a $L/pipeline.log
  t0=$(date +%s)
  "$@" > $L/$name.log 2>&1
  rc=$?
  t1=$(date +%s)
  printf "%s\t%s\t%s\t%s\n" "$name" "$rc" "$((t1-t0))" "$*" >> $L/timing.tsv
  echo "== $(date -Is) END $name rc=$rc secs=$((t1-t0))" | tee -a $L/pipeline.log
}
step v2_metrics        $PY -u workspace/verify/v2_metrics.py
step ingest            $PY -u workspace/sybilbench/run_ingest.py
step v3b_pseudomap     $PY -u workspace/verify/v3b_pseudomap_full.py
step v3c_census        $PY -u workspace/verify/v3c_identity_census.py
step exp1b_scalar      $PY -u workspace/sybilbench/exp1b_rate_baseline.py
step exp13_decode      $PY -u workspace/sybilbench/exp13_pseudonym_decode.py
step exp9_cascade      $PY -u workspace/sybilbench/exp9_cascade.py
step exp14_singlefac   $PY -u workspace/sybilbench/exp14_single_factor.py
step check_claims_rerun $PY -u workspace/paper/check_claims.py
step v19_tables_rerun  $PY -u workspace/verify/v19_table_reproduction.py
git diff --stat > $L/git_diff_stat.txt; git status --short > $L/git_status.txt
echo PIPELINE DONE | tee -a $L/pipeline.log
