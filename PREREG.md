# PREREG: RxWitness experiments (pre-registration)

Frozen: 2026-12-20, before any detector score on any test split was computed. Only dataset *structure* had been inspected at that point: file layout, field names and copies per messageID, from Kaggle kernel rxw-probe (logs/probe*).
Amendments go at the end, dated, and say whether test results had been seen.

## 1. Research questions and hypotheses

| ID | Hypothesis | Primary metric | Pass criterion (decided now) |
|---|---|---|---|
| H1 | Sender-stream detectors are at chance against the shifted-replay attack (T1). | TPR at the 1%-FPR threshold, message level | Upper 95% CI of TPR ≤ 0.05 for every sender-stream baseline. |
| H2 | RxWitness detects position offsets that sender-stream detectors miss. | TPR@1%FPR on the adaptive offset sweep δ ∈ {5,10,20,50,100,200,300} m, and on the shifted replay | RxWitness TPR@1%FPR ≥ 0.5 for δ ≥ 50 m on both NextGen scenarios. Its lower CI exceeds the best baseline's upper CI at δ ≥ 50 m. |
| H3 | The T2 Poisson-binomial prediction tracks the empirical evasion rate. | Per-δ predicted P_evade (calibrated p(d), witness positions only) vs. observed | Mean absolute error ≤ 0.10 over the δ grid, reported per scenario. A failure is reported as a failure, with a regime analysis. |
| H4 | Colluders: evasion grows and framing falls with f as T2/T3 predict. | Evasion rate and framing rate vs. f ∈ {0,1,2,3} | Monotone in f. Framing rate with f colluders and rule C_f is 0 (disk) or ≤ the T3 lossy bound. |
| H5 | Random splits inflate baselines relative to the leakage-free protocol. | ΔAUROC (random − leakage-free) per baseline | ΔAUROC > 0 with a bootstrap CI excluding 0 for at least one baseline. Its size is reported either way. |
| H6 | Robustness to report loss. | TPR@1%FPR at δ = 50 and 100 m vs. report-loss rate {0,10,20,30}% | TPR at 30% loss is ≥ 0.8 × TPR at 0% loss. |
| H7 (dataset attacks) | On the official position-type attacks (NextGen constantPositionOffset, randomPositionOffset, positionMirroring, suddenStop; Extension ConstPos/ConstPosOffset/RandomPos/RandomPosOffset/EventualStop), RxWitness alone is ≥ the best baseline in AUROC. | AUROC with DeLong test, TPR@1%FPR | Reported per attack. No overall "wins" claim unless the DeLong p < 0.05 after Holm correction across attacks. |

Non-position attacks (speed, heading, acceleration, time delay, DoS, Sybil, replay) are **out of RxWitness's scope** by design. They are reported only for the fused variant and for completeness. RxWitness is not expected to beat baselines on them.

## 2. Data

- **VeReMi NextGen** (Zenodo 19665762). Scenarios InTAS_highway_2 and InTAS_urban_2: the base data (no misbehaviour) and the official attack archives listed in H7, plus the others for completeness if time allows.
  The *official Test folder* (a separate simulation and area) is the held-out test set. The official Train and Validation folders are re-split **vehicle-disjoint** (by sender_id true vehicle, 85/15, seed-specific) into train and validation.
- **VeReMi Extension** (Zenodo 20090854). The 1416 (lower-density) archives for ConstPos, ConstPosOffset, RandomPos, RandomPosOffset, EventualStop and DataReplay, with a vehicle-disjoint 70/15/15 split by true sender id (seeded).
  The hiwa-1101 `splits_vehicles.csv` is used if it covers the archives; otherwise our own seeded split, recorded in results/splits_manifest.json.
- **Adaptive suite:** our own content-only injection on the NextGen **base** traces. Every receiver copy of an attacker's message gets the same modified content, so the reception set stays the physical one (Risk R1). Attackers are chosen at random from senders at prevalence π ∈ {3,10,30}% of vehicles (per seed).
  - (a) along-road offset δ ∈ {5,10,20,50,100,200,300} m, applied along the sender's own heading. All kinematics are preserved and the trajectory is shifted rigidly (a constant offset).
  - (b) shifted replay: the attacker broadcasts the trajectory of *another* benign vehicle, recorded at a different time on the same scenario, re-timestamped. Its stream is a genuine benign stream (T1 corollary).
  - (c) slow drift: the offset grows linearly from 0 to δ_max ∈ {20,50} m over 30 s.
  - (d) power control: emulated by deleting receptions at receivers farther than r from the true position, r ∈ {0.5,0.75}·R_95, where R_95 is the 95th-percentile benign reception distance.
  - (e) colluders f ∈ {0,1,2,3}. Evasion: colluders file false "received" reports from positions near p̂ and false "not received" reports. Framing: colluders target honest senders with false reports.
  - (f) report loss {0,10,20,30}%: witness reports dropped at random.

