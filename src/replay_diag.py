# PREREG A6: replay-leak diagnosis. Runs after run_ng_data.py (RXW_ATTACKS="") on highway_2.
VARIANTS = os.environ.get("RXW_A6_VARIANTS", "v2,noise,nojump,head,all").split(",")
A6M = os.environ.get("RXW_A6_METHODS", "rxw,count,lgbm,xgb,catch,lstm").split(",")
RA6 = []; U = directions(T0); g = [2, 5, 10]
def _subset(T, W, keep, testmask):
    nid = np.cumsum(keep) - 1; Tk = T[keep].reset_index(drop=True)
    wk = keep[W.tid.values]; Wk = W[wk].copy(); Wk["tid"] = nid[Wk.tid.values]
    if "tid" in Tk.columns: Tk["tid"] = np.arange(len(Tk))
    return Tk, Wk.reset_index(drop=True), testmask[keep]
for var in VARIANTS:
    tuned = {}
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        roles0 = assign_roles(T0, seed, TESTMASK)
        vehs_tv = np.unique(T0.veh[roles0 != "test"]); vehs_te = np.unique(T0.veh[roles0 == "test"])
        a_tv = rng.choice(vehs_tv, int(0.2 * len(vehs_tv)), replace=False); a_te = rng.choice(vehs_te, int(0.3 * len(vehs_te)), replace=False)
        par = {v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_tv))}; par.update({v: g[i % len(g)] for i, v in enumerate(rng.permutation(a_te))})
        Ti = inject(T0, par, "replay", U); isatt = Ti.veh.isin(set(par)).values; y1 = Ti.y.values == 1
        if var in ("noise", "all"):   # restore the message's own GNSS residual on replayed claims
            Ti.loc[y1, "px"] = Ti.px.values[y1] + (T0.px.values - T0.tx.values)[y1]
            Ti.loc[y1, "py"] = Ti.py.values[y1] + (T0.py.values - T0.ty.values)[y1]
        if var in ("head", "all"):    # circular interpolation of heading at t - tau
            for v, gg in Ti[isatt].assign(i=np.where(isatt)[0]).sort_values("sendTime").groupby("veh", sort=False):
                t = gg.sendTime.values; tq = t - par[v]; ok = tq >= t[0]
                if not ok.any(): continue
                h = np.unwrap(T0.hed.values[gg.i.values], period=360.0); Ti.iloc[gg.i.values[ok], Ti.columns.get_loc("hed")] = np.mod(np.interp(tq[ok], t, h), 360.0)
        Wv, tm = W0, TESTMASK
        if var in ("nojump", "all"):  # attacker silent until replay can start: drop its pre-replay benign messages
            keep = ~(isatt & ~y1)
            Ti, Wv, tm = _subset(Ti, W0, keep, TESTMASK)
        roles = assign_roles(Ti, seed, tm)
        pdm = calib(Ti.assign(y=0), roles, Wv)
        isben = ~Ti.veh.isin(set(par)).values
        subs = {"all": np.ones(len(Ti), bool)}
        for v in g: subs[f"replay={v}"] = isben | ((Ti.param.values == v) & (Ti.y.values == 1))
        recs, ch, sc = run_family(f"a6:{var}", Ti, Wv, roles, seed, pdm, tuned, Wmax, subs, A6M)
        if not tuned: tuned = ch
        for r in recs: r["variant"] = var
        RA6.extend(recs); pd.DataFrame(RA6).to_csv(f"{RES}/{TAG}_a6_main.csv", index=False)
        log("A6", var, "seed", seed, "done", "n", len(Ti), "att msgs", int(Ti.y.sum()))
log("A6 DONE")
