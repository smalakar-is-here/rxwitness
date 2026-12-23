# PREREG A14 (context-conditioned reception models) and A15 (p-value fusion). Shared by a14_ng.py and a14_ext.py.
# Label-free: every reception model is fit on benign pairs only (same fitting sets as p(d) in A3/A7).
A14 = []; NBOOT = int(os.environ.get("RXW_NBOOT", str(NBOOT)))
from scipy.stats import norm as _norm

def ecdf_fn(ref):
    r = np.sort(np.asarray(ref, float))
    return lambda x: np.searchsorted(r, np.asarray(x, float), side="right") / max(len(r), 1)

def pval_fn(ref):
    """Upper-tail reference p-value (1 + #{ref >= s}) / (1 + n_ref)."""
    r = np.sort(np.asarray(ref, float)); n = len(r)
    return lambda x: (1.0 + n - np.searchsorted(r, np.asarray(x, float), side="left")) / (1.0 + n)

def a14_context(Wf, T):
    """Per witness-row context: log1p(candidate witnesses of the transmission), log1p(transmissions in same folder+second)."""
    tid = Wf.tid.values
    nw = np.bincount(tid, minlength=len(T))[tid]
    sl = pd.Series(list(zip(T.folder.values, np.floor(T.sendTime.values).astype(np.int64))))
    load_t = sl.map(sl.value_counts()).values
    return np.c_[np.log1p(nw), np.log1p(load_t[tid])]

class CtxIso:
    """A14a: isotonic p(d) per quartile of n_w (fallback to pooled p(d) if a bin has < 500 fitting pairs)."""
    def __init__(self, d, r, ctx):
        self.pool = PD(d, r); self.edges = np.quantile(ctx[:, 0], [0.25, 0.5, 0.75]); b = np.digitize(ctx[:, 0], self.edges)
        self.pds = [PD(d[b == k], r[b == k]) if (b == k).sum() >= 500 and r[b == k].sum() > 0 else self.pool for k in range(4)]
        self.R = self.pool.R
    def bind(self, ctx): self.b = np.digitize(ctx[:, 0], self.edges); return self
    def __call__(self, d, s=1.0):
        d = np.asarray(d); out = np.empty(len(d))
        for k in range(4):
            m = self.b == k
            if m.any(): out[m] = self.pds[k](d[m], s)
        return out

class CtxGBM:
    """A14b: LightGBM P(rec | d, n_w, load), monotone non-increasing in d, fixed hyperparameters. Tabulated on a d-grid per
    context cell (context rounded to 0.1 in log1p units) for speed; p(d/s, ctx) by linear interpolation."""
    GRID = np.arange(0.0, 3000.0 + 10.0, 10.0)
    def __init__(self, d, r, ctx, seed):
        import lightgbm as lgb
        n = len(d); idx = np.arange(n)
        if n > 2_000_000: idx = np.random.default_rng(seed + 1414).choice(n, 2_000_000, replace=False)
        self.m = lgb.LGBMClassifier(n_estimators=200, learning_rate=0.05, num_leaves=31, min_child_samples=200,
                                    monotone_constraints=[-1, 0, 0], random_state=seed, verbose=-1, n_jobs=-1)
        self.m.fit(np.c_[d[idx], ctx[idx]], r[idx]); self.R = PD(d, r).R
    def bind(self, ctx):
        q = np.round(ctx, 1); self.keys, self.u = np.unique(q, axis=0, return_inverse=True); self.u = self.u.ravel()
        G = len(self.GRID); X = np.c_[np.repeat(self.GRID, 1)[None, :].repeat(len(self.keys), 0).ravel(),
                                      np.repeat(self.keys, G, axis=0)]
        self.tab = self.m.predict_proba(X)[:, 1].reshape(len(self.keys), G)
        self.tab = np.minimum.accumulate(self.tab, axis=1)  # enforce monotone after tabulation
        return self
    def __call__(self, d, s=1.0):
        x = np.clip(np.asarray(d, float) / s, 0, self.GRID[-1]) / 10.0
        i = np.minimum(x.astype(np.int64), len(self.GRID) - 2); f = x - i
        return self.tab[self.u, i] * (1 - f) + self.tab[self.u, i + 1] * f