## 3. Leakage-free protocol (primary)

- Vehicle-disjoint splits, as in §2.
- **Banned features:** message counts or rates, pseudonym counts, sender_id, sender_alias, messageID, any identifier, receiver id, absolute time, and `m_road_log_density` or any density/neighbour-count feature for the learned baselines.
  RxWitness uses witness *positions and reception outcomes*. This is its defining input, not a shortcut, and it is reported separately.
- Thresholds are fixed at **1% FPR on benign validation messages** (validation-split senders only) and applied unchanged to test. A secondary threshold at 0.1% FPR is also reported.
- Test prevalence is resampled to 3, 10 and 30% attacker vehicles. Precision and F1 are reported at each.
- **Inflation contrast (H5):** a random 70/30 message-level split with count and identity features allowed (P3 style). Reported only to quantify inflation.

## 4. Methods

- **RxWitness (ours).** Per message m with claimed position p̂ and witness set W(m), meaning honest vehicles with a known position at sendTime within W_max = 1.5·R_99 of p̂:
  - LLR-score = −Σ_w log P(o_w | ‖y_w − p̂‖), where o_w ∈ {received, not}, under the calibrated p̂(d), minus its expectation under the claim. A trimmed variant drops the f most incriminating terms.
  - GLRT variant: the max over a power scale s ∈ {0.5, 0.6, …, 1.0}.
  - Count variant C_f: contradictions with R_lo and R_hi set from benign-train quantiles.
  - p(d) is calibrated by isotonic regression on **benign train-split** messages only.
  - Message score; sender-level score = mean over the last K ∈ {1,5,10} messages of the same pseudonym.
- **RxWitness+GBDT (fused).** A LightGBM classifier on the witness statistics plus sender-stream features.
- **Baselines** (equal budget: 20 random-search configurations each, selected on validation AUROC; 3 seeds):
  1. CaTCH/F2MD-style plausibility checks, reimplemented (position–speed consistency, max speed, max acceleration, heading consistency, ART). The check thresholds are tuned in the same 20-config budget.
  2. Sender-stream GBDTs: XGBoost, LightGBM and RandomForest on kinematic features and their deltas over the last 1–5 messages of the same pseudonym.
  3. GBDT + receiver context: model 2 plus receiver–claim distance (single-receiver witness, as in hiwa-style receiver-observable features).
  4. LSTM sequence classifier over the last 10 messages of a pseudonym (CPU, small).
  5. PAMPOS-style benign-only next-step predictor: a GBDT regression of the next claimed position from the last 5 messages, with the error as the score. It trains on benign data only.
  6. ART: a single receiver flags if the claim is farther than R_hi.
  7. Neighbour vote: the fraction of receivers with distance > R_hi, plus non-receivers within R_lo, with no probabilistic model. This is the classic heuristic witness baseline.
- RxWitness's own hyperparameters (R_lo/R_hi quantiles, W_max, K, trim) get the same 20-configuration budget on validation.

## 5. Statistics

- Seeds 0, 1, 2 cover attacker selection, injection randomness, splits and model seeds. Five seeds are run if compute allows; the number run is reported.
- 95% CIs come from a **sender-cluster bootstrap** (1000 resamples, resampling true vehicles) on test.
- AUROC differences: a DeLong test (message level) plus a paired cluster-bootstrap CI for ΔAUROC. Holm correction is applied across attacks within a table.
- Every number in RESULTS.md cites its results file.

## 6. Stopping and reporting rules

- All pre-registered cells are reported, including failures.
- No hyperparameter is changed after seeing test metrics. If a bug forces a rerun, it is logged in PROGRESS.md with the reason.
- Gaps in compute (VM unreachable, Kaggle limits) are documented. Any cell that did not run is marked "not run".

## Amendments

