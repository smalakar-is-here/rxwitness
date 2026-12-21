# RxWitness experiment runner: methods with equal tuning budget, families, injections, analyses.
N_CFG = int(os.environ.get("RXW_NCFG", "20"))
SEEDS = [int(s) for s in os.environ.get("RXW_SEEDS", "0,1,2").split(",")]
NBOOT = int(os.environ.get("RXW_NBOOT", "1000"))
MAXTRAIN = int(os.environ.get("RXW_MAXTRAIN", "300000"))
PIS = (0.03, 0.10, 0.30)

def assign_roles(T, seed, test_mask, val_frac=0.15):
    """Vehicle-disjoint roles: test_mask rows -> test; others split by hashed vehicle key."""
    def h(v): return int(hashlib.md5(f"{seed}|{v}".encode()).hexdigest()[:8], 16) / 0xFFFFFFFF
    vk = T.veh.values
    u = {v: h(v) for v in np.unique(vk)}
    r = np.array(["val" if u[v] < val_frac else "train" for v in vk], dtype=object)
    r[test_mask] = "test"
    return r

def select_W(W, T, Wmax, cx="px", cy="py"):
    d = np.hypot(W.wx.values - T[cx].values[W.tid.values], W.wy.values - T[cy].values[W.tid.values])
    return W[(d <= Wmax) | (W.rec.values == 1)]

# ------------------------------------------------------------------ learned models
def fit_predict_gbdt(kind, cfg, Xtr, ytr, Xs, seed):
    if kind == "lgbm":
        import lightgbm as lgb
        m = lgb.LGBMClassifier(n_estimators=cfg["n"], learning_rate=cfg["lr"], num_leaves=cfg["leaves"], min_child_samples=cfg["mcs"],
                               subsample=0.8, subsample_freq=1, colsample_bytree=cfg["col"], random_state=seed, n_jobs=NJ, verbose=-1)
    elif kind == "xgb":
        import xgboost as xgb
        m = xgb.XGBClassifier(n_estimators=cfg["n"], learning_rate=cfg["lr"], max_depth=cfg["depth"], subsample=0.8,
                              colsample_bytree=cfg["col"], random_state=seed, n_jobs=NJ, tree_method="hist", verbosity=0)
    else:
        from sklearn.ensemble import RandomForestClassifier
        m = RandomForestClassifier(n_estimators=cfg["n"], max_depth=cfg["depth"], min_samples_leaf=cfg["msl"], max_features=cfg["col"],
                                   random_state=seed, n_jobs=NJ)
    if len(np.unique(ytr)) < 2: return [np.zeros(len(X)) for X in Xs]
    m.fit(Xtr, ytr)
    return [m.predict_proba(X)[:, 1] for X in Xs]

def sample_cfgs(kind, rng, n):
    out = []
    for _ in range(n):
        if kind in ("lgbm", "gbdt_rcv", "fused"):
            out.append({"n": int(rng.choice([100, 200, 400])), "lr": float(rng.choice([0.03, 0.05, 0.1])), "leaves": int(rng.choice([15, 31, 63, 127])),
                        "mcs": int(rng.choice([10, 20, 50, 100])), "col": float(rng.choice([0.5, 0.8, 1.0]))})
        elif kind == "xgb":
            out.append({"n": int(rng.choice([100, 200, 400])), "lr": float(rng.choice([0.03, 0.05, 0.1])), "depth": int(rng.choice([4, 6, 8, 10])),
                        "col": float(rng.choice([0.5, 0.8, 1.0]))})
        elif kind == "rf":
            out.append({"n": int(rng.choice([100, 200])), "depth": int(rng.choice([8, 12, 16, 24])), "msl": int(rng.choice([1, 5, 20])),
                        "col": float(rng.choice([0.3, 0.5, 0.8]))})
        elif kind == "lstm":
            out.append({"h": int(rng.choice([16, 32, 64])), "lr": float(rng.choice([1e-3, 3e-3])), "ep": int(rng.choice([2, 3, 4])),
                        "L": int(rng.choice([5, 10]))})
        elif kind == "pampos":
            out.append({"n": int(rng.choice([100, 200, 400])), "lr": float(rng.choice([0.03, 0.1])), "leaves": int(rng.choice([15, 31, 63])),
                        "K": int(rng.choice([1, 3, 5, 10]))})
        elif kind == "rxw":
            out.append({"clip": float(rng.choice([1e-2, 1e-3, 1e-4])), "norm": str(rng.choice(["none", "sqrt"])), "glrt": bool(rng.choice([False, True])),
                        "K": int(rng.choice([1, 5, 10])), "trim": 0})
        elif kind in ("count", "vote"):
            out.append({"lo": float(rng.choice([0.99, 0.95, 0.9, 0.8, 0.5])), "hi": float(rng.choice([0.99, 0.999])), "K": int(rng.choice([1, 5, 10]))})
        elif kind == "art":
            out.append({"K": int(rng.choice([1, 3, 5, 10])), "agg": str(rng.choice(["max", "mean"]))})
        elif kind == "catch":
            out.append({"q": [float(rng.choice([0.95, 0.99, 0.999])) for _ in range(5)], "use": [bool(rng.random() < 0.8) for _ in range(5)],
                        "K": int(rng.choice([1, 3, 5, 10]))})
    # dedupe
    seen, res = set(), []
    for c in out:
        k = json.dumps(c, sort_keys=True)
        if k not in seen: seen.add(k); res.append(c)
    return res

