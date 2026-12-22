# RxWitness: receiver-witness verification of V2X position claims

This repository holds the code, the pre-registration and the result tables for RxWitness. RxWitness tests a vehicle's claimed position against which nearby vehicles did and did not hear its broadcast. It also holds the leakage-free evaluation that compares it with sender-stream misbehavior detectors on VeReMi NextGen and VeReMi Extension.

## Contents

| Path | What it is |
|---|---|
| `PREREG.md` | The pre-registration (frozen 2026-12-20), with dated amendments A1–A13 and the recorded outcomes |
| `src/rxw_core.py` | Data loading, witness indexing, isotonic reception curve p(d), the RxWitness likelihood and count-rule scores, and the features |
| `src/rxw_exp.py` | Baselines, split and tuning protocol, thresholding at 1% validation FPR, bootstrap CIs, DeLong tests |
| `src/run_ng_data.py`, `src/run_ext_data.py` | Drivers for VeReMi NextGen and VeReMi Extension |
| `src/adaptive.py`, `stress.py`, `stress_corr.py`, `recal.py`, `recal_robust.py`, `replay_diag.py`, `ext_defs.py`, `recal_ext.py`, `recal_a10.py`, `dense_adv.py`, `robust_a12.py`, `density_a13.py` | Add-on drivers, one per experiment (see the table below) |
| `src/analyze.py`, `src/analyze_a9.py`, `src/analyze_a11.py`, `src/analyze_a12.py`, `src/analyze_a13.py`, `src/fig_pub.py` | Aggregation into summary tables, and figures |
| `src/run_1billion_campaign.c` | Monte Carlo checks of the bounds T2$'$, T3, Remark 1 and a shared-erasure model ($10^9$ synthetic Poisson trials; Supplementary Section S-IX) |
| `src/fetch.py` | Downloads the dataset archives from Zenodo and checks each against Zenodo's MD5 |
| `results/summary/` | Aggregated tables (means over seeds, CIs, DeLong/Holm, A3–A13 summaries) |
| `results/montecarlo/` | Output of `run_1billion_campaign.c`: our run (`h200_*`, 16-core Xeon, gcc 13.3) and an independent run on another machine (`gemini_sandbox_*`) |
| `results/runs/<run>/` | Per-seed raw outputs of every run (`*_main.csv`, `*_a3_main.csv`, colluder/loss CSVs, `*_data.json`, `*_overhead.json`) |
| `cupcarbon/` | The CupCarbon 8.3 illustration (Supplementary Section S-III): SenScript sources (`scripts/`), the headless driver and generators (`tools/`), the generated projects (`sim/`), logs and `detection_sweep.csv` (`results/`) and the figures (`snapshots/`). See `cupcarbon/README.md` and `cupcarbon/SIM_REPORT.md` |
| `veremi-audit-repro/` | Our reproduction of the VeReMi audit (Muzammil, Zenodo 10.5281/zenodo.22397725): the VM scripts, the headline comparison tables and `REPRO_REPORT.md`. The audit's own code and the datasets are not redistributed; `vm_scripts/fetch_data.py` downloads them |
| `SHA256SUMS` | Checksums of every file in this repository |

The per-message bound dumps (`*_bound_raw.csv`, about 250 MB) and the ROC point files are not included. The drivers regenerate them.

## Data

The datasets are not redistributed here. `src/fetch.py` downloads them:

- **VeReMi NextGen:** Zenodo record 19665762. Scenarios `highway_2`, `urban_2` (2 AM) and `highway_7`, `urban_7` (7 AM).
- **VeReMi Extension:** Zenodo record 20090854, the `*_1416` archives.

```bash
pip install -r requirements.txt
python src/fetch.py data        # several GB
```

## Running

`run.sh` concatenates `rxw_core.py`, `rxw_exp.py` and the named drivers into one script, then runs it with the given environment variables. Results go to `runs/<tag>/results/`.