def a14_cell(name, T, W, seed, subsets, testmask, CFG_RXW, CFG_LGB, Wmax, val_frac=0.15):
    roles = assign_roles(T, seed, testmask, val_frac=val_frac); y = T.y.values.astype(int); veh = T.veh.values
    te = roles == "test"; va = roles == "val"; tr = np.where(roles == "train")[0]
    trs = tr if len(tr) <= MAXTRAIN else np.random.default_rng(seed).choice(tr, MAXTRAIN, replace=False)
    F = stream_features(T).values
    s_lgb = fit_predict_gbdt("lgbm", CFG_LGB, F[trs], y[trs], [F], seed)[0]
    att_v = set(np.unique(veh[y == 1])); ben_te = np.array(sorted(set(np.unique(veh[te])) - att_v))
    ref_v = set(np.random.default_rng(seed + 4242).choice(ben_te, max(1, int(0.10 * len(ben_te))), replace=False))
    isref = np.array([v in ref_v for v in veh]) & te
    Wf = select_W(W, T, Wmax); tid = Wf.tid.values; rec = Wf.rec.values
    dcl = np.hypot(Wf.wx.values - T.px.values[tid], Wf.wy.values - T.py.values[tid])
    ctx = a14_context(Wf, T)
    fits = {}
    m = (roles[tid] == "train") & (y[tid] == 0); fits["orig"] = (m, va & (y == 0), te)
    m = isref[tid]; fits["a3ref"] = (m, isref, te & ~isref)
    m = te[tid]; p0 = PD(dcl[m], rec[m]); s0 = rxw_score(Wf, T, p0, dict(CFG_RXW, K=1)); cut = np.quantile(s0[te], 0.8)
    fits["a3unsup"] = (m & (s0[tid] <= cut), isref, te & ~isref)
    for proto, (m, cal, ev) in fits.items():
        t0 = time.time()
        models = {"rxw": PD(dcl[m], rec[m]), "rxw_dens": CtxIso(dcl[m], rec[m], ctx[m]).bind(ctx),
                  "rxw_gbm": CtxGBM(dcl[m], rec[m], ctx[m], seed).bind(ctx)}
        S = {k: window_mean(T, rxw_score(Wf, T, pdm, CFG_RXW), CFG_RXW["K"]) for k, pdm in models.items()}
        S["lgbm"] = s_lgb; s_rxw = S["rxw"]
        F1 = ecdf_fn(s_rxw[cal]); F2 = ecdf_fn(s_lgb[cal])
        S["fused_maxp"] = np.maximum(F1(s_rxw), F2(s_lgb)) + 1e-9 * s_rxw / (1 + np.abs(s_rxw))
        p1 = pval_fn(s_rxw[cal])(s_rxw); p2 = pval_fn(s_lgb[cal])(s_lgb)
        S["fused_fisher"] = -2.0 * (np.log(p1) + np.log(p2))
        S["fused_stouffer"] = _norm.ppf(np.clip(1 - p1, 1e-12, 1 - 1e-12)) + _norm.ppf(np.clip(1 - p2, 1e-12, 1 - 1e-12))
        for meth, s in S.items():
            thr = thr_at_fpr(s[cal], 0.01)
            for sub, mask in subsets.items():
                idx = np.where(ev & mask)[0]
                if len(idx) == 0 or y[idx].sum() == 0: continue
                r = eval_scores(y[idx], s[idx], thr, veh[idx], n_boot=NBOOT, seed=seed)
                r.update({"family": name, "subset": sub, "method": meth, "protocol": proto, "seed": seed, "n_ref_msgs": int(cal.sum())})
                for pi in PIS:
                    for kk, vv in prevalence_eval(y[idx], s[idx], thr, veh[idx], att_v, pi, seed).items():
                        if kk != "pi": r[f"pi{int(pi*100)}_{kk}"] = vv
                A14.append(r)
        pd.DataFrame(A14).to_csv(f"{RES}/{TAG}_a14_main.csv", index=False)
        log("A14", name, "seed", seed, proto, "done in", round(time.time() - t0), "s")
