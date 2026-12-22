# Reproduction report: "Auditing a Security Benchmark by Measurement" (veremi-audit)

**Outcome: REPRODUCED EXACTLY.** We re-ran every headline number from the raw Zenodo archives. The regenerated numbers match the author's published numbers to the 4th decimal place, the precision the CSVs are printed at. Across 140 compared values the largest difference is 0.0000. A further 24 cascade cells are empty ("degenerate") in both the shipped and the regenerated files. The only cell anywhere in the regenerated CSVs that changed is one bootstrap CI bound outside the headline set (see §6).

Date: 2026-12-20. Reproduced by Claude (coordinator-launched agent) for the V2X misbehaviour-detection project.

## 1. Target
- Paper: H. Muzammil (2026), *Auditing a Security Benchmark by Measurement: Structural Artefacts in VANET Misbehaviour Detection*.
- Code: https://github.com/han023/veremi-audit (MIT), commit `e9625a275d5cd128b0fa3637d72bc9182dcde083` (2026-10-10). There is an unmodified clone in `veremi-audit/`.
- Data: VeReMi Extension, Zenodo record 20090854 (CC-BY-4.0), via `https://zenodo.org/records/20090854/files/<NAME>.zip?download=1`. Only the 8 Sybil archives were downloaded, 3.82 GB in total.

## 2. Where computation ran
- **uiu CPU VM** (Ubuntu 24.04, 8 CPUs, 31 GB RAM), dir `~/V2X_SECURITY/repro-veremi-audit/`. All downloads, MD5 checks, verifiers, ingest and experiments ran here.
- **Local PC:** git clone, reading the code, writing the scripts and this report, then copying and hashing the synced files. No experiment, ingest or verifier ran locally. A local venv was started for the quick checks, but pip was stopped before it finished, nothing ran in it, and it was deleted.
- Kaggle was not used: the coordinator redirected compute to the uiu VM, which made the kaggle-run skill unnecessary.

## 3. Environment (VM)
- Python **3.12.3**. The VM has no ensurepip, so the venv was built with `python3 -m venv --without-pip` and bootstrapped with get-pip.py (`vm_scripts/setup_env.sh`).
- The pinned `workspace/requirements.txt` installed unchanged: numpy 2.4.3, pandas 3.0.1, scikit-learn 1.9.0, scipy 1.18.0, pyarrow 25.0.1, matplotlib 3.11.1, pypdf 6.16.1. The full freeze is in `vm/pip_freeze.txt`.

## 4. Exact commands
All Python commands ran from `~/V2X_SECURITY/repro-veremi-audit/veremi-audit/` with `../.venv/bin/python -u`.

| # | Command | rc | Wall time |
|---|---|---|---|
| 0 | `bash setup_env.sh` (venv + pinned deps) | 0 | ~2 min |
| 1 | `python3 -u fetch_data.py <ARCHIVE>` ×8 in parallel (Zenodo API MD5 check, resumable) | 0 | ~15 min |
| 2 | `bash wait_then_run.sh` → MD5 gate (8/8 OK) → `bash run_pipeline.sh` | | |
| 3 | `workspace/verify/v2_metrics.py` | 0 | 4 s |
| 4 | `workspace/sybilbench/run_ingest.py` (MAX_RECEIVERS=400, as shipped) | 0 | 259 s |
| 5 | `workspace/verify/v3b_pseudomap_full.py` | 0 | 108 s |
| 6 | `workspace/verify/v3c_identity_census.py` | 0 | 104 s |
| 7 | `workspace/sybilbench/exp1b_rate_baseline.py` | 0 | 139 s |
| 8 | `workspace/sybilbench/exp13_pseudonym_decode.py` | 0 | 56 s |
| 9 | `workspace/sybilbench/exp9_cascade.py` (default forest, 5 seeds, 8 archives) | 0 | 5632 s (1 h 34 min) |
| 10 | `workspace/sybilbench/exp14_single_factor.py` | 0 | 219 s |
| 11 | `workspace/paper/check_claims.py` (on the regenerated CSVs) | 0 | 1 s |
| 12 | `workspace/verify/v19_table_reproduction.py` (on the regenerated CSVs) | 0 | 1 s |
| 13 | `python ../compare_headlines.py ../results/headline_comparison.csv` (git HEAD vs regenerated) | 0 | <5 s |