def lstm_scores(cfg, T, F, idx_tr, ytr, idx_eval, seed):
    import torch, torch.nn as nn
    torch.manual_seed(seed); np.random.seed(seed); torch.set_num_threads(NJ)
    S = seq_tensor(T, F, cfg["L"])
    tr = idx_tr
    if len(tr) > 150000: tr = np.random.default_rng(seed).choice(tr, 150000, replace=False)
    dev = torch.device(os.environ.get("RXW_DEVICE", "cpu") if (os.environ.get("RXW_DEVICE", "cpu") == "cpu" or torch.cuda.is_available()) else "cpu")  # opt-in GPU (A8b)
    Xtr = torch.tensor(S[tr]).to(dev); Ytr = torch.tensor(np.asarray(ytr_full_lookup(ytr, idx_tr, tr)), dtype=torch.float32).to(dev)
    class M(nn.Module):
        def __init__(s, d, h):
            super().__init__(); s.l = nn.LSTM(d, h, batch_first=True); s.o = nn.Linear(h, 1)
        def forward(s, x):
            o, _ = s.l(x); return s.o(o[:, -1]).squeeze(-1)
    m = M(S.shape[2], cfg["h"]).to(dev); opt = torch.optim.Adam(m.parameters(), lr=cfg["lr"])
    pw = torch.tensor(max(1.0, float((Ytr == 0).sum()) / max(float(Ytr.sum()), 1.0))).to(dev)
    lf = nn.BCEWithLogitsLoss(pos_weight=pw)
    for ep in range(cfg["ep"]):
        perm = torch.randperm(len(Xtr)).to(dev)
        for b in range(0, len(Xtr), 512):
            j = perm[b:b + 512]; opt.zero_grad(); l = lf(m(Xtr[j]), Ytr[j]); l.backward(); opt.step()
    m.eval(); outs = []
    with torch.no_grad():
        for idx in idx_eval:
            r = []
            for b in range(0, len(idx), 4096): r.append(m(torch.tensor(S[idx[b:b + 4096]]).to(dev)).cpu().numpy())
            outs.append(np.concatenate(r) if r else np.zeros(0))
    return outs

def ytr_full_lookup(ytr, idx_tr, sub):
    pos = {v: i for i, v in enumerate(idx_tr)}
    return [ytr[pos[v]] for v in sub]

