# PREREG amendment A12: (a) trimmed receiver-feature learner (drop the k largest receiver-to-claim distances, k = 1, 2)
# against framing colluders, and its accuracy cost; (b) T2 bound with the train-area p(d) instead of the A3-ref p(d).
# Runs after run_ng_data.py with RXW_ATTACKS="" RXW_FAMS="". Same attacker draws, roles and reference draws as dense_adv.py (A11).
A12, BND12, COL12 = [], [], []; CFGDIR = os.environ.get("RXW_A10_CFGDIR", "cfg")

def _cfg12(method):
    d = pd.read_csv(f"{CFGDIR}/{SCEN}_constantPositionOffset.csv")
    r = d[(d.family == "dataset:constantPositionOffset") & (d.method == method) & (d.seed == 0)]
    if not len(r) or not isinstance(r.cfg.values[0], str): raise RuntimeError(f"no cfg {SCEN} {method}")
    return json.loads(r.cfg.values[0])

def rf_trim(W, T, k):
    """Receiver-distance features after dropping the k largest distances per message: mean, max, min, median."""
    Wr = W[W.rec.values == 1]
    d = np.hypot(Wr.wx.values - T.px.values[Wr.tid.values], Wr.wy.values - T.py.values[Wr.tid.values])
    df = pd.DataFrame({"tid": Wr.tid.values, "d": d})
    if k > 0:
        df["r"] = df.groupby("tid").d.rank(method="first", ascending=False)
        df = df[df.r > k]
    a = df.groupby("tid").d.agg(["mean", "max", "min", "median"])
    out = np.full((len(T), 4), -999.0); out[a.index.values] = a.values
    return out

C_CNT, C_GB = _cfg12("count"), _cfg12("gbdt_rcv"); log("A12 cfgs", C_CNT, C_GB)
U = directions(T0); g = [5, 10, 20, 50, 100, 200, 300]
import lightgbm as _lgb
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
    F = stream_features(Ti).values
    trs = tr if len(tr) <= MAXTRAIN else np.random.default_rng(seed).choice(tr, MAXTRAIN, replace=False)
    ben = np.where(ev & isben)[0]; ben = ben if len(ben) <= 20000 else rng.choice(ben, 20000, replace=False)
    Wcs = {c: add_colluders(Wf, Ti, ben, c, "frame", Rlo, Rhi, np.random.default_rng(seed + 900 + c)) for c in range(5)}
    for k in (0, 1, 2):
        RF = rf_trim(Wf, Ti, k)
        gbm = _lgb.LGBMClassifier(n_estimators=C_GB["n"], learning_rate=C_GB["lr"], num_leaves=C_GB["leaves"], min_child_samples=C_GB["mcs"],
                                  subsample=0.8, subsample_freq=1, colsample_bytree=C_GB["col"], random_state=seed, n_jobs=NJ, verbose=-1)
        gbm.fit(np.hstack([F[trs], RF[trs]]), y[trs])
        s = gbm.predict_proba(np.hstack([F, RF]))[:, 1]; t = thr_at_fpr(s[isref], 0.01)
        for d in [None] + g:
            mk = ev & (isben | (y == 1)) if d is None else ev & (isben | ((Ti.param.values == d) & (y == 1)))
            idx = np.where(mk)[0]
            r = eval_scores(y[idx], s[idx], t, veh[idx], n_boot=NBOOT, seed=seed)
            r.update({"scen": SCEN, "method": f"gbdt_rcv_trim{k}", "protocol": "a3ref", "seed": seed, "delta": "all" if d is None else d})
            A12.append(r)
        for c in range(5):
            RFc = rf_trim(Wcs[c], Ti, k)
            sc = gbm.predict_proba(np.hstack([F[ben], RFc[ben]]))[:, 1]
            COL12.append({"scen": SCEN, "seed": seed, "method": f"gbdt_rcv_trim{k}", "colluders": c, "framing": float((sc > t).mean())})
        pd.DataFrame(A12).to_csv(f"{RES}/{TAG}_a12_sweep.csv", index=False); pd.DataFrame(COL12).to_csv(f"{RES}/{TAG}_a12_colluders.csv", index=False)
        log("A12 seed", seed, "k", k, "done")
    # ---- (b) bound with train-area p(d) (original protocol) vs A3-ref p(d), same count config and attack messages
    m0 = (roles[tid] == "train") & isben[tid]
    pdo = PD(dcl[m0], Wf.rec.values[m0])
    dtr = np.hypot(Wf.wx.values - Ti.tx.values[tid], Wf.wy.values - Ti.ty.values[tid])
    ids = np.where(ev & (y == 1))[0]; ids = ids if len(ids) <= 40000 else rng.choice(ids, 40000, replace=False)
    sel = np.isin(tid, ids)
    for name, pm in (("a3ref", pdm), ("train", pdo)):
        lo, hi = pm.Dp[C_CNT["lo"]], pm.R[C_CNT["hi"]]
        Nobs = count_contradictions(Wf, Ti, lo, hi)
        pt = pm(dtr); q = pt * (dcl > hi) + (1 - pt) * (dcl < lo)
        qg = dict(tuple(pd.DataFrame({"tid": tid[sel], "q": q[sel]}).groupby("tid").q))
        for i in ids:
            qs = qg.get(i, pd.Series([], dtype=float)).values
            for f in range(4):
                BND12.append({"scen": SCEN, "seed": seed, "pd": name, "delta": Ti.param.values[i], "f": f, "n_w": len(qs),
                              "pred_evade_pb": poisson_binomial_cdf(qs, f), "obs_evade": float(Nobs[i] <= f)})
        log("A12 bound", name, "Rlo", lo, "Rhi", hi, "n_pairs", int(m0.sum()) if name == "train" else int(isref[tid].sum()))
    pd.DataFrame(BND12).to_csv(f"{RES}/{TAG}_a12_bound_raw.csv", index=False)
    log("A12 seed", seed, "done")
log("A12 DONE")
