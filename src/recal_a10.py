# PREREG A10: (a) witness-count-stratified label-free threshold for RxWitness, (b) GBDT+rcv-dist in-attack and cross-attack
# (trained on the other attack's labels), (c) CaTCH-style without ART. Protocols orig and a3ref (as A3). Frozen configs.
# Runs after run_ng_data.py with RXW_ATTACKS="" (T0, W0, Wmax, TESTMASK, key available).
# RXW_A10_CFGDIR: folder with the tuned main CSVs, named <SCEN>_<att>.csv (seed-0 configs are read from them).
A10 = []; CFGDIR = os.environ.get("RXW_A10_CFGDIR", "cfg"); A10_ATT = ["constantPositionOffset", "randomPositionOffset"]
OTHER = {"constantPositionOffset": "randomPositionOffset", "randomPositionOffset": "constantPositionOffset"}

def _cfg10(att, method):
    d = pd.read_csv(f"{CFGDIR}/{SCEN}_{att}.csv")
    r = d[(d.family == f"dataset:{att}") & (d.method == method) & (d.seed == 0)]
    if not len(r) or not isinstance(r.cfg.values[0], str): raise RuntimeError(f"no cfg {SCEN} {att} {method}")
    return json.loads(r.cfg.values[0])

def load_att(att):
    Ra = parse_ng(dl(19665762, f"InTAS_{SCEN}_{att}.zip"), MAXF); Ta = build_transmissions(Ra); del Ra
    Ta = key.merge(Ta.drop(columns=["sender"]), on=["folder", "mid"], how="left")
    Ta = Ta.fillna({"y": 0}); Ta["y"] = Ta.y.astype(int)
    for c in ("px", "py", "spd", "acl", "hed", "alias", "sendTime"): Ta[c] = Ta[c].fillna(T0[c])
    Ta["sender"] = T0.sender.values
    return Ta

def strat_score(s, nw, cal, nbins=5, minn=200):
    """Subtract a per-bin threshold (1% FPR on calibration messages of that witness-count bin). Label-free."""
    g = thr_at_fpr(s[cal], 0.01)
    edges = np.unique(np.quantile(nw[cal], [0.2, 0.4, 0.6, 0.8]))
    b = np.searchsorted(edges, nw, side="right")
    out = s - g
    for k in np.unique(b):
        m = cal & (b == k)
        if m.sum() >= minn: out[b == k] = s[b == k] - thr_at_fpr(s[m], 0.01)
    return out

DATA = {att: load_att(att) for att in A10_ATT}
log("A10 loaded", {a: int(t.y.sum()) for a, t in DATA.items()})
for att in A10_ATT:
    T = DATA[att]; Tb = DATA[OTHER[att]]
    C = {m: _cfg10(att, m) for m in ("rxw", "gbdt_rcv", "catch")}; Cx = _cfg10(OTHER[att], "gbdt_rcv")
    for seed in SEEDS:
        roles = assign_roles(T, seed, TESTMASK); y = T.y.values.astype(int); veh = T.veh.values
        te = roles == "test"; va = roles == "val"; tr = np.where(roles == "train")[0]
        trs = tr if len(tr) <= MAXTRAIN else np.random.default_rng(seed).choice(tr, MAXTRAIN, replace=False)
        Wf = select_W(W0, T, Wmax); tid = Wf.tid.values
        F = stream_features(T); RF = receiver_features_W(Wf, T)
        Xr = np.hstack([F.values, RF.values])
        s_gb = fit_predict_gbdt("lgbm", C["gbdt_rcv"], Xr[trs], y[trs], [Xr], seed)[0]
        # cross-attack: train on the other attack's training split (same seed, same roles by construction of assign_roles)
        rb = assign_roles(Tb, seed, TESTMASK); yb = Tb.y.values.astype(int); trb_ = np.where(rb == "train")[0]
        trbs = trb_ if len(trb_) <= MAXTRAIN else np.random.default_rng(seed).choice(trb_, MAXTRAIN, replace=False)
        Wfb = select_W(W0, Tb, Wmax); Xb = np.hstack([stream_features(Tb).values, receiver_features_W(Wfb, Tb).values])
        s_gbx = fit_predict_gbdt("lgbm", Cx, Xb[trbs], yb[trbs], [Xr], seed)[0]; del Xb, Wfb
        trben = tr[y[tr] == 0]
        cn = dict(C["catch"]); cn["use"] = list(cn["use"]); cn["use"][4] = False
        s_cn = catch_scores(cn, F, RF, T, trben)
        nw = window_mean(T, np.bincount(tid, minlength=len(T)).astype(float), C["rxw"]["K"])
        att_v = set(np.unique(veh[y == 1])); ben_te = np.array(sorted(set(np.unique(veh[te])) - att_v))
        ref_v = set(np.random.default_rng(seed + 4242).choice(ben_te, max(1, int(0.10 * len(ben_te))), replace=False))
        isref = np.array([v in ref_v for v in veh]) & te
        dcl = np.hypot(Wf.wx.values - T.px.values[tid], Wf.wy.values - T.py.values[tid])
        m0 = (roles[tid] == "train") & (y[tid] == 0)
        protos = {"orig": (PD(dcl[m0], Wf.rec.values[m0]), va & (y == 0), te), "a3ref": (PD(dcl[isref[tid]], Wf.rec.values[isref[tid]]), isref, te & ~isref)}
        for proto, (pdm, cal, ev) in protos.items():
            s_rxw = window_mean(T, rxw_score(Wf, T, pdm, C["rxw"]), C["rxw"]["K"])
            S = {"rxw": s_rxw, "rxw_strat": strat_score(s_rxw, nw, cal), "gbdt_rcv": s_gb, "gbdt_rcv_x": s_gbx, "catch_noart": s_cn}
            idx = np.where(ev)[0]
            for meth, s in S.items():
                s = np.nan_to_num(np.asarray(s, float)); thr = 0.0 if meth == "rxw_strat" else thr_at_fpr(s[cal], 0.01)
                r = eval_scores(y[idx], s[idx], thr, veh[idx], n_boot=NBOOT, seed=seed)
                r.update({"family": f"dataset:{att}", "subset": "all", "method": meth, "protocol": proto, "seed": seed,
                          "n_cal": int(cal.sum()), "trained_on": OTHER[att] if meth == "gbdt_rcv_x" else (att if meth == "gbdt_rcv" else "")})
                for pi in PIS:
                    for kk, vv in prevalence_eval(y[idx], s[idx], thr, veh[idx], att_v, pi, seed).items():
                        if kk != "pi": r[f"pi{int(pi*100)}_{kk}"] = vv
                A10.append(r)
        pd.DataFrame(A10).to_csv(f"{RES}/{TAG}_a10_main.csv", index=False)
        log("A10", att, "seed", seed, "done")
log("A10 DONE")