def pampos_scores(cfg, T, idx_tr_benign, seed):
    """Benign-only next-step displacement predictor (PAMPOS-style); score = prediction error (higher = suspicious)."""
    import lightgbm as lgb
    df = T[["folder", "alias", "sendTime", "px", "py", "spd", "acl", "hed"]].copy(); df["i"] = np.arange(len(T))
    df = df.sort_values(["folder", "alias", "sendTime"]); g = df.groupby(["folder", "alias"], sort=False)
    ux = g.px.shift(1) - g.px.shift(2); uy = g.py.shift(1) - g.py.shift(2); un = np.hypot(ux, uy) + 1e-6
    vx = df.px - g.px.shift(1); vy = df.py - g.py.shift(1)
    along = (vx * ux + vy * uy) / un; lat = (vx * uy - vy * ux) / un
    X = pd.DataFrame({"dt1": df.sendTime - g.sendTime.shift(1), "dt2": g.sendTime.shift(1) - g.sendTime.shift(2), "un": un,
                      "spd": df.spd, "spd1": g.spd.shift(1), "acl": df.acl, "acl1": g.acl.shift(1),
                      "dh": ((df.hed - g.hed.shift(1)) + 180) % 360 - 180}).fillna(-999.0)
    ok = (~along.isna()).values
    Xa = np.empty((len(T), X.shape[1])); Xa[df.i.values] = X.values
    A = np.full(len(T), np.nan); A[df.i.values] = along.values
    Lt = np.full(len(T), np.nan); Lt[df.i.values] = lat.values
    OK = np.zeros(len(T), bool); OK[df.i.values] = ok
    tr = np.array([i for i in idx_tr_benign if OK[i]])
    if len(tr) > MAXTRAIN: tr = np.random.default_rng(seed).choice(tr, MAXTRAIN, replace=False)
    preds = []
    for tgt in (A, Lt):
        m = lgb.LGBMRegressor(n_estimators=cfg["n"], learning_rate=cfg["lr"], num_leaves=cfg["leaves"], random_state=seed, n_jobs=NJ, verbose=-1)
        m.fit(Xa[tr], tgt[tr]); preds.append(m.predict(Xa))
    err = np.hypot(np.nan_to_num(A) - preds[0], np.nan_to_num(Lt) - preds[1]); err[~OK] = 0.0
    return window_mean(T, err, cfg["K"])

def catch_scores(cfg, F, RF, T, ref_idx):
    cols = [np.abs(F["vres1"].values), np.abs(F["ares1"].values), np.minimum(F["hdiff_m1"].values, F["hdiff_c1"].values), F["spd"].values, RF["rd_max"].values]
    s = np.zeros(len(F))
    for c, q, u in zip(cols, cfg["q"], cfg["use"]):
        if not u: continue
        c = np.where(np.abs(c) > 900, 0.0, c)
        tau = np.quantile(c[ref_idx], q) + 1e-9
        s = np.maximum(s, c / tau)
    return window_mean(T, s, cfg["K"])

