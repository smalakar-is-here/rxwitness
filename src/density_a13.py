# PREREG amendment A13: witness-density sweep. The 7 AM traces are thinned by keeping each potential witness vehicle
# with probability RXW_KEEP (per folder and vehicle id, seeded), then the A11 analysis is repeated on the thinned witness set:
# rigid offset (v2), A3-ref calibration, rxw / count rule / gbdt_rcv, framing with one colluder, and the T2 bound.
# Runs after run_ng_data.py with RXW_ATTACKS="" RXW_FAMS="". Frozen seed-0 configs (same scenario) from RXW_A10_CFGDIR.
KEEP = float(os.environ.get("RXW_KEEP", "1.0")); CFGDIR = os.environ.get("RXW_A10_CFGDIR", "cfg")
A13, B13, C13 = [], [], []
def _cfg13(method):
    d = pd.read_csv(f"{CFGDIR}/{SCEN}_constantPositionOffset.csv")
    r = d[(d.family == "dataset:constantPositionOffset") & (d.method == method) & (d.seed == 0)]
    if not len(r) or not isinstance(r.cfg.values[0], str): raise RuntimeError(f"no cfg {SCEN} {method}")
    return json.loads(r.cfg.values[0])
C_RXW, C_CNT, C_GB = _cfg13("rxw"), _cfg13("count"), _cfg13("gbdt_rcv")
import lightgbm as _lgb
U = directions(T0); g = [5, 10, 20, 50, 100, 200, 300]
fold = T0.folder.values[W0.tid.values]
for seed in SEEDS:
    keep_w = np.ones(len(W0), bool)
    if KEEP < 1:  # re-draw the kept vehicle set per seed
        u = pd.util.hash_pandas_object(pd.DataFrame({"f": fold, "v": W0.vid.values, "s": np.full(len(W0), seed)}), index=False).values
        keep_w = (u % 1000003) / 1000003.0 < KEEP
    Wt = W0[keep_w].reset_index(drop=True)
    _k = pd.DataFrame({'f': fold, 'v': W0.vid.values, 'k': keep_w}).drop_duplicates(['f', 'v'])
    log('A13 thinning: vehicles', len(_k), 'kept frac', round(float(_k.k.mean()), 3), 'rows kept', round(float(keep_w.mean()), 3))
    rng = np.random.default_rng(seed)
    roles = assign_roles(T0, seed, TESTMASK)
    vehs_tv = np.unique(T0.veh[roles != "test"]); vehs_te = np.unique(T0.veh[roles == "test"])
    a_tv = rng.choice(vehs_tv, int(0.2 * len(vehs_tv)), replace=False); a_te = rng.choice(vehs_te, int(0.3 * len(vehs_te)), replace=False)
    par = {v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_tv))}; par.update({v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_te))})
    Ti = inject(T0, par, "offset", U); isben = ~Ti.veh.isin(set(par)).values
    y = Ti.y.values.astype(int); veh = Ti.veh.values; te = roles == "test"; tr = np.where(roles == "train")[0]
    att_v = set(np.unique(veh[y == 1])); ben_te = np.array(sorted(set(np.unique(veh[te])) - att_v))
    ref_v = set(np.random.default_rng(seed + 4242).choice(ben_te, max(1, int(0.10 * len(ben_te))), replace=False))
    isref = np.array([v in ref_v for v in veh]) & te; ev = te & ~isref
    Wf = select_W(Wt, Ti, Wmax); tid = Wf.tid.values
    rpm = float(Wf.rec.sum() / len(Ti))
    dcl = np.hypot(Wf.wx.values - Ti.px.values[tid], Wf.wy.values - Ti.py.values[tid])
    pdm = PD(dcl[isref[tid]], Wf.rec.values[isref[tid]]); Rlo, Rhi = pdm.Dp[C_CNT["lo"]], pdm.R[C_CNT["hi"]]
    s_rxw = window_mean(Ti, rxw_score(Wf, Ti, pdm, C_RXW), C_RXW["K"]); t_rxw = thr_at_fpr(s_rxw[isref], 0.01)
    F = stream_features(Ti).values; RF = receiver_features_W(Wf, Ti).values
    trs = tr if len(tr) <= MAXTRAIN else np.random.default_rng(seed).choice(tr, MAXTRAIN, replace=False)
    gbm = _lgb.LGBMClassifier(n_estimators=C_GB["n"], learning_rate=C_GB["lr"], num_leaves=C_GB["leaves"], min_child_samples=C_GB["mcs"],
                              subsample=0.8, subsample_freq=1, colsample_bytree=C_GB["col"], random_state=seed, n_jobs=NJ, verbose=-1)
    gbm.fit(np.hstack([F[trs], RF[trs]]), y[trs])
    s_gb = gbm.predict_proba(np.hstack([F, RF]))[:, 1]; t_gb = thr_at_fpr(s_gb[isref], 0.01)
    Nobs = count_contradictions(Wf, Ti, Rlo, Rhi)
    for meth, s, t in (("rxw", s_rxw, t_rxw), ("gbdt_rcv", s_gb, t_gb)):
        for d in [None] + g:
            mk = ev & (isben | (y == 1)) if d is None else ev & (isben | ((Ti.param.values == d) & (y == 1)))
            idx = np.where(mk)[0]
            r = eval_scores(y[idx], s[idx], t, veh[idx], n_boot=NBOOT, seed=seed)
            r.update({"scen": SCEN, "keep": KEEP, "rcv_per_msg": rpm, "method": meth, "seed": seed, "delta": "all" if d is None else d})
            A13.append(r)
    for f in (0, 1, 2):
        for d in g:
            mk = ev & (Ti.param.values == d) & (y == 1)
            A13.append({"scen": SCEN, "keep": KEEP, "rcv_per_msg": rpm, "method": f"count_f{f}", "seed": seed, "delta": d,
                        "tpr": float((Nobs[mk] > f).mean()), "fpr": float((Nobs[ev & isben] > f).mean())})
    pd.DataFrame(A13).to_csv(f"{RES}/{TAG}_a13_k{KEEP}_sweep.csv", index=False)
    # framing with c = 0, 1, 2 colluders
    ben = np.where(ev & isben)[0]; ben = ben if len(ben) <= 20000 else rng.choice(ben, 20000, replace=False)
    for c in (0, 1, 2):
        Wc = add_colluders(Wf, Ti, ben, c, "frame", Rlo, Rhi, np.random.default_rng(seed + 900 + c))
        Nc = count_contradictions(Wc, Ti, Rlo, Rhi); RFc = receiver_features_W(Wc, Ti).values
        C13.append({"scen": SCEN, "keep": KEEP, "rcv_per_msg": rpm, "seed": seed, "colluders": c,
                    "gbdt_rcv": float((gbm.predict_proba(np.hstack([F[ben], RFc[ben]]))[:, 1] > t_gb).mean()),
                    **{f"count_f{f}": float((Nc[ben] >= f + 1).mean()) for f in (0, 1, 2)}})
    pd.DataFrame(C13).to_csv(f"{RES}/{TAG}_a13_k{KEEP}_colluders.csv", index=False)
    # T2 bound (count rule), up to 15k attack messages
    dtr = np.hypot(Wf.wx.values - Ti.tx.values[tid], Wf.wy.values - Ti.ty.values[tid]); pt = pdm(dtr)
    q = pt * (dcl > Rhi) + (1 - pt) * (dcl < Rlo)
    ids = np.where(ev & (y == 1))[0]; ids = ids if len(ids) <= 15000 else rng.choice(ids, 15000, replace=False)
    sel = np.isin(tid, ids); qg = dict(tuple(pd.DataFrame({"tid": tid[sel], "q": q[sel]}).groupby("tid").q))
    for i in ids:
        qs = qg.get(i, pd.Series([], dtype=float)).values
        for f in (0, 1, 2):
            B13.append({"scen": SCEN, "keep": KEEP, "seed": seed, "delta": Ti.param.values[i], "f": f,
                        "pred_evade_pb": poisson_binomial_cdf(qs, f), "obs_evade": float(Nobs[i] <= f)})
    pd.DataFrame(B13).to_csv(f"{RES}/{TAG}_a13_k{KEEP}_bound_raw.csv", index=False)
    log("A13 keep", KEEP, "seed", seed, "rcv/msg", round(rpm, 2), "done")
log("A13 DONE")