| Experiment | Drivers | Main variables |
|---|---|---|
| Official attacks, NextGen | `run_ng_data.py` | `RXW_SCEN=highway_2` (or `urban_2`, `highway_7`, `urban_7`), `RXW_ATTACKS`, `RXW_METHODS` |
| Adaptive suite (A1) | `run_ng_data.py adaptive.py` | `RXW_ATTACKS=` (empty), `RXW_FAMS=offset,replay,drift` |
| Shadowing stress (A2) | `run_ng_data.py stress.py` | `RXW_ATTACKS=`, `RXW_SIGMAS=2,6,10` |
| Deployment-local calibration and fused detector (A3) | `run_ng_data.py recal.py` | `RXW_A3_ATTACKS`, `RXW_A3_ADAPTIVE` |
| Colluders and loss under A3 (A4) | `run_ng_data.py recal_robust.py` | `RXW_ATTACKS= RXW_FAMS=` |
| Correlated shadowing (A5) | `run_ng_data.py stress_corr.py` | `RXW_ATTACKS=`, `RXW_SIGMAS`, `RXW_DC` |
| Replay-leak ablation (A6) | `run_ng_data.py replay_diag.py` | `RXW_ATTACKS=`, `RXW_A6_VARIANTS` |
| VeReMi Extension | `run_ext_data.py` | `RXW_EXT_ATT`, `RXW_FAMS` |
| Extension under A3 (A7) | `ext_defs.py recal_ext.py` | `RXW_EXT_ATT`, `RXW_WMAX` |
| Stratified threshold, cross-attack receiver learner, CaTCH without ART (A10) | `run_ng_data.py recal_a10.py` | `RXW_ATTACKS=` (empty), `RXW_SCEN`, `RXW_A10_CFGDIR` (folder of `<SCEN>_<cpo\|rpo>.csv`: the seed-0 `*_main.csv` of the same scenario and attack, used for frozen configs) |
| Dense-traffic offset sweep, T2 bound, colluders against GBDT+rcv-dist (A11) | `run_ng_data.py dense_adv.py` | `RXW_ATTACKS=` `RXW_FAMS=` (both empty), `RXW_SCEN`, `RXW_A10_CFGDIR` (as A10). Per-message bound dumps (`*_a11_bound_raw.csv`) are not included; `analyze_a11.py` summarizes them |
| Trimmed receiver learner, bound with train-area p(d) (A12) | `run_ng_data.py robust_a12.py`; seeds 3-4 of A11: `run_ng_data.py dense_adv.py` with `RXW_SEEDS=3,4` | as A11 |
| Witness-density sweep (A13) | `run_ng_data.py density_a13.py` | as A11, plus `RXW_KEEP` (fraction of witness vehicles kept) and `RXW_SEEDS=0,1,2,3,4` |

The Monte Carlo checks need no dataset and run in seconds on a multicore CPU:

```bash
mkdir -p rxwitness_campaigns/data
gcc -O3 -march=native -fopenmp src/run_1billion_campaign.c -lm -o b1e9
./b1e9 > run.log   # also writes rxwitness_campaigns/data/campaign_1billion_results.json
```

Seeds are fixed per thread, so the exact counts depend on the number of OpenMP threads; runs with different thread counts agree within their 95% intervals. These checks use synthetic Poisson witnesses, not VeReMi traces, and were not pre-registered.

Example:

```bash
./run.sh ng_highway_2 run_ng_data.py "RXW_SCEN=highway_2 RXW_SEEDS=0,1,2"
```

Common variables:

- `RXW_SEEDS`: seed list. The paper uses `0,1,2`; amendment A9 uses `0,1,2,3,4`.
- `RXW_NJ`: parallel jobs.
- `RXW_MAXF`: cap on files, for a quick probe.
- `RXW_DEVICE=cuda`: train the LSTM on a GPU.

A full NextGen scenario needs about 16–30 GB RAM and a few CPU hours.

## Verifying the results

```bash
sha256sum -c SHA256SUMS
python src/analyze_a9.py results   # expects the layout of the original results folder; see the script header
```

Every number in the paper comes from the files in `results/`. The aggregated tables are in `results/summary/`, and the per-seed values they come from are in `results/runs/`.