# ------------------------------------------------------------------ one experiment cell
def run_family(name, T, W, roles, seed, pdm, tuned, Wmax, eval_subsets, methods, out_scores=None):
    """T: transmissions with y, veh, role; W: witness rows (tid...). Returns (records, tuned_cfgs)."""
    rng = np.random.default_rng(1000 + seed)
    tr = np.where(roles == "train")[0]; va = np.where(roles == "val")[0]; te = np.where(roles == "test")[0]
    y = T.y.values.astype(int)
    trb = tr[y[tr] == 0]; vab = va[y[va] == 0]
    Wf = select_W(W, T, Wmax)
    F = stream_features(T); RF = receiver_features_W(Wf, T)
    scores = {}; chosen = {}
    def tune(kind, fn):
        cfgs = tuned.get(kind) and [tuned[kind]] or sample_cfgs(kind, rng, N_CFG)
        best, bc, bs = -1, None, None
        for c in cfgs:
            try: s = fn(c)
            except Exception as e:
                log("cfg fail", kind, c, repr(e)[:200]); continue
            a = fast_auc(y[va], s[va]) if len(cfgs) > 1 else 0
            a = -1 if np.isnan(a) else a
            if a > best: best, bc, bs = a, c, s
        chosen[kind] = bc; scores[kind] = bs
    Rq = pdm.R; Dp = pdm.Dp
    def rlohi(c): return Dp[c["lo"]], Rq[c["hi"]]
    if "rxw" in methods: tune("rxw", lambda c: window_mean(T, rxw_score(Wf, T, pdm, c), c["K"]))
    if "count" in methods: tune("count", lambda c: window_mean(T, count_contradictions(Wf, T, *rlohi(c)), c["K"]))
    if "vote" in methods: tune("vote", lambda c: window_mean(T, vote_score(Wf, T, *rlohi(c)), c["K"]))
    if "art" in methods: tune("art", lambda c: window_mean(T, np.where(RF[f"rd_{c['agg']}"].values < -900, 0, RF[f"rd_{c['agg']}"].values), c["K"]))
    if "catch" in methods: tune("catch", lambda c: catch_scores(c, F, RF, T, trb))
    trs = tr if len(tr) <= MAXTRAIN else np.random.default_rng(seed).choice(tr, MAXTRAIN, replace=False)
    def gb(kind, X):
        def f(c):
            p = fit_predict_gbdt(kind, c, X[trs], y[trs], [X], seed)[0]; return p
        return f
    Xs = F.values
    for k in ("xgb", "lgbm", "rf"):
        if k in methods: tune(k, gb(k, Xs))
    Xr = np.hstack([Xs, RF.values])
    if "gbdt_rcv" in methods: tune("gbdt_rcv", gb("lgbm", Xr))
    if "pampos" in methods: tune("pampos", lambda c: pampos_scores(c, T, trb, seed))
    if "lstm" in methods:
        def lf(c):
            out = lstm_scores(c, T, F, trs, y[trs], [np.arange(len(T))], seed)[0]; return out
        tune("lstm", lf)
    if "fused" in methods and "rxw" in scores:
        wf = np.column_stack([scores["rxw"], scores.get("count", np.zeros(len(T))), scores.get("vote", np.zeros(len(T)))])
        tune("fused", gb("lgbm", np.hstack([Xr, wf])))
    # thresholds on benign validation, evaluation on test subsets
    recs = []
    veh = T.veh.values
    att_veh = set(np.unique(veh[y == 1]))
    for m, s in scores.items():
        if s is None: continue
        s = np.nan_to_num(np.asarray(s, float), nan=0.0)
        thr = thr_at_fpr(s[vab], 0.01); thr01 = thr_at_fpr(s[vab], 0.001)
        for sub, mask in eval_subsets.items():
            idx = te[mask[te]]
            if len(idx) == 0 or y[idx].sum() == 0: continue
            r = eval_scores(y[idx], s[idx], thr, veh[idx], n_boot=NBOOT, seed=seed, thr01=thr01)
            r.update({"family": name, "subset": sub, "method": m, "seed": seed, "cfg": json.dumps(chosen.get(m)),
                      "val_auroc": fast_auc(y[va], s[va])})
            for pi in PIS:
                pe = prevalence_eval(y[idx], s[idx], thr, veh[idx], att_veh, pi, seed)
                for kk, vv in pe.items():
                    if kk != "pi": r[f"pi{int(pi*100)}_{kk}"] = vv
            recs.append(r)
        if out_scores is not None:
            out_scores[(name, m, seed)] = (s, thr)
    # DeLong: rxw vs every other method, per subset
    if "rxw" in scores:
        for sub, mask in eval_subsets.items():
            idx = te[mask[te]]
            if len(idx) == 0 or y[idx].sum() == 0: continue
            for m, s in scores.items():
                if m == "rxw" or s is None: continue
                a1, a2, z, p = delong(y[idx], scores["rxw"][idx], np.nan_to_num(np.asarray(s, float))[idx])
                recs.append({"family": name, "subset": sub, "method": f"DELONG_rxw_vs_{m}", "seed": seed, "auroc": a1, "auroc_other": a2, "z": z, "p": p})
    return recs, chosen, scores

# ------------------------------------------------------------------ injections (content-only, receivers untouched)
def directions(T):
    df = T[["folder", "sender", "sendTime", "tx", "ty"]].copy(); df["i"] = np.arange(len(T))
    df = df.sort_values(["folder", "sender", "sendTime"]); g = df.groupby(["folder", "sender"], sort=False)
    dx = g.tx.shift(-1) - g.tx.shift(1); dy = g.ty.shift(-1) - g.ty.shift(1)
    dx = dx.fillna(df.tx - g.tx.shift(1)).fillna(g.tx.shift(-1) - df.tx); dy = dy.fillna(df.ty - g.ty.shift(1)).fillna(g.ty.shift(-1) - df.ty)
    n = np.hypot(dx, dy); bad = (n < 0.5) | n.isna()
    ux = (dx / n).where(~bad); uy = (dy / n).where(~bad)
    df["ux"] = ux; df["uy"] = uy
    df["ux"] = df.groupby(["folder", "sender"]).ux.transform(lambda s: s.ffill().bfill()).fillna(1.0)
    df["uy"] = df.groupby(["folder", "sender"]).uy.transform(lambda s: s.ffill().bfill()).fillna(0.0)
    out = np.zeros((len(T), 2)); out[df.i.values, 0] = df.ux.values; out[df.i.values, 1] = df.uy.values
    return out