**A1 (2026-12-20 ~16:00, made AFTER seeing NextGen highway_2 adaptive-suite test results).**
- **Problem.** The first injection (v1) applied the offset along the *per-message* direction of travel. That direction is estimated from consecutive noisy GNSS positions, so the claimed trajectory jittered by about δ·Δθ. This contradicts the pre-registered intent ("all kinematics preserved and the trajectory shifted rigidly"). Sender-stream detectors exploited the artifact; for example, LightGBM reached TPR@1%FPR ≈ 0.55 at δ = 200 m.
- **Second problem.** Replay v1 used a nearest-earlier-message lookup, which can duplicate or skip states.
- **Fix (v2).** One rigid offset vector per attacker, equal to its mean direction of travel. Replay now interpolates the attacker's own trajectory at exactly t − τ.
- **What else changed.** Nothing: no hyperparameters, metrics or thresholds. Test sets are regenerated with the same seeds.
- **Reporting.** v1 results are kept in `runs_v1/` on the VM and in `results/v1_artifact/`, and are reported as an injection-artifact finding, not as the main result. The official dataset attacks (Table B) are unaffected, because they use no injection.

**A3 (2026-12-20 ~17:10). Written before any score was computed under this protocol.** What had been seen: under the original protocol, urban_2 witness scores reached AUROC 0.85–0.90 but a test FPR of about 1.0 at the validation threshold, because the test simulation covers a different area. A3 adds a second, **deployment-local calibration protocol**. The original protocol's results stay reported.

- **Assumption, met in deployment without attack labels.** Each deployment area has a small set of *reference transmitters* whose honesty is known by construction: RSUs, or a certified fleet such as buses or municipal vehicles. Their broadcasts are heard by ordinary vehicles exactly like other traffic.
  - Emulation: a seeded 10% of the *benign* test-area vehicles act as reference transmitters. They are **removed from evaluation**.
  - The ground-truth benign status of these 10% stands in for "trusted by construction". No other test label is used.
- **A3-ref.** p(d) is re-fitted (isotonic) on the witness pairs of reference-transmitter messages in the test area. The 1%-FPR threshold is set on reference-transmitter scores.
- **A3-unsup** (variant). p(d) is fitted on *all* unlabelled test-area witness pairs. It is trimmed once: fit, score, drop the top 20% of messages by score (attacker prevalence is assumed ≤ 20%), refit. The threshold still comes from reference transmitters.
- **Fixed configurations, no new tuning.** The RxWitness and LightGBM configurations are the ones selected on validation for `dataset:constantPositionOffset`, seed 0, of the same scenario. The sender-stream LightGBM is trained on training-area labels as before; its threshold is also re-set on reference transmitters.
- **Headline fused detector (pre-registered here).** RxW+LGBM-maxp = max(F_ref,rxw(s_rxw), F_ref,lgbm(s_lgbm)), where F_ref is the empirical CDF of each score on reference-transmitter messages. Its threshold is set at 1% FPR on reference messages. This is score-level fusion with no retraining.
  - It is the paper's headline configuration because the two signals cover different attack classes: witness evidence covers kinematically consistent position lies, and sender-stream evidence covers kinematic inconsistencies.
  - It is reported for every A3 cell next to its two components.
- **Cells.** NextGen highway_2 and urban_2: official attacks CPO, RPO, positionMirroring, suddenStop, constantSpeedOffset, plus the v2 adaptive offset (δ grid) and replay (τ grid). Seeds 0–2.
- **Metrics.** As in §1 and §5. **H8 (new):** under A3-ref, the realised test FPR of RxWitness is ≤ 0.02 in urban_2. Pass if the mean over seeds is ≤ 0.02.

**A2 (2026-12-20, before any stress result).** A channel stress test was added (`src/stress.py`): receptions are re-drawn from a log-normal-shadowing model with σ ∈ {2, 6, 10} dB. This was added because the NextGen channel turned out to be nearly an ideal disk (Risk R2).

