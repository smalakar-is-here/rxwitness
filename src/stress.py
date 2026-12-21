# Channel stress test (Risk R2): NextGen's channel is close to an ideal disk (p~1 to ~300 m, ~0 beyond ~325 m).
# Re-draw every witness reception from a log-normal-shadowing model p(d) = Phi(-10 n log10(d/d50) / sigma),
# n = 3, d50 = 250 m, sigma in {2, 6, 10} dB, independently per (message, witness). Sender-stream baselines are unaffected
# by the channel, so only witness-based methods are rerun. Bound validation (H3) is repeated under each channel.
from scipy.stats import norm as _norm
SIGMAS = [float(s) for s in os.environ.get("RXW_SIGMAS", "2,6,10").split(",")]
STR = []; BND = []
U = directions(T0)
g = [5, 10, 20, 50, 100, 200, 300]
for sig in SIGMAS:
    tuned = {}
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        roles = assign_roles(T0, seed, TESTMASK)
        vehs_tv = np.unique(T0.veh[roles != "test"]); vehs_te = np.unique(T0.veh[roles == "test"])
        a_tv = rng.choice(vehs_tv, int(0.2 * len(vehs_tv)), replace=False); a_te = rng.choice(vehs_te, int(0.3 * len(vehs_te)), replace=False)
        par = {v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_tv))}; par.update({v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_te))})
        Ti = inject(T0, par, "offset", U)
        dtr = np.hypot(W0.wx.values - T0.tx.values[W0.tid.values], W0.wy.values - T0.ty.values[W0.tid.values])
        pch = _norm.cdf(-10 * 3.0 * np.log10(np.maximum(dtr, 1.0) / 250.0) / sig)
        Ws = W0.copy(); Ws["rec"] = (np.random.default_rng(seed + 500).random(len(W0)) < pch).astype(np.int8)
        m = (roles[Ws.tid.values] == "train")
        dcl = np.hypot(Ws.wx.values - T0.px.values[Ws.tid.values], Ws.wy.values - T0.py.values[Ws.tid.values])
        pdm = PD(dcl[m], Ws.rec.values[m])
        isben = ~Ti.veh.isin(set(par)).values
        subs = {f"offset={v}": isben | ((Ti.param.values == v) & (Ti.y.values == 1)) for v in g}
        recs, ch, sc = run_family(f"stress_sigma{sig:g}", Ti, Ws, roles, seed, pdm, tuned, Wmax, subs, ["rxw", "count", "vote", "art", "gbdt_rcv"])
        if not tuned: tuned = ch
        for r in recs: r["sigma"] = sig
        STR.extend(recs); pd.DataFrame(STR).to_csv(f"{RES}/{TAG}_stress_main.csv", index=False)
        # bound validation under this channel
        cc = ch["count"]; Rlo, Rhi = pdm.Dp[cc["lo"]], pdm.R[cc["hi"]]
        Wf = select_W(Ws, Ti, Wmax)
        dcl = np.hypot(Wf.wx.values - Ti.px.values[Wf.tid.values], Wf.wy.values - Ti.py.values[Wf.tid.values])
        dtr = np.hypot(Wf.wx.values - Ti.tx.values[Wf.tid.values], Wf.wy.values - Ti.ty.values[Wf.tid.values])
        pt = pdm(dtr)
        contra = ((Wf.rec.values == 1) & (dcl > Rhi)) | ((Wf.rec.values == 0) & (dcl < Rlo))
        q = pt * (dcl > Rhi) + (1 - pt) * (dcl < Rlo)
        Nobs = np.bincount(Wf.tid.values, weights=contra, minlength=len(Ti))
        te = roles == "test"
        ids = np.where(te & ((Ti.y.values == 1) | isben))[0]
        ids = ids if len(ids) <= 30000 else rng.choice(ids, 30000, replace=False)
        qdf = pd.DataFrame({"tid": Wf.tid.values, "q": q}); qg = dict(tuple(qdf[qdf.tid.isin(ids)].groupby("tid").q))
        for tid in ids:
            qs = qg.get(tid, pd.Series([], dtype=float)).values
            for f in range(4):
                BND.append({"sigma": sig, "seed": seed, "delta": 0.0 if Ti.y.values[tid] == 0 else Ti.param.values[tid], "f": f,
                            "pred_evade_pb": poisson_binomial_cdf(qs, f), "obs_evade": float(Nobs[tid] <= f), "Rlo": Rlo, "Rhi": Rhi})
        pd.DataFrame(BND).to_csv(f"{RES}/{TAG}_stress_bound_raw.csv", index=False)
        log("stress sigma", sig, "seed", seed, "done", "Rlo", Rlo, "Rhi", Rhi)
log("STRESS DONE")
