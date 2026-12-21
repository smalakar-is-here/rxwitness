# PREREG A7: VeReMi Extension under the A3 protocols (orig / a3ref / a3unsup) + max-ECDF fusion. Frozen configs, no retuning.
A3 = []; NBOOT = int(os.environ.get("RXW_NBOOT", str(NBOOT)))
_TUNED = json.loads('{"dataset:ConstPosOffset_1416":{"rxw":{"clip":0.0001,"norm":"none","glrt":true,"K":10,"trim":0},"lgbm":{"n":100,"lr":0.03,"leaves":63,"mcs":10,"col":0.5}},"dataset:ConstPos_1416":{"rxw":{"clip":0.0001,"norm":"sqrt","glrt":false,"K":10,"trim":0},"lgbm":{"n":200,"lr":0.1,"leaves":31,"mcs":50,"col":0.8}},"dataset:DataReplay_1416":{"rxw":{"clip":0.0001,"norm":"sqrt","glrt":false,"K":10,"trim":0},"lgbm":{"n":100,"lr":0.03,"leaves":63,"mcs":10,"col":0.5}},"dataset:EventualStop_1416":{"rxw":{"clip":0.0001,"norm":"sqrt","glrt":true,"K":1,"trim":0},"lgbm":{"n":100,"lr":0.03,"leaves":63,"mcs":10,"col":0.5}},"dataset:RandomPosOffset_1416":{"rxw":{"clip":0.01,"norm":"none","glrt":false,"K":5,"trim":0},"lgbm":{"n":400,"lr":0.1,"leaves":63,"mcs":50,"col":0.8}},"dataset:RandomPos_1416":{"rxw":{"clip":0.0001,"norm":"sqrt","glrt":false,"K":10,"trim":0},"lgbm":{"n":200,"lr":0.05,"leaves":127,"mcs":100,"col":0.5}}}')  # frozen from results/raw/ext/ext_main.csv, seed 0 (src/ext_tuned_a7.json)
WMAX_ORIG = 582.1419064283143  # results/raw/ext/ext_data.json
def ecdf_fn(ref):
    r = np.sort(np.asarray(ref, float))
    return lambda x: np.searchsorted(r, np.asarray(x, float), side="right") / max(len(r), 1)

def a3_cell(name, T, W, seed, subsets, testmask, CFG_RXW, CFG_LGB, val_frac=0.15 / 0.85):
    roles = assign_roles(T, seed, testmask, val_frac=val_frac); y = T.y.values.astype(int); veh = T.veh.values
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
    pd.DataFrame(A3).to_csv(f"{RES}/{TAG}_a7_main.csv", index=False)
    log("A7", name, "seed", seed, "done")


Wmax = None
for arch in [a for a in os.environ.get("RXW_EXT_ATT", "ConstPosOffset_1416,ConstPos_1416,RandomPosOffset_1416,RandomPos_1416,EventualStop_1416,DataReplay_1416").split(",") if a]:
    R, S, T = ext_load(arch)
    if Wmax is None:
        Wmax = WMAX_ORIG
    if Wmax is None:
        cal = T[T.y == 0].sample(min(20000, int((T.y == 0).sum())), random_state=0)
        Tc, Wc = witness_pairs(cal, S, R, radius=3000.0)
        dc = np.hypot(Wc.wx.values - Tc.px.values[Wc.tid.values], Wc.wy.values - Tc.py.values[Wc.tid.values])
        Wmax = 1.5 * PD(dc, Wc.rec.values).R[0.99]
    T, W = witness_pairs(T, S, R, radius=Wmax + 50.0); del R, S
    log(arch, "transmissions", len(T), "witness rows", len(W), "Wmax", Wmax)
    c = _TUNED[f"dataset:{arch}"]; tm = ext_testmask(T)
    for seed in SEEDS: a3_cell(f"dataset:{arch}", T, W, seed, {"all": np.ones(len(T), bool)}, tm, c["rxw"], c["lgbm"])
    del T, W
log("A7 DONE")