The pipeline ran 04:29–06:18 (+06), about 1 h 49 min end to end.

## 5. Quick verification (no data, on the shipped results, VM; `vm/quick_verify_vm.log`)
| Check | Result |
|---|---|
| `v2_metrics.py` | SELFTEST PASS: rank-AUC and AP equal sklearn/scipy to machine precision |
| `v14_match_matrix.py --verify` | 21/21 corpus counts reproduce from the shipped matrix |
| `check_claims.py` | 312 claims checked, 0 failed |
| `v19_table_reproduction.py` | 7/7 tables match their files |

## 6. Headline claims vs. reproduced numbers
| Claim (README) | Paper / shipped | Reproduced from raw data |
|---|---|---|
| **C1** "seven progressively stricter protocols take AUC from 0.998 to 0.843" (GridSybil_0709, forest, mean of 5 seeds) | S0 0.9979 → S1 0.9973 → S2 0.9372 → S3 0.9310 → S4 0.8926 → S5 0.8339 → S6 0.8428 | **identical** (0.9979 / 0.9973 / 0.9372 / 0.9310 / 0.8926 / 0.8339 / 0.8428); seed SDs identical (S6 SD 0.1345) |
| C1, all 8 archives × 7 stages | 56 cells | 56/56 identical (AUC and seed SD) |
| **C2** "one untrained scalar (raw message count) exceeds AUC 0.99 on six of the eight Sybil archives" | 6/8: DataReplay 0.9958/0.9929, DoSRandom 0.9958/0.9935, DoSDisruptive 0.9958/0.9935; GridSybil 0.6346/0.6005 | **6/8, all 8 values identical** |
| C2 side: median inter-arrival scalar | 0.6569, 0.5761, 0.5437, 0.5344, 1.0, 1.0, 0.9999, 0.9996 | identical |
| **C3a** "pseudonyms encode the true sender in 86.5–100 % of identity pairs" | GridSybil 86.50 / 87.01 %, other 6 archives 100 % | **identical (86.5–100 %)**; pair counts identical (e.g. 112,191 for DoSRandomSybil_0709) |
| **C3b** "untrained decoder recovers the emitting vehicle 87.6 % vs 0.3 % permuted" | mean 0.8764 real / 0.0031 permuted (chance 0.0011) | **0.8764 / 0.0031**; all 8 per-archive accuracies identical |
| C4 "attacker prevalence fixed at 30 % of vehicles" | 30.00–30.04 % | identical |
| C5 single-factor add-back (GridSybil_0709 deltas) | GT key +0.1567, random folds +0.0803, native prevalence +0.0739, no jitter +0.0419, pseudonym +0.0162, rate features −0.0089 | identical |
| Paper-consistency checkers run on the *regenerated* CSVs | — | check_claims 312/312 pass; v19 7/7 tables ok |

The full comparison is in `results/headline_comparison.csv`: 164 rows, of which 140 have values on both sides and 24 are degenerate and empty on both sides. The largest absolute difference is 0.0.

**Byte-level differences** (`vm/git_diff_regenerated.patch`): after the rerun, `git status` lists only 3 of the regenerated CSVs as changed. The rest, including exp1b, exp13 and exp14, are byte-identical to the shipped files.
- `v3b_pseudomap.csv` and `v3c_identity_census.csv`: only the `secs` (runtime) column changed.
- `exp9_cascade.csv`: a single cell changed, `GridSybil_0709,S3_disjoint,auc_boot_lo_seed0` went from 0.9001 to 0.9002. This is a seed-0 bootstrap CI bound, not a headline number, and the difference is most likely float/BLAS last-digit noise between Windows/Py3.13 and Linux/Py3.12.

