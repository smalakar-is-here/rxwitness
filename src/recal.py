# PREREG amendment A3: deployment-local calibration (reference transmitters) + headline fused detector (max-ECDF fusion).
# Runs after run_ng_data.py with RXW_ATTACKS="" (T0, W0, Wmax, TESTMASK, RES, TAG, key-building code available).
import glob as _glob
A3 = []; RUN_BASE = os.path.dirname(OUT)
def _cfg(method):
    for p in [f"{RES}/{TAG}_main.csv", f"{RUN_BASE}/ng_{SCEN}_ds/results/{TAG}_main.csv", f"{RUN_BASE}/ng_{SCEN}/results/{TAG}_main.csv",
              f"{os.path.dirname(RUN_BASE)}/runs_v1/ng_{SCEN}/results/{TAG}_main.csv"]:
        if os.path.exists(p):
            d = pd.read_csv(p); r = d[(d.family == "dataset:constantPositionOffset") & (d.method == method) & (d.seed == 0)]
            if not len(r): r = d[d.family.astype(str).str.startswith("dataset:") & (d.method == method) & (d.seed == 0)]  # A8: single-attack runs
            if len(r) and isinstance(r.cfg.values[0], str): return json.loads(r.cfg.values[0])
    raise RuntimeError(f"no tuned cfg for {method}")
CFG_RXW = _cfg("rxw"); CFG_LGB = _cfg("lgbm"); log("A3 cfgs", CFG_RXW, CFG_LGB)

def ecdf_fn(ref):
    r = np.sort(np.asarray(ref, float))
    return lambda x: np.searchsorted(r, np.asarray(x, float), side="right") / max(len(r), 1)

def a3_cell(name, T, W, seed, subsets):
    roles = assign_roles(T, seed, TESTMASK); y = T.y.values.astype(int); veh = T.veh.values
    te = roles == "test"; va = roles == "val"; tr = np.where(roles == "train")[0]
    trs = tr if len(tr) <= MAXTRAIN else np.random.default_rng(seed).choice(tr, MAXTRAIN, replace=False)
    F = stream_features(T).values
    s_lgb = fit_predict_gbdt("lgbm", CFG_LGB, F[trs], y[trs], [F], seed)[0]
    att_v = set(np.unique(veh[y == 1])); ben_te = np.array(sorted(set(np.unique(veh[te])) - att_v))
    ref_v = set(np.random.default_rng(seed + 4242).choice(ben_te, max(1, int(0.10 * len(ben_te))), replace=False))
    isref = np.array([v in ref_v for v in veh]) & te
    Wf = select_W(W, T, Wmax); tid = Wf.tid.values
    dcl = np.hypot(Wf.wx.values - T.px.values[tid], Wf.wy.values - T.py.values[tid])
    out = {}
    # protocol orig: p(d) from train benign, thresholds on val benign, evaluate all test
    m = (roles[tid] == "train") & (y[tid] == 0); out["orig"] = (PD(dcl[m], Wf.rec.values[m]), va & (y == 0), te)
    # A3-ref: p(d) and thresholds from reference transmitters in the test area
    m = isref[tid]; out["a3ref"] = (PD(dcl[m], Wf.rec.values[m]), isref, te & ~isref)
    # A3-unsup: p(d) from all test-area pairs, one trimming pass (drop top 20% messages by score), thresholds from reference
    m = te[tid]; p0 = PD(dcl[m], Wf.rec.values[m])
    s0 = rxw_score(Wf, T, p0, dict(CFG_RXW, K=1)); cut = np.quantile(s0[te], 0.8)
    m2 = m & (s0[tid] <= cut); out["a3unsup"] = (PD(dcl[m2], Wf.rec.values[m2]), isref, te & ~isref)
    for proto, (pdm, cal, ev) in out.items():
        s_rxw = window_mean(T, rxw_score(Wf, T, pdm, CFG_RXW), CFG_RXW["K"])
        F1 = ecdf_fn(s_rxw[cal]); F2 = ecdf_fn(s_lgb[cal])
        s_fu = np.maximum(F1(s_rxw), F2(s_lgb)) + 1e-9 * s_rxw / (1 + np.abs(s_rxw))  # tiny tie-break
        for meth, s in (("rxw", s_rxw), ("lgbm", s_lgb), ("fused_maxp", s_fu)):
            thr = thr_at_fpr(s[cal], 0.01)
            for sub, mask in subsets.items():
                idx = np.where(ev & mask)[0]
                if len(idx) == 0 or y[idx].sum() == 0: continue
                r = eval_scores(y[idx], s[idx], thr, veh[idx], n_boot=NBOOT, seed=seed)
                r.update({"family": name, "subset": sub, "method": meth, "protocol": proto, "seed": seed, "n_ref_msgs": int(cal.sum())})
                for pi in PIS:
                    for kk, vv in prevalence_eval(y[idx], s[idx], thr, veh[idx], att_v, pi, seed).items():
                        if kk != "pi": r[f"pi{int(pi*100)}_{kk}"] = vv
                A3.append(r)
    pd.DataFrame(A3).to_csv(f"{RES}/{TAG}_a3_main.csv", index=False)
    log("A3", name, "seed", seed, "done")

# official attacks
for att in [a for a in os.environ.get("RXW_A3_ATTACKS", "constantPositionOffset,randomPositionOffset,positionMirroring,suddenStop,constantSpeedOffset").split(",") if a]:
    Ra = parse_ng(dl(19665762, f"InTAS_{SCEN}_{att}.zip")); Ta = build_transmissions(Ra); del Ra
    Ta = key.merge(Ta.drop(columns=["sender"]), on=["folder", "mid"], how="left")
    Ta = Ta.fillna({"y": 0}); Ta["y"] = Ta.y.astype(int)
    for c in ("px", "py", "spd", "acl", "hed", "alias", "sendTime"): Ta[c] = Ta[c].fillna(T0[c])
    Ta["sender"] = T0.sender.values
    for seed in SEEDS: a3_cell(f"dataset:{att}", Ta, W0, seed, {"all": np.ones(len(Ta), bool)})
# adaptive (v2 injection), same attacker draws as adaptive.py
U = directions(T0)
for fam, g in ((("offset", [5, 10, 20, 50, 100, 200, 300]), ("replay", [2, 5, 10])) if os.environ.get("RXW_A3_ADAPTIVE", "1") == "1" else ()):
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        roles = assign_roles(T0, seed, TESTMASK)
        vehs_tv = np.unique(T0.veh[roles != "test"]); vehs_te = np.unique(T0.veh[roles == "test"])
        a_tv = rng.choice(vehs_tv, int(0.2 * len(vehs_tv)), replace=False); a_te = rng.choice(vehs_te, int(0.3 * len(vehs_te)), replace=False)
        par = {v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_tv))}; par.update({v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_te))})
        Ti = inject(T0, par, fam, U); isben = ~Ti.veh.isin(set(par)).values
        subs = {"all": np.ones(len(Ti), bool)}
        for v in g: subs[f"{fam}={v}"] = isben | ((Ti.param.values == v) & (Ti.y.values == 1))
        a3_cell(fam, Ti, W0, seed, subs)
log("A3 DONE")