**A4 (2026-12-20, about 23:50). Written before any score was computed under this protocol.** What had been seen: the final run set showed that the urban_2 colluder (H4) and report-loss (H6) rows in `colluders.csv` and `loss.csv` used the original calibration, whose urban test FPR is about 1.0, so those rows cannot be interpreted. No A3 score for these two experiments had been computed or viewed. A4 reruns H4 and H6 on urban_2 under the A3-ref protocol only, with no other change:
- **Attack and draws:** the v2 `offset` family, with the same grid and the same attacker, role and reference-transmitter draws as `recal.py` (seeds 0, 1, 2).
- **Calibration:** p(d) is fitted on reference-transmitter witness pairs in the test area. Every threshold is set at 1% FPR on reference-transmitter scores. Evaluation uses test messages from non-reference vehicles.
- **RxWitness config:** the tuned seed-0 config from the original urban run (`_cfg("rxw")`), as in A3. The count-rule radii are Rlo = Dp[lo] and Rhi = R[hi] of the A3-ref p(d), with lo/hi from the tuned `count` config.
- **H4:** evasion rate for trim f ∈ {0..3} at δ ∈ {50, 100}, and the framing rate for c ∈ {0..4} colluders (K = 1). Both use the same code paths as `adaptive.py`, with the thresholds replaced as above.
- **H6:** report loss ρ ∈ {0, 0.1, 0.2, 0.3}. p(d) stays as fitted on the full reference set, and the threshold is recomputed on the lossy reference scores. TPR is measured at δ ∈ {50, 100}, plus the realised test FPR.
- **Reporting:** results go in new files (`*_a4_colluders.csv`, `*_a4_loss.csv`) and are reported alongside the original-protocol rows, which stay. The original urban rows are labelled "invalid: threshold transfer failure".
- **A4 scope extension (2026-12-21, about 00:05, before any A4 score existed).** The same A4 procedure is also run on highway_2 (`runs/hw2_a4`), so the robustness table reports both scenarios under one protocol. Nothing else changes.

**A5–A8 (2026-12-21, about 00:40). Written before any code for them had run.** They address issues 2, 3 and 5 of the strict internal review (manuscript/WRITING_LOG.md) and the Extension negative result (RESULTS.md §F3). Every outcome is reported whatever its direction. Seeds 0–2, 1%-FPR thresholds, and sender-cluster bootstrap CIs as in §5.