def inject(T0, att_param, family, U):
    """Content-only injection; receivers untouched. v2 (amendment A1): offset/drift use ONE rigid vector per attacker
    (its mean direction of travel), so every claimed kinematic field and the trajectory shape are preserved; replay
    interpolates the attacker's own true trajectory at exactly t - tau (no duplicated/skipped states)."""
    T = T0.copy(); T["y"] = 0; T["param"] = np.nan
    isatt = T.veh.isin(att_param.keys()).values
    par = T.veh.map(att_param).values.astype(float)
    if family in ("offset", "drift"):
        uv = pd.DataFrame({"veh": T.veh.values, "ux": U[:, 0], "uy": U[:, 1]})[isatt].groupby("veh")[["ux", "uy"]].mean()
        nrm = np.hypot(uv.ux, uv.uy).replace(0, 1.0); uv = uv.div(nrm, axis=0)
        ux = T.veh.map(uv.ux).values; uy = T.veh.map(uv.uy).values
        d = par.copy()
        if family == "drift":
            t0 = T.groupby("veh").sendTime.transform("min").values
            d = par * np.clip((T.sendTime.values - t0) / 30.0, 0, 1)
        m = isatt
        T.loc[m, "px"] = T.tx.values[m] + d[m] * ux[m]; T.loc[m, "py"] = T.ty.values[m] + d[m] * uy[m]
        T.loc[m, "y"] = 1; T.loc[m, "param"] = par[m]
    elif family == "replay":
        idx_all = np.where(isatt)[0]
        sub = T.iloc[idx_all][["veh", "sendTime", "tx", "ty", "spd", "acl", "hed"]].assign(i=idx_all).sort_values(["veh", "sendTime"])
        for v, g in sub.groupby("veh", sort=False):
            tau = att_param[v]; t = g.sendTime.values; tq = t - tau
            ok = tq >= t[0]
            if not ok.any(): continue
            ii = g.i.values[ok]
            for c_src, c_dst in (("tx", "px"), ("ty", "py"), ("spd", "spd"), ("acl", "acl")):
                T.iloc[ii, T.columns.get_loc(c_dst)] = np.interp(tq[ok], t, g[c_src].values)
            j = np.clip(np.searchsorted(t, tq[ok]), 0, len(t) - 1)
            T.iloc[ii, T.columns.get_loc("hed")] = g.hed.values[j]
            T.iloc[ii, T.columns.get_loc("y")] = 1; T.iloc[ii, T.columns.get_loc("param")] = tau
    return T

def power_control(W, T, r):
    """Delete receptions of attacker messages at witnesses farther than r from the TRUE transmitter position."""
    W = W.copy()
    att = T.y.values[W.tid.values] == 1
    dtrue = np.hypot(W.wx.values - T.tx.values[W.tid.values], W.wy.values - T.ty.values[W.tid.values])
    W.loc[att & (dtrue > r) & (W.rec.values == 1), "rec"] = 0
    return W

def add_colluders(W, T, tids, c, mode, Rlo, Rhi, rng):
    if c == 0 or len(tids) == 0: return W
    rows = []
    for k in range(c):
        ang = rng.uniform(0, 2 * np.pi, len(tids))
        if mode == "support":
            rr = rng.uniform(0, max(Rlo, 10) / 2, len(tids)); rec = 1
        else:  # frame: impossible far reception
            rr = np.full(len(tids), 1.5 * Rhi); rec = 1
        rows.append(pd.DataFrame({"tid": tids, "vid": f"colluder{k}", "wx": T.px.values[tids] + rr * np.cos(ang),
                                  "wy": T.py.values[tids] + rr * np.sin(ang), "rec": np.int8(rec)}))
    return pd.concat([W] + rows, ignore_index=True)