## 7. Observations relevant to our own work (not deviations)
- In the cascade, stages S4–S6 (3 % prevalence) are marked `degenerate` (empty) for all four `_1416` archives, in the shipped file and in ours alike. Too few attacker vehicles survive subsampling, so the headline 0.998 → 0.843 ladder rests on **GridSybil_0709 alone**. Its S4–S6 seed SDs are large (0.09–0.13), and the S6 seed-0 bootstrap CI is [0.364, 0.982].
- For the DoS archives every stage sits at AUC ≈ 1.0, and the trivial scalar already reaches 1.0 at S0/S1. The cascade gives no ladder there: those archives are saturated.
- Ingest caps parsing at 400 receivers per window (`MAX_RECEIVERS=400`), as the author designed. The numbers are therefore for that receiver sample, not for every receiver log.

## 8. Deviations from the author's setup
1. We used Python 3.12.3 on Linux rather than 3.13.7 on Windows 10 (MANIFEST). Library versions are identical. No effect beyond the one CI cell in §6.
2. The repo's `workspace/verify_datasets.py` needs `workspace/datasets/manifest.tsv`, which is not shipped. We replaced it with `vm_scripts/fetch_data.py`, which takes size and MD5 from the Zenodo API. All 8 archives passed MD5 on the first download. We did not hit the CRC failure that REPRODUCE.md warns about.
3. Not run, because they are outside the three headline claims: `exp1_linkage`, `exp10_sensitivity`, `v4`, `v5` (VeReMi 2018 physical layer), `v6`, `v8`/`v15`/`v16` (NextGen), `v9` (preprocessed derivative), `v10`, `v17`, `v18`, `v20`, `v21`. `v7`/`v11`/`v12` cannot run without the 92 corpus texts. They were checked only through the shipped matrix (v14). The paper PDF was not rebuilt.

## 9. Synced files (G: ← VM; every file SHA-256 verified, see §10)
- `vm/`: all logs (pipeline, timing.tsv, per-step logs, fetch logs, quick_verify_vm.log), `md5_verification.tsv`, `pip_freeze.txt`, `setup.log`, the scripts exactly as run, `git_diff_regenerated.patch`, `repo_commit.txt`, `SHA256SUMS_sync.txt`.
- `results/`: the regenerated `exp9_cascade.csv`, `exp1b_rate_baseline_v2.csv`, `exp13_pseudonym_decode.csv`, `exp14_single_factor.csv`, `v3b_pseudomap.csv`, `v3c_identity_census.csv`, plus `headline_comparison.csv`.
- `data/zenodo_20090854/`: the 8 Sybil zips and `_zenodo_metadata.json` (CC-BY-4.0, VeReMi Extension).
- `data/cache/`: the ingest outputs (`<archive>.parquet`, `.truth.json`, `.pseudomap.json`), 207 MB. To reuse them, copy into `veremi-audit/workspace/sybilbench/cache/`.
- `vm_scripts/`: local copies of the VM scripts.
- The VM copy stays in place at `~/V2X_SECURITY/repro-veremi-audit/`. Other agents (e.g. RxWitness) may read the datasets there, read-only.

## 10. SHA-256 verification
- On the VM, `sha256sum` was run over every file in the sync tree, giving 76 files listed in `vm/SHA256SUMS_sync.txt`. The tree was copied to G: with `tar -ch | tar -x` over ssh.
- Locally, `vm_scripts/verify_sync.ps1` recomputed `Get-FileHash -Algorithm SHA256` for every listed file. Result: **verified_ok=76 failed=0**, saved in `vm/sha256_local_verification.txt`. The 76 files are 8 zips, the Zenodo metadata, 24 cache files, 7 result CSVs and 36 VM logs/scripts.
- The 8 zips also matched the Zenodo MD5s on the VM (`vm/md5_verification.tsv`).

## 11. Blockers
None for the reproduction itself. Earlier there was a transient outage: the off-campus jump host was unreachable for about 30 min. It was resolved by switching to the direct campus route.