- **A5. Correlated shadowing (tests T2's independence assumption; review issue 5).** highway_2, v2 offset family, exactly as `stress.py`, except the reception redraw uses spatially correlated shadowing. A static Gaussian random field F over the map (10 m grid, Gaussian-kernel correlation length d_c) gives link shadowing S = σ·(F(witness) + F(true transmitter))/√2, and p_rec = Φ(−(10·3·log10(d/250) + S)/σ_0), with σ_0 = 1 dB of residual independent noise. Grid: σ ∈ {6, 10} dB × d_c ∈ {20, 100} m. Primary readout: bound-vs-empirical MAE (as in H3), compared with the independent channel at the same σ. **Prediction:** MAE grows with d_c. If MAE stays ≤ 0.02 at d_c = 100 m, we report T2 as robust to this correlation level.
- **A6. Replay-leak diagnosis (review issue 2).** highway_2, v2 replay family (τ ∈ {2, 5, 10} s). Five injection variants: `v2` (current); `noise` (add the message's own benign GNSS residual px−tx to the replayed position); `nojump` (the attacker transmits nothing until replay can start, so the onset discontinuity is removed; rows are dropped and witness ids remapped); `head` (circularly interpolated heading); `all` (noise + nojump + head). Methods: rxw, count, lgbm, xgb, catch, lstm. **Decision rule:** a variant explains the leak if sender-only AUROC on replay drops to ≤ 0.55 under it. If none does, report that the leak remains unexplained.
- **A7. Extension under A3.** The six VeReMi Extension archives scored with the A3 protocols (orig, a3ref, a3unsup) and the max-ECDF fusion, using `recal.py` logic. Configs are frozen from the seed-0 tuning of the original Extension run (`src/ext_tuned_a7.json`; no retuning). Reference transmitters are 10% of benign test vehicles. **Question:** does deployment-local calibration recover RxWitness on ConstPosOffset (original AUROC 0.595)? Either answer is reported.
- **A8. Dense traffic (NextGen 7 AM; review issue 3).** highway_7 (uiu VM) and urban_7 (Kaggle). Official attacks constantPositionOffset and randomPositionOffset, each a separate job. Run `run_ng_data.py` (leakage-free, as for 2 AM) followed by `recal.py` (A3), configs tuned on validation within the run. **Compute constraint, declared now:** the method set is reduced to rxw, count, vote, art, catch, lgbm, gbdt_rcv and fused (xgb, rf, lstm and pampos are dropped to fit the 12-hour Kaggle limit). **Prediction (from T2):** RxWitness TPR at 1% FPR on constantPositionOffset is higher at 7 AM than at 2 AM in the same scenario type.
- **A8b (2026-12-21, about 01:10, before any 7 AM LSTM score existed).** The LSTM baseline, dropped from A8 for Kaggle's time limit, is restored for urban_7 (constantPositionOffset and randomPositionOffset) on the H200 GPU (`RXW_DEVICE=cuda`). Same protocol, the same 20-configuration tuning budget and the same 150k training-sequence cap as the CPU LSTM. Only the device changes, and GPU floating-point results can differ slightly from CPU. Reported next to the A8 methods for the same scenario. highway_7 LSTM follows if the H200 download completes.
- **A9 (2026-12-21, about 01:15): five-seed replication, invoked under §5 ("five seeds are run if compute allows").** Seeds 0–4, with every pipeline unchanged and tuning on the first seed as before (so seeds 0–2 are rerun too, for consistent tuning). Cells: NextGen highway_2 and urban_2 official attacks (one job per scenario × attack, all 12 methods); the A3 protocols with fusion for both scenarios (official attacks + adaptive grids); the highway_2 adaptive suite (offset, replay, drift); and the six VeReMi Extension archives. Reported as the headline numbers wherever it completes, with the 3-seed values kept and any difference larger than the CI noted.

- **Outcomes recorded 2026-12-21 (after the runs, not amendments):** A8 prediction (higher RxW TPR at 7 AM) not met at the 1% operating point under A3-ref (0.26/0.24 vs 0.42/0.43), AUROC higher; GBDT+rcv-dist outranks RxW on constant offset at 7 AM. A8b LSTM (urban_7, GPU) at chance on constant offset (AUROC 0.506). highway_7 LSTM run afterwards on the H200 GPU, same protocol: AUROC 0.461 on constant offset, 1.000 on random offset. A9: all headline numbers within 0.03 of the 3-seed values; see RESULTS.md F7, F8.

- **A10 (2026-12-21, written before any A10 score exists; prompted by external review).** Driver `src/recal_a10.py`, run after `run_ng_data.py` (`RXW_ATTACKS=""`). Scenarios highway_2, urban_2, highway_7, urban_7; attacks constantPositionOffset (cpo) and randomPositionOffset (rpo); seeds 0, 1, 2; protocols `orig` (p(d) from train benign, thresholds on validation benign) and `a3ref` (p(d) and thresholds on reference transmitters, as A3). Configurations are frozen from the existing runs (seed-0 configs of the same scenario and attack); no retuning.
  - **A10a, witness-count-stratified threshold (label-free).** `rxw_strat`: the RxWitness score minus a threshold chosen per bin of the number of candidate witnesses of the message (window-averaged like the score). Five bins at the 20/40/60/80% quantiles of the calibration messages; each bin's threshold at 1% FPR on the calibration messages in that bin (global threshold if a bin has fewer than 200 calibration messages). Uses no attack label. **Predictions:** (i) under a3ref at 7 AM the realized test FPR of `rxw_strat` is within [0.005, 0.02] in both scenarios, against 0.020 to 0.029 for the global threshold; (ii) under a3ref, `rxw_strat` TPR on cpo at 7 AM is at least its 2 AM value in the same scenario type (the T2 density prediction that A8 failed at the operating point).
  - **A10b, supervised receiver learner without in-distribution labels.** `gbdt_rcv` (stream + receiver-distance features, LightGBM, trained on training-area labels of the same attack; thresholds per protocol) and `gbdt_rcv_x`, the same model trained on the *other* attack's labels (cpo <-> rpo) and tested on this attack. **Prediction:** on cpo, `gbdt_rcv_x` AUROC is below RxWitness AUROC in at least three of the four scenarios (a learner trained on a different attack does not transfer; the label-free score does not need to).
  - **A10c, CaTCH-style without ART.** `catch_noart`: the CaTCH-style plausibility checks with the ART term removed (frozen config otherwise), so the sender-only baseline group contains only sender-stream evidence. **Prediction:** AUROC on cpo at most 0.55 in every scenario.
  - Reported in full whatever the outcome; A3 numbers are not replaced.

- **A10 outcomes recorded 2026-12-21 (after the runs, not amendments; RESULTS.md F9):** A10a(i) fails: `rxw_strat` a3ref cpo test FPR at 7 AM 0.043 (highway_7) and 0.020 (urban_7), so highway_7 is outside [0.005, 0.02]. A10a(ii) fails: a3ref cpo TPR at 7 AM 0.394 / 0.354 vs 2 AM 0.450 / 0.428. A10b fails: `gbdt_rcv_x` cpo AUROC 0.572, 0.650, 0.936, 0.919 (hw2, ub2, hw7, ub7) vs RxW a3ref 0.799, 0.774, 0.888, 0.848, so it is below RxW in only 2 of 4 scenarios (the two 2 AM ones); at 7 AM it holds the FPR budget (0.015 / 0.009). A10c holds: `catch_noart` cpo AUROC 0.50-0.54 in every scenario and protocol. RxW and gbdt_rcv reproduce the A3/A8 values.

- **A11 (2026-12-21, written before any A11 code has run or any A11 score exists).** Driver `src/dense_adv.py`, run after `run_ng_data.py` (`RXW_ATTACKS="" RXW_FAMS=""`). Scenarios highway_2, urban_2, highway_7, urban_7; seeds 0, 1, 2; the v2 rigid offset family with the same attacker draws as `adaptive.py`/`recal.py` (δ ∈ {5, 10, 20, 50, 100, 200, 300} m); A3-ref protocol only (p(d) and all thresholds from reference transmitters, 10% of benign test vehicles, evaluation on the rest). Frozen seed-0 configs (rxw, count, gbdt_rcv) of `dataset:constantPositionOffset` of the same scenario; no retuning. GBDT+rcv-dist is trained on training-area labels of the injected offset family (all δ). Motivation: the T2 density prediction has only been tested at 2 AM, and the paper's deployment rule recommends the receiver-feature learner in dense traffic without any collusion evaluation.
  - **A11a, offset sweep and bound in dense traffic.** Per δ: TPR/AUROC of rxw and gbdt_rcv at the 1%-reference-FPR threshold, and count-rule detection N > f (f = 0..3) with its realized test FPR. Bound: Poisson-binomial T2 prediction of count-rule evasion vs observed, per message (up to 40k attack messages per seed). **Predictions:** (i) at 7 AM, rxw TPR at δ = 50 m is at least 0.5 in both scenarios (H2, which failed at 2 AM); (ii) rxw TPR at 7 AM is at least the 2 AM value of the same scenario type at every δ ≥ 20 m; (iii) bound MAE ≤ 0.02 for every f at 7 AM.
  - **A11b, colluding witnesses against the receiver learner.** Colluders are modelled exactly as in H4 (`add_colluders`): framing colluders report an impossible reception at 1.5·Rhi from an honest sender's claim; support colluders report a reception within Rlo/2 of an attacker's claim. c ∈ {0..4}, on up to 20k honest (framing) or attack (evasion, δ ∈ {50, 100}) evaluation messages. Methods: count rule (f = 0..3), trimmed RxW (K = 1, trim f, threshold from reference messages as in A4), and gbdt_rcv (trained on clean data, receiver features recomputed with the colluder rows, threshold unchanged). **Predictions:** (i) gbdt_rcv framing rate with c = 1 is at least 0.10 in every scenario, while the count rule with f ≥ c stays at most 0.02 (T3); (ii) at 7 AM, gbdt_rcv evasion at δ = 100 m rises by at least 0.10 from c = 0 to c = 2 support colluders.
  - Scope declared now: gbdt_rcv is not adversarially trained against colluder rows; a learner trained with such rows is out of scope and is not claimed either way. All outcomes reported whatever their direction.

- **A11 outcomes recorded 2026-12-21 (after the runs, not amendments; RESULTS.md F10):** A11a(i) fails: rxw TPR at δ = 50 m at 7 AM is 0.103 (highway_7) and 0.145 (urban_7), against 0.290 / 0.311 at 2 AM. A11a(ii) fails: rxw 7 AM TPR is below 2 AM at δ = 20, 50 and 100 m. A11a(iii) fails: bound MAE at 7 AM is 0.040-0.048 (highway_7) and 0.016-0.045 (urban_7); the signed error is negative there (observed evasion above the prediction), so the bound is not conservative in dense traffic. Not predicted, reported: the count rule does gain from density (f = 1 detection at δ = 50 m 0.009 / 0.020 at 2 AM vs 0.321 / 0.372 at 7 AM, at test FPR ≤ 0.005). A11b(i) holds for the learner: gbdt_rcv framing with c = 1 is 1.000 in all four scenarios; the count-rule part holds for f ≥ c + 1 (≤ 0.005) but not for f = c at 7 AM (0.052 / 0.040, the honest base rate of the count rule there). Not predicted, reported: trimmed RxW framing at 7 AM stays at 0.015-0.080 for c ≤ 4 at every trim level. A11b(ii) fails: support colluders raise gbdt_rcv evasion at δ = 100 m by only 0.036 / 0.029 at 7 AM (c = 0 to 2).
