# PREREG A18: location-aware reception map. Runs after a14_core.py, which supplies ecdf_fn, pval_fn, NBOOT, PIS and MAXTRAIN.
# Label-free: fitted only on benign pairs, from the same fitting sets as p(d) in A3/A7/A14.
A18 = []

class CtxLoc:
    """A18: LightGBM P(rec | d, claimed sender x, y, witness x, y), monotone non-increasing in d.
    Uses the same fixed hyperparameters as A14 rxw_gbm. Predicts per witness row; GLRT scales s are cached."""
    def __init__(self, d, r, ctx, seed):
        import lightgbm as lgb
        n = len(d); idx = np.arange(n)
        if n > 2_000_000: idx = np.random.default_rng(seed + 1818).choice(n, 2_000_000, replace=False)
        self.m = lgb.LGBMClassifier(n_estimators=200, learning_rate=0.05, num_leaves=31, min_child_samples=200,
                                    monotone_constraints=[-1, 0, 0, 0, 0], random_state=seed, verbose=-1, n_jobs=-1)
        self.m.fit(np.c_[d[idx], ctx[idx]], r[idx]); self.R = PD(d, r).R
    def bind(self, ctx):
        self.ctx = ctx; self.cache = {}; return self
    def __call__(self, d, s=1.0):
        k = round(float(s), 4)
        if k not in self.cache:
            self.cache[k] = self.m.predict_proba(np.c_[np.asarray(d, float) / s, self.ctx])[:, 1]
        return self.cache[k]

def a18_cell(name, T, W, seed, subsets, testmask, CFG_RXW, Wmax, val_frac=0.15):
    roles = assign_roles(T, seed, testmask, val_frac=val_frac); y = T.y.values.astype(int); veh = T.veh.values
    te = roles == "test"; va = roles == "val"
    att_v = set(np.unique(veh[y == 1])); ben_te = np.array(sorted(set(np.unique(veh[te])) - att_v))
    ref_v = set(np.random.default_rng(seed + 4242).choice(ben_te, max(1, int(0.10 * len(ben_te))), replace=False))
    isref = np.array([v in ref_v for v in veh]) & te
    Wf = select_W(W, T, Wmax); tid = Wf.tid.values; rec = Wf.rec.values
    dcl = np.hypot(Wf.wx.values - T.px.values[tid], Wf.wy.values - T.py.values[tid])
    ctx = np.c_[T.px.values[tid], T.py.values[tid], Wf.wx.values, Wf.wy.values]
    fits = {}
    m = (roles[tid] == "train") & (y[tid] == 0); fits["orig"] = (m, va & (y == 0), te)
    m = isref[tid]; fits["a3ref"] = (m, isref, te & ~isref)
    m = te[tid]; p0 = PD(dcl[m], rec[m]); s0 = rxw_score(Wf, T, p0, dict(CFG_RXW, K=1)); cut = np.quantile(s0[te], 0.8)
    fits["a3unsup"] = (m & (s0[tid] <= cut), isref, te & ~isref)
    for proto, (m, cal, ev) in fits.items():
        t0 = time.time()
        models = {"rxw": PD(dcl[m], rec[m]), "rxw_loc": CtxLoc(dcl[m], rec[m], ctx[m], seed).bind(ctx)}
        S = {k: window_mean(T, rxw_score(Wf, T, pdm, CFG_RXW), CFG_RXW["K"]) for k, pdm in models.items()}
        for meth, s in S.items():
            thr = thr_at_fpr(s[cal], 0.01)
            for sub, mask in subsets.items():
                idx = np.where(ev & mask)[0]
                if len(idx) == 0 or y[idx].sum() == 0: continue
                r = eval_scores(y[idx], s[idx], thr, veh[idx], n_boot=NBOOT, seed=seed)
                r.update({"family": name, "subset": sub, "method": meth, "protocol": proto, "seed": seed, "n_ref_msgs": int(cal.sum())})
                A18.append(r)
        pd.DataFrame(A18).to_csv(f"{RES}/{TAG}_a18_main.csv", index=False)
        log("A18", name, "seed", seed, proto, "done in", round(time.time() - t0), "s")
