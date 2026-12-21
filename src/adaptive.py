# ---------------- adaptive suite on base traces
GRID = {"offset": [5, 10, 20, 50, 100, 200, 300], "replay": [2, 5, 10], "drift": [20, 50]}
U = directions(T0)
BOUND, COLL, LOSS = [], [], []
for fam in FAMS:
    tuned = {}
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        roles = assign_roles(T0, seed, TESTMASK)
        vehs_tv = np.unique(T0.veh[roles != "test"]); vehs_te = np.unique(T0.veh[roles == "test"])
        a_tv = rng.choice(vehs_tv, int(0.2 * len(vehs_tv)), replace=False); a_te = rng.choice(vehs_te, int(0.3 * len(vehs_te)), replace=False)
        g = GRID[fam]
        par = {v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_tv))}
        par.update({v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_te))})
        Ti = inject(T0, par, fam, U)
        pdm = calib(T0.assign(y=0), roles, W0)
        attv = set(par.keys()); isben = ~Ti.veh.isin(attv).values
        subs = {"all": np.ones(len(Ti), bool)}
        for v in g: subs[f"{fam}={v}"] = isben | ((Ti.param.values == v) & (Ti.y.values == 1))
        recs, ch, sc = run_family(fam, Ti, W0, roles, seed, pdm, tuned, Wmax, subs, METHODS)
        if not tuned: tuned = ch
        ALL.extend(recs); save()
        te = roles == "test"
        if seed == SEEDS[0]:
            for sub in subs:
                if sub == "all": continue
                mk = te & subs[sub]
                for m, s in sc.items():
                    if s is not None and Ti.y.values[mk].sum(): SC_ROC[f"{sub}|{m}"] = roc_points(Ti.y.values[mk], np.nan_to_num(np.asarray(s, float))[mk])
            json.dump(SC_ROC, open(f"{RES}/{TAG}_roc.json", "w"))
        if fam != "offset": continue
        Wf = select_W(W0, Ti, Wmax)
        cc = ch.get("count") or tuned.get("count"); Rlo, Rhi = pdm.Dp[cc["lo"]], pdm.R[cc["hi"]]
        # ---- bound validation (H3): predicted Poisson-binomial vs observed, count rule
        dcl = np.hypot(Wf.wx.values - Ti.px.values[Wf.tid.values], Wf.wy.values - Ti.py.values[Wf.tid.values])
        dtr = np.hypot(Wf.wx.values - Ti.tx.values[Wf.tid.values], Wf.wy.values - Ti.ty.values[Wf.tid.values])
        ptrue = pdm(dtr)
        contra = ((Wf.rec.values == 1) & (dcl > Rhi)) | ((Wf.rec.values == 0) & (dcl < Rlo))
        q = ptrue * (dcl > Rhi) + (1 - ptrue) * (dcl < Rlo)
        Nobs = np.bincount(Wf.tid.values, weights=contra, minlength=len(Ti))
        mu = np.bincount(Wf.tid.values, weights=q, minlength=len(Ti))
        nlo = np.bincount(Wf.tid.values, weights=(dtr < Rlo), minlength=len(Ti))
        qdf = pd.DataFrame({"tid": Wf.tid.values, "q": q})
        test_ids = np.where(te & ((Ti.y.values == 1) | isben))[0]
        test_ids = test_ids if len(test_ids) <= 40000 else rng.choice(test_ids, 40000, replace=False)
        qg = dict(tuple(qdf[qdf.tid.isin(test_ids)].groupby("tid").q))
        lam = float(nlo[te & isben].mean() / (2 * Rlo)) if Rlo > 0 else float("nan")
        for tid in test_ids:
            qs = qg.get(tid, pd.Series([], dtype=float)).values
            dlt = 0.0 if Ti.y.values[tid] == 0 else Ti.param.values[tid]
            for f in range(4):
                BOUND.append({"seed": seed, "delta": dlt, "f": f, "pred_evade_pb": poisson_binomial_cdf(qs, f),
                              "obs_evade": float(Nobs[tid] <= f), "mu": mu[tid]})
        pd.DataFrame(BOUND).to_csv(f"{RES}/{TAG}_bound_raw.csv", index=False)
        json.dump({"seed": seed, "Rlo": Rlo, "Rhi": Rhi, "lambda_linear_est": lam, "count_cfg": cc, "pd": pdm.summary()},
                  open(f"{RES}/{TAG}_bound_meta_s{seed}.json", "w"), indent=1)
        # ---- colluders (H4)
        rc = dict(ch.get("rxw") or tuned.get("rxw")); va = roles == "val"
        for f in range(4):
            c2 = dict(rc, trim=f)
            s = window_mean(Ti, rxw_score(Wf, Ti, pdm, c2), c2["K"])
            thr = thr_at_fpr(s[va & (Ti.y.values == 0)], 0.01)
            for dlt in (50, 100):
                mk = te & (Ti.param.values == dlt) & (Ti.y.values == 1)
                COLL.append({"seed": seed, "mode": "evasion", "f_trim": f, "colluders": f, "delta": dlt, "rate": float((s[mk] <= thr).mean()),
                             "count_rule_rate": float((Nobs[mk] <= f).mean())})
            ben = np.where(te & isben)[0]
            ben = ben if len(ben) <= 20000 else rng.choice(ben, 20000, replace=False)
            for c in range(5):
                Wc2 = add_colluders(Wf, Ti, ben, c, "frame", Rlo, Rhi, rng)
                s2 = rxw_score(Wc2, Ti, pdm, dict(c2, K=1))
                Nc = count_contradictions(Wc2, Ti, Rlo, Rhi)
                thr1 = thr_at_fpr(rxw_score(Wf, Ti, pdm, dict(c2, K=1))[va & (Ti.y.values == 0)], 0.01)
                COLL.append({"seed": seed, "mode": "framing", "f_trim": f, "colluders": c, "delta": 0, "rate": float((s2[ben] > thr1).mean()),
                             "count_rule_rate": float((Nc[ben] >= f + 1).mean())})
        pd.DataFrame(COLL).to_csv(f"{RES}/{TAG}_colluders.csv", index=False)
        # ---- report loss (H6)
        for rho in (0.0, 0.1, 0.2, 0.3):
            keep = np.random.default_rng(seed + 77).random(len(Wf)) >= rho
            Wl = Wf[keep]
            s = window_mean(Ti, rxw_score(Wl, Ti, pdm, rc), rc["K"])
            thr = thr_at_fpr(s[va & (Ti.y.values == 0)], 0.01)
            for dlt in (50, 100):
                mk = te & (Ti.param.values == dlt) & (Ti.y.values == 1)
                LOSS.append({"seed": seed, "rho": rho, "delta": dlt, "tpr": float((s[mk] > thr).mean()),
                             "fpr_test": float((s[te & isben] > thr).mean())})
        pd.DataFrame(LOSS).to_csv(f"{RES}/{TAG}_loss.csv", index=False)
        # ---- power control (attack d): offset-trained models, receptions beyond r of the true position deleted
        for frac in (0.5, 0.75):
            r = frac * pdm.R[0.95]
            Wp = power_control(W0, Ti, r)
            nrec = np.bincount(Wp.tid.values, weights=Wp.rec.values, minlength=len(Ti))
            subs_p = {f"power{frac}|offset={v}": (isben | ((Ti.param.values == v) & (Ti.y.values == 1))) & (nrec > 0) for v in (50, 100)}
            recs, _, _ = run_family("power", Ti, Wp, roles, seed, pdm, tuned, Wmax, subs_p,
                                    [m for m in METHODS if m in ("rxw", "count", "vote", "art", "catch", "gbdt_rcv", "fused", "lgbm")])
            ALL.extend(recs); save()
        log(fam, "seed", seed, "analyses done")
    tuned_all[fam] = tuned
json.dump(tuned_all, open(f"{RES}/{TAG}_tuned_cfgs.json", "w"), indent=1)
save()
log("ALL DONE")
