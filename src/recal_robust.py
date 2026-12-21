# PREREG amendment A4: H4 (colluders) and H6 (report loss) under the A3-ref calibration.
# Driver chain: rxw_core + rxw_exp + run_ng_data.py (RXW_ATTACKS="", RXW_FAMS="") + recal_robust.py
RUN_BASE = os.path.dirname(OUT)
def _cfg(method):
    for p in [f"{RUN_BASE}/ng_{SCEN}_ds/results/{TAG}_main.csv", f"{RUN_BASE}/ng_{SCEN}/results/{TAG}_main.csv",
              f"{RUN_BASE}/ng_{SCEN}_v2/results/{TAG}_main.csv", f"{os.path.dirname(RUN_BASE)}/runs_v1/ng_{SCEN}/results/{TAG}_main.csv"]:
        if os.path.exists(p):
            d = pd.read_csv(p); r = d[(d.family == "dataset:constantPositionOffset") & (d.method == method) & (d.seed == 0)]
            if len(r) and isinstance(r.cfg.values[0], str): return json.loads(r.cfg.values[0])
    raise RuntimeError(f"no tuned cfg for {method}")
CFG_RXW = _cfg("rxw"); CFG_CNT = _cfg("count"); log("A4 cfgs", CFG_RXW, CFG_CNT)
COLL, LOSS = [], []
U = directions(T0); g = [5, 10, 20, 50, 100, 200, 300]
for seed in SEEDS:
    rng = np.random.default_rng(seed)
    roles = assign_roles(T0, seed, TESTMASK)
    vehs_tv = np.unique(T0.veh[roles != "test"]); vehs_te = np.unique(T0.veh[roles == "test"])
    a_tv = rng.choice(vehs_tv, int(0.2 * len(vehs_tv)), replace=False); a_te = rng.choice(vehs_te, int(0.3 * len(vehs_te)), replace=False)
    par = {v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_tv))}; par.update({v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_te))})
    Ti = inject(T0, par, "offset", U); isben = ~Ti.veh.isin(set(par)).values
    y = Ti.y.values.astype(int); veh = Ti.veh.values; te = roles == "test"
    # reference transmitters: identical draw to recal.py a3_cell
    att_v = set(np.unique(veh[y == 1])); ben_te = np.array(sorted(set(np.unique(veh[te])) - att_v))
    ref_v = set(np.random.default_rng(seed + 4242).choice(ben_te, max(1, int(0.10 * len(ben_te))), replace=False))
    isref = np.array([v in ref_v for v in veh]) & te; ev = te & ~isref
    Wf = select_W(W0, Ti, Wmax); tid = Wf.tid.values
    dcl = np.hypot(Wf.wx.values - Ti.px.values[tid], Wf.wy.values - Ti.py.values[tid])
    m = isref[tid]; pdm = PD(dcl[m], Wf.rec.values[m])
    Rlo, Rhi = pdm.Dp[CFG_CNT["lo"]], pdm.R[CFG_CNT["hi"]]
    log("A4 seed", seed, "ref msgs", int(isref.sum()), "Rlo", Rlo, "Rhi", Rhi)
    Nobs = count_contradictions(Wf, Ti, Rlo, Rhi)
    rc = dict(CFG_RXW)
    for f in range(4):
        c2 = dict(rc, trim=f)
        s = window_mean(Ti, rxw_score(Wf, Ti, pdm, c2), c2["K"]); thr = thr_at_fpr(s[isref], 0.01)
        for dlt in (50, 100):
            mk = ev & (Ti.param.values == dlt) & (y == 1)
            COLL.append({"seed": seed, "mode": "evasion", "f_trim": f, "colluders": f, "delta": dlt, "rate": float((s[mk] <= thr).mean()),
                         "count_rule_rate": float((Nobs[mk] <= f).mean()), "fpr_test": float((s[ev & isben] > thr).mean())})
        ben = np.where(ev & isben)[0]; ben = ben if len(ben) <= 20000 else rng.choice(ben, 20000, replace=False)
        thr1 = thr_at_fpr(rxw_score(Wf, Ti, pdm, dict(c2, K=1))[isref], 0.01)
        for c in range(5):
            Wc2 = add_colluders(Wf, Ti, ben, c, "frame", Rlo, Rhi, rng)
            s2 = rxw_score(Wc2, Ti, pdm, dict(c2, K=1)); Nc = count_contradictions(Wc2, Ti, Rlo, Rhi)
            COLL.append({"seed": seed, "mode": "framing", "f_trim": f, "colluders": c, "delta": 0, "rate": float((s2[ben] > thr1).mean()),
                         "count_rule_rate": float((Nc[ben] >= f + 1).mean()), "fpr_test": float("nan")})
        pd.DataFrame(COLL).to_csv(f"{RES}/{TAG}_a4_colluders.csv", index=False); log("A4 colluders f", f, "seed", seed)
    for rho in (0.0, 0.1, 0.2, 0.3):
        keep = np.random.default_rng(seed + 77).random(len(Wf)) >= rho; Wl = Wf[keep]
        s = window_mean(Ti, rxw_score(Wl, Ti, pdm, rc), rc["K"]); thr = thr_at_fpr(s[isref], 0.01)
        for dlt in (50, 100):
            mk = ev & (Ti.param.values == dlt) & (y == 1)
            LOSS.append({"seed": seed, "rho": rho, "delta": dlt, "tpr": float((s[mk] > thr).mean()), "fpr_test": float((s[ev & isben] > thr).mean())})
    pd.DataFrame(LOSS).to_csv(f"{RES}/{TAG}_a4_loss.csv", index=False); log("A4 loss seed", seed, "done")
log("A4 DONE")
