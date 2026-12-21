# PREREG amendment A11: (a) rigid-offset sweep + T2 bound check under A3-ref in sparse and dense traffic;
# (b) colluding witnesses against GBDT+rcv-dist (receiver-feature learner), next to the count rule and trimmed RxW.
# Runs after run_ng_data.py with RXW_ATTACKS="" RXW_FAMS="". Frozen seed-0 configs from RXW_A10_CFGDIR/<SCEN>_constantPositionOffset.csv.
A11, BND, COL = [], [], []; CFGDIR = os.environ.get("RXW_A10_CFGDIR", "cfg")

def _cfg11(method):
    d = pd.read_csv(f"{CFGDIR}/{SCEN}_constantPositionOffset.csv")
    r = d[(d.family == "dataset:constantPositionOffset") & (d.method == method) & (d.seed == 0)]
    if not len(r) or not isinstance(r.cfg.values[0], str): raise RuntimeError(f"no cfg {SCEN} {method}")
    return json.loads(r.cfg.values[0])

C_RXW, C_CNT, C_GB = _cfg11("rxw"), _cfg11("count"), _cfg11("gbdt_rcv"); log("A11 cfgs", C_RXW, C_CNT, C_GB)
U = directions(T0); g = [5, 10, 20, 50, 100, 200, 300]
for seed in SEEDS:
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
    Wf = select_W(W0, Ti, Wmax); tid = Wf.tid.values
    dcl = np.hypot(Wf.wx.values - Ti.px.values[tid], Wf.wy.values - Ti.py.values[tid])
    pdm = PD(dcl[isref[tid]], Wf.rec.values[isref[tid]]); Rlo, Rhi = pdm.Dp[C_CNT["lo"]], pdm.R[C_CNT["hi"]]
    # scores
    s_rxw = window_mean(Ti, rxw_score(Wf, Ti, pdm, C_RXW), C_RXW["K"]); t_rxw = thr_at_fpr(s_rxw[isref], 0.01)
    F = stream_features(Ti); RF = receiver_features_W(Wf, Ti)
    trs = tr if len(tr) <= MAXTRAIN else np.random.default_rng(seed).choice(tr, MAXTRAIN, replace=False)
    Xtr = np.hstack([F.values[trs], RF.values[trs]])
    import lightgbm as _lgb  # same estimator and parameters as fit_predict_gbdt("lgbm", ...), kept as an object for re-scoring
    gbm = _lgb.LGBMClassifier(n_estimators=C_GB["n"], learning_rate=C_GB["lr"], num_leaves=C_GB["leaves"], min_child_samples=C_GB["mcs"],
                              subsample=0.8, subsample_freq=1, colsample_bytree=C_GB["col"], random_state=seed, n_jobs=NJ, verbose=-1).fit(Xtr, y[trs])
    def gb_score(RFm, rows): return gbm.predict_proba(np.hstack([F.values[rows], RFm[rows]]))[:, 1]
    s_gb = gb_score(RF.values, np.arange(len(Ti))); t_gb = thr_at_fpr(s_gb[isref], 0.01)
    Nobs = count_contradictions(Wf, Ti, Rlo, Rhi)
    log("A11 seed", seed, "Rlo", Rlo, "Rhi", Rhi, "ref msgs", int(isref.sum()))
    # ---- (a) offset sweep, A3-ref
    for meth, s, t in (("rxw", s_rxw, t_rxw), ("gbdt_rcv", s_gb, t_gb)):
        for d in [None] + g:
            mk = ev & (isben | (y == 1)) if d is None else ev & (isben | ((Ti.param.values == d) & (y == 1)))
            idx = np.where(mk)[0]
            r = eval_scores(y[idx], s[idx], t, veh[idx], n_boot=NBOOT, seed=seed)
            r.update({"scen": SCEN, "method": meth, "protocol": "a3ref", "seed": seed, "delta": "all" if d is None else d})
            A11.append(r)
    for f in range(4):
        for d in g:
            mk = ev & (Ti.param.values == d) & (y == 1)
            A11.append({"scen": SCEN, "method": f"count_f{f}", "protocol": "a3ref", "seed": seed, "delta": d,
                        "tpr": float((Nobs[mk] > f).mean()), "fpr_test": float((Nobs[ev & isben] > f).mean())})
    pd.DataFrame(A11).to_csv(f"{RES}/{TAG}_a11_sweep.csv", index=False)
    # ---- (a) T2 bound: predicted vs observed count-rule evasion, A3-ref p(d)
    dtr = np.hypot(Wf.wx.values - Ti.tx.values[tid], Wf.wy.values - Ti.ty.values[tid]); ptrue = pdm(dtr)
    q = ptrue * (dcl > Rhi) + (1 - ptrue) * (dcl < Rlo)
    ids = np.where(ev & (y == 1))[0]; ids = ids if len(ids) <= 40000 else rng.choice(ids, 40000, replace=False)
    sel = np.isin(tid, ids); qg = dict(tuple(pd.DataFrame({"tid": tid[sel], "q": q[sel]}).groupby("tid").q))
    for i in ids:
        qs = qg.get(i, pd.Series([], dtype=float)).values
        for f in range(4):
            BND.append({"scen": SCEN, "seed": seed, "delta": Ti.param.values[i], "f": f,
                        "pred_evade_pb": poisson_binomial_cdf(qs, f), "obs_evade": float(Nobs[i] <= f), "n_w": len(qs)})
    pd.DataFrame(BND).to_csv(f"{RES}/{TAG}_a11_bound_raw.csv", index=False)
    # ---- (b) colluders: framing of honest senders, evasion support for attackers
    ben = np.where(ev & isben)[0]; ben = ben if len(ben) <= 20000 else rng.choice(ben, 20000, replace=False)
    t_rxw1 = {f: thr_at_fpr(rxw_score(Wf, Ti, pdm, dict(C_RXW, K=1, trim=f))[isref], 0.01) for f in range(4)}
    for c in range(5):
        Wc = add_colluders(Wf, Ti, ben, c, "frame", Rlo, Rhi, np.random.default_rng(seed + 900 + c))
        Nc = count_contradictions(Wc, Ti, Rlo, Rhi)
        rec = {"scen": SCEN, "seed": seed, "mode": "framing", "colluders": c, "delta": 0}
        for f in range(4):
            rec[f"count_f{f}"] = float((Nc[ben] >= f + 1).mean())
            rec[f"rxw_trim{f}"] = float((rxw_score(Wc, Ti, pdm, dict(C_RXW, K=1, trim=f))[ben] > t_rxw1[f]).mean())
        rec["gbdt_rcv"] = float((gb_score(receiver_features_W(Wc, Ti).values, ben) > t_gb).mean())
        COL.append(rec)
    for d in (50, 100):
        atk = np.where(ev & (Ti.param.values == d) & (y == 1))[0]; atk = atk if len(atk) <= 20000 else rng.choice(atk, 20000, replace=False)
        for c in range(5):
            Wc = add_colluders(Wf, Ti, atk, c, "support", Rlo, Rhi, np.random.default_rng(seed + 950 + c))
            Nc = count_contradictions(Wc, Ti, Rlo, Rhi)
            rec = {"scen": SCEN, "seed": seed, "mode": "evasion_support", "colluders": c, "delta": d}
            for f in range(4): rec[f"count_f{f}"] = float((Nc[atk] <= f).mean())
            rec["rxw_trim0"] = float((rxw_score(Wc, Ti, pdm, dict(C_RXW, K=1, trim=0))[atk] <= t_rxw1[0]).mean())
            rec["gbdt_rcv"] = float((gb_score(receiver_features_W(Wc, Ti).values, atk) <= t_gb).mean())
            COL.append(rec)
    pd.DataFrame(COL).to_csv(f"{RES}/{TAG}_a11_colluders.csv", index=False)
    log("A11 seed", seed, "done")
log("A11 DONE")
