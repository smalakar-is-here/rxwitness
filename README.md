# RxWitness: receiver-witness verification of V2X position claims

This repository holds the code, the pre-registration and the result tables for RxWitness. RxWitness tests a vehicle's claimed position against which nearby vehicles did and did not hear its broadcast. It also holds the leakage-free evaluation that compares it with sender-stream misbehavior detectors on VeReMi NextGen and VeReMi Extension.

## Contents

| Path | What it is |
|---|---|
| `PREREG.md` | The pre-registration (frozen 2026-12-20), with dated amendments A1–A21, Erratum E1, and the recorded outcomes |
| `src/rxw_core.py` | Data loading, witness indexing, isotonic reception curve p(d), the RxWitness likelihood and count-rule scores, and the features |
| `src/rxw_exp.py` | Baselines, split and tuning protocol, thresholding at 1% validation FPR, bootstrap CIs, DeLong tests |
| `src/run_ng_data.py`, `src/run_ext_data.py` | Drivers for VeReMi NextGen and VeReMi Extension |
| `src/adaptive.py`, `stress.py`, `stress_corr.py`, `recal.py`, `recal_robust.py`, `replay_diag.py`, `ext_defs.py`, `recal_ext.py`, `recal_a10.py`, `dense_adv.py`, `robust_a12.py`, `density_a13.py` | Add-on drivers, one per experiment (see the table below) |
| `src/analyze.py`, `src/analyze_a9.py`, `src/analyze_a11.py`, `src/analyze_a12.py`, `src/analyze_a13.py`, `src/fig_pub.py` | Aggregation into summary tables, and figures |
| `src/a14_core.py`, `a14_ng.py`, `a14_ext.py`, `score_a14.py` | A14 context reception model and A15 p-value fusion |
| `src/a17_privacy.py`, `a18_core.py`, `a18_ext.py`, `score_a17_a18.py` | A17 heard-list linkability, A18 location-aware reception map (Extension) |
| `src/mc_t2p_2d.py`, `src/mc_ranging.py` | A16 2-D unknown-power bound and A19 ranging checks (synthetic, GPU) |
| `src/a20_vm_prep.sh`, `a20_vm_fix.sh`, `a20_hz_kernel.py`, `a20_adapter.py`, `a20_reduce.py`, `a20_score.py` | A20: the public link-neighborhood Transformer pipeline of Hassanzadeh et al., run unchanged apart from the receiver-path fix and a probability adapter |
| `src/a21_vehigan.py`, `a21_build_multi.py`, `a21_combine.py` | A21: VehiGAN (WGAN-GP sender-stream ensemble) with its data loader ported to NextGen, and the ensemble scorer |
| `src/summarize_a8_a10.py`, `src/build_pool_kernel.sh` | A8/A10 summaries; builds a self-contained Kaggle kernel from `rxw_core.py`, `rxw_exp.py` and the named drivers |
| `src/run_1billion_campaign.c` | Monte Carlo checks of the bounds T2$'$, T3, Remark 1 and a shared-erasure model ($10^9$ synthetic Poisson trials; Supplementary Section S-II) |
| `src/mc_b1_fresh.py` | Fresh-seed rerun of the T3 framing check ($3\times10^9$ trials, numpy PCG64): `python src/mc_b1_fresh.py 20261223` |
| `src/fetch.py` | Downloads the dataset archives from Zenodo and checks each against Zenodo's MD5 |
| `results/summary/` | Aggregated tables (means over seeds, CIs, DeLong/Holm, A3–A13 summaries), plus `a14_scores.txt`, `a17_a18_scores.txt`, `a16_mc_t2p_2d.json`, `a19_mc_ranging.json`, `a20_scores.csv` and `a21_scores.csv` |
| `results/montecarlo/` | Output of `run_1billion_campaign.c`: our run (`h200_*`, 16-core Xeon, gcc 13.3) and a second run on another machine (`gemini_sandbox_*`), which shares part of its random streams with the first and is therefore not independent. `b1_fresh_3e9.txt` is the output of `mc_b1_fresh.py`, with new seeds |
| `results/runs/<run>/` | Per-seed raw outputs of every run (`*_main.csv`, `*_a3_main.csv`, colluder/loss CSVs, `*_data.json`, `*_overhead.json`) |
| `cupcarbon/` | The CupCarbon 8.3 illustration mentioned in Section V of the paper: SenScript sources (`scripts/`), the headless driver and generators (`tools/`), the generated projects (`sim/`), logs and `detection_sweep.csv` (`results/`) and the figures (`snapshots/`). See `cupcarbon/README.md` and `cupcarbon/SIM_REPORT.md` |
| `veremi-audit-repro/` | Our reproduction of the VeReMi audit (Muzammil, Zenodo 10.5281/zenodo.22397725): the VM scripts, the headline comparison tables and `REPRO_REPORT.md`. The audit's own code and the datasets are not redistributed; `vm_scripts/fetch_data.py` downloads them |
| `SHA256SUMS` | Checksums of every file in this repository |

The per-message bound dumps (`*_bound_raw.csv`, about 250 MB) and the ROC point files are not included. The drivers regenerate them.

## Erratum E1 (2026-12-22)

VeReMi NextGen stores its Test-split receiver files under Windows paths (`\`), while Train and Validation use `/`. On Linux, `parse_ng` took the receiver id with `os.path.basename`, which does not split on `\`, so in the Test split a sender could appear as a non-receiving witness of its own messages. `src/rxw_core.py` now normalises `\` to `/` first. highway\_2 (which uses `/`) and VeReMi Extension were unaffected. Every NextGen urban\_2 and 7 AM result was rerun with the same seeds and settings, and the files in `results/` are the corrected ones; the pre-fix versions remain in the git history. See `PREREG.md` (Erratum E1 and its rerun outcome) and Supplementary Section S-XIII of the paper.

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
