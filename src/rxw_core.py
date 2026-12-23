# RxWitness core library: parsing, witness index, scores, baselines, metrics.
# Runs on Kaggle CPU kernels (never locally). Concatenated with a driver into run.py at push time.
import os, io, json, zipfile, time, math, random, hashlib, urllib.request, collections, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
LOG_T0 = time.time()
def log(*a):
    print(f"[{time.time()-LOG_T0:7.0f}s]", *a, flush=True)

DATA = os.environ.get("RXW_DATA", "/kaggle/tmp_data"); OUT = os.environ.get("RXW_OUT", "/kaggle/working")
NJ = int(os.environ.get("RXW_NJ", "4"))
os.makedirs(DATA, exist_ok=True); os.makedirs(OUT + "/results", exist_ok=True)

def dl(rec, key):
    p = f"{DATA}/{key}"
    if not os.path.exists(p):
        for k in range(4):
            try:
                urllib.request.urlretrieve(f"https://zenodo.org/records/{rec}/files/{key}?download=1", p + ".part")
                os.replace(p + ".part", p); break
            except Exception as e:
                log("download retry", key, repr(e)); time.sleep(10 * (k + 1))
    return p

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

# ----------------------------------------------------------------- parsing: VeReMi NextGen
def _p3(s):
    a = s.split(","); return float(a[0]), float(a[1])

def parse_ng(zpath, max_files=None):
    """Return receptions DataFrame: folder, rcv, rcvTime, rx, ry, sender, alias, mid, sendTime, px, py, nx, ny, spd, acl, hed, attacker."""
    rows = []
    outer = zipfile.ZipFile(zpath)
    for inner in outer.namelist():
        if not inner.endswith(".zip"): continue
        folder = inner.split("/")[-2] if "/" in inner else inner  # Train / Test / Validation
        z = zipfile.ZipFile(io.BytesIO(outer.read(inner)))
        names = [n for n in z.namelist() if n.endswith(".json")]
        if max_files: names = names[:max_files]
        for n in names:
            rcv = os.path.basename(n.replace("\\", "/"))[:-5]   # NextGen Test zips use Windows "\\" paths
            arr = json.loads(z.read(n))
            for r in arr:
                R = r["receiver"]; S = r["sender"]
                rx, ry = _p3(R["pos"]); px, py = _p3(S["pos"]); nx, ny = _p3(S["pos_noise"])
                rows.append((folder, rcv, int(r["rcvTime"]) * 1e-9, rx, ry, str(r["sender_id"]), int(r["sender_alias"]),
                             int(r["messageID"]), int(r["sendTime"]) * 1e-9, px, py, nx, ny, float(S["spd"]), float(S["acl"]),
                             float(S["hed"]), int(r.get("attacker", 0))))
    df = pd.DataFrame(rows, columns=["folder", "rcv", "rcvTime", "rx", "ry", "sender", "alias", "mid", "sendTime", "px", "py",
                                     "nx", "ny", "spd", "acl", "hed", "attacker"])
    return df

# ----------------------------------------------------------------- parsing: VeReMi Extension
def parse_ext(zpath, max_files=None):
    """Return (receptions, own-gps samples, ground truth). folder = run id (inner zip)."""
    rec, gps, gt = [], [], []
    outer = zipfile.ZipFile(zpath)
    for inner in outer.namelist():
        if not inner.endswith(".zip"): continue
        folder = os.path.basename(inner)[:-4]
        z = zipfile.ZipFile(io.BytesIO(outer.read(inner)))
        names = [n for n in z.namelist() if n.endswith(".json")]
        if max_files: names = [n for n in names if "GroundTruth" in n] + [n for n in names if "GroundTruth" not in n][:max_files]
        for n in names:
            b = os.path.basename(n)
            txt = z.read(n).decode("utf-8", "replace")
            if b.startswith("traceGroundTruthJSON"):
                for line in txt.splitlines():
                    if not line.strip(): continue
                    r = json.loads(line)
                    if r.get("type") != 4: continue
                    gt.append((folder, int(r["sender"]), int(r["messageID"]), float(r["sendTime"]), r["pos"][0], r["pos"][1]))
                continue
            parts = b[:-5].split("-")  # traceJSON-<vid>-<mod>-A<a>-<start>-<run>
            vid = int(parts[1]); att = int(parts[3][1:])
            for line in txt.splitlines():
                if not line.strip(): continue
                r = json.loads(line)
                t = r.get("type")
                if t == 2:
                    gps.append((folder, vid, att, float(r["rcvTime"]), r["pos"][0], r["pos"][1], math.hypot(*r["spd"][:2])))
                elif t == 3:
                    sp = r["spd"]; ac = r["acl"]; hd = r["hed"]
                    rec.append((folder, vid, float(r["rcvTime"]), int(r["sender"]), int(r["senderPseudo"]), int(r["messageID"]),
                                float(r["sendTime"]), r["pos"][0], r["pos"][1], math.hypot(sp[0], sp[1]),
                                math.hypot(ac[0], ac[1]) * (1 if (ac[0] * sp[0] + ac[1] * sp[1]) >= 0 else -1),
                                math.degrees(math.atan2(hd[1], hd[0]))))
    R = pd.DataFrame(rec, columns=["folder", "rcv", "rcvTime", "sender", "alias", "mid", "sendTime", "px", "py", "spd", "acl", "hed"])
    G = pd.DataFrame(gps, columns=["folder", "vid", "att", "t", "x", "y", "spd"])
    T = pd.DataFrame(gt, columns=["folder", "sender", "mid", "sendTime", "tx", "ty"])
    return R, G, T

# ----------------------------------------------------------------- transmissions + tracks
def build_transmissions(R, label_col="attacker"):
    g = R.groupby(["folder", "mid"], sort=False)
    T = g.agg(sender=("sender", "first"), alias=("alias", "first"), sendTime=("sendTime", "first"), px=("px", "first"),
              py=("py", "first"), spd=("spd", "first"), acl=("acl", "first"), hed=("hed", "first"),
              y=(label_col, "max")).reset_index()
    T["sender"] = T["sender"].astype(str)
    return T

def tracks_from_receptions(R):
    S = R[["folder", "rcv", "rcvTime", "rx", "ry"]].rename(columns={"rcv": "vid", "rcvTime": "t", "rx": "x", "ry": "y"})
    S["vid"] = S["vid"].astype(str)
    return S.drop_duplicates(["folder", "vid", "t"])

def witness_pairs(T, S, R, radius, ref=("px", "py"), tol=1.5):
    """For each transmission (row of T), all vehicles with a self-reported position near sendTime (linear interp, |gap|<=tol)
    within `radius` of reference position (ref cols), plus all actual receivers. Returns DataFrame:
    tid, vid, wx, wy, rec (0/1). The sender itself is excluded."""
    out = []
    T = T.reset_index(drop=True); T["tid"] = np.arange(len(T))
    rec_set = R[["folder", "mid", "rcv"]].copy(); rec_set["rcv"] = rec_set["rcv"].astype(str)
    for folder, Tf in T.groupby("folder", sort=False):
        Sf = S[S.folder == folder].sort_values(["vid", "t"])
        if len(Sf) == 0: continue
        vids, vidx = np.unique(Sf.vid.values, return_inverse=True)
        tt = Sf.t.values; xx = Sf.x.values; yy = Sf.y.values
        key = vidx * 1e7 + tt
        order = np.argsort(key, kind="stable"); key = key[order]; vidx_s = vidx[order]; tt = tt[order]; xx = xx[order]; yy = yy[order]
        slot = np.floor(tt).astype(np.int64)
        act = pd.DataFrame({"slot": slot, "v": vidx_s}).drop_duplicates()
        # active vehicles in slots s-1, s, s+1 of the transmission
        Tf = Tf.copy(); Tf["slot"] = np.floor(Tf.sendTime.values).astype(np.int64)
        parts = []
        for dsl in (-1, 0, 1):
            a = act.copy(); a["slot"] = a["slot"] - dsl
            parts.append(Tf[["tid", "slot", "sendTime", ref[0], ref[1], "sender"]].merge(a, on="slot"))
        P = pd.concat(parts).drop_duplicates(["tid", "v"])
        if len(P) == 0: continue
        q = P.v.values * 1e7 + P.sendTime.values
        i = np.searchsorted(key, q)
        i0 = np.clip(i - 1, 0, len(key) - 1); i1 = np.clip(i, 0, len(key) - 1)
        ok0 = (vidx_s[i0] == P.v.values) & (P.sendTime.values - tt[i0] <= tol) & (P.sendTime.values >= tt[i0])
        ok1 = (vidx_s[i1] == P.v.values) & (tt[i1] - P.sendTime.values <= tol) & (tt[i1] >= P.sendTime.values)
        w = np.where(ok0 & ok1, (P.sendTime.values - tt[i0]) / np.maximum(tt[i1] - tt[i0], 1e-9), np.where(ok0, 0.0, 1.0))
        wx = np.where(ok0 & ok1, xx[i0] + w * (xx[i1] - xx[i0]), np.where(ok0, xx[i0], xx[i1]))
        wy = np.where(ok0 & ok1, yy[i0] + w * (yy[i1] - yy[i0]), np.where(ok0, yy[i0], yy[i1]))
        # one-sided only if gap small (no extrapolation beyond 0.5 s)
        one = (ok0 ^ ok1)
        gap = np.where(ok0, P.sendTime.values - tt[i0], tt[i1] - P.sendTime.values)
        good = (ok0 & ok1) | (one & (gap <= 0.5))
        P = P.assign(vid=vids[P.v.values], wx=wx, wy=wy)[good]
        P = P[P.vid != P.sender.astype(str)]
        rs = rec_set[rec_set.folder == folder].merge(Tf[["tid", "mid"]], on="mid")[["tid", "rcv"]].rename(columns={"rcv": "vid"})
        rs["rec"] = 1
        P = P.merge(rs, on=["tid", "vid"], how="left"); P["rec"] = P["rec"].fillna(0).astype(np.int8)
        d = np.hypot(P.wx.values - P[ref[0]].values, P.wy.values - P[ref[1]].values)
        P = P[(d <= radius) | (P.rec.values == 1)]
        out.append(P[["tid", "vid", "wx", "wy", "rec"]])
    W = pd.concat(out, ignore_index=True) if out else pd.DataFrame(columns=["tid", "vid", "wx", "wy", "rec"])
    return T, W

# ----------------------------------------------------------------- reception model
class PD:
    """Isotonic, non-increasing reception probability p(d), fit on benign training pairs."""
    def __init__(self, d, r, grid=5.0, dmax=3000.0):
        from sklearn.isotonic import IsotonicRegression
        self.iso = IsotonicRegression(increasing=False, y_min=0.0, y_max=1.0, out_of_bounds="clip").fit(d, r)
        self.grid = np.arange(0, dmax, grid); self.tab = self.iso.predict(self.grid)
        dr = d[r == 1]
        self.R = {q: float(np.quantile(dr, q)) for q in (0.5, 0.9, 0.95, 0.99, 0.999)} if len(dr) else {}
        # distance at which p drops below levels
        self.Dp = {lv: float(self.grid[np.argmax(self.tab < lv)]) if (self.tab < lv).any() else float(dmax) for lv in (0.99, 0.95, 0.9, 0.8, 0.5)}
    def __call__(self, d, s=1.0):
        return np.interp(np.asarray(d) / s, self.grid, self.tab)
    def summary(self):
        return {"R_quantiles_of_reception_distance": self.R, "dist_where_p_below": self.Dp,
                "p_at": {int(x): float(self(x)) for x in (0, 50, 100, 200, 300, 400, 500, 700, 1000, 1500)}}

# ----------------------------------------------------------------- RxWitness scores
def witness_terms(W, T, pdm, cx="px", cy="py", clip=1e-3, s=1.0):
    d = np.hypot(W.wx.values - T[cx].values[W.tid.values], W.wy.values - T[cy].values[W.tid.values])
    p = np.clip(pdm(d, s), clip, 1 - clip)
    o = W.rec.values
    nll = -(o * np.log(p) + (1 - o) * np.log(1 - p))
    ent = -(p * np.log(p) + (1 - p) * np.log(1 - p))
    return d, nll - ent, nll

def _trim_top(tid, ex, k, n):
    if k <= 0: return np.zeros(n)
    tmp = pd.DataFrame({"tid": tid, "ex": ex}).sort_values(["tid", "ex"], ascending=[True, False])
    tmp["r"] = tmp.groupby("tid").cumcount()
    drop = tmp[(tmp.r < k) & (tmp.ex > 0)]
    return np.bincount(drop.tid.values, weights=drop.ex.values, minlength=n)

def rxw_score(W, T, pdm, cfg, cx="px", cy="py"):
    """Per-transmission RxWitness score = excess surprise of the observed (non-)reception pattern under the claim
    (sum over witnesses of NLL minus its expectation under the honest model). GLRT variant: NLL minimised over the
    attacker's power scale s. Trim: drop the `trim` most incriminating witness terms (Byzantine robustness)."""
    n = len(T); tid = W.tid.values
    d, ex, nll = witness_terms(W, T, pdm, cx, cy, cfg["clip"], 1.0)
    ent_tot = np.bincount(tid, weights=nll - ex, minlength=n)
    if cfg.get("glrt"):
        best = None
        for s in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
            _, ex_s, nll_s = witness_terms(W, T, pdm, cx, cy, cfg["clip"], s)
            tot = np.bincount(tid, weights=nll_s, minlength=n) - _trim_top(tid, nll_s - (nll - ex), cfg.get("trim", 0), n)
            best = tot if best is None else np.minimum(best, tot)
        sc = best - ent_tot
    else:
        sc = np.bincount(tid, weights=ex, minlength=n) - _trim_top(tid, ex, cfg.get("trim", 0), n)
    if cfg.get("norm") == "sqrt":
        cnt = np.bincount(tid, minlength=n); sc = sc / np.sqrt(np.maximum(cnt, 1))
    return sc

def count_contradictions(W, T, Rlo, Rhi, cx="px", cy="py"):
    d = np.hypot(W.wx.values - T[cx].values[W.tid.values], W.wy.values - T[cy].values[W.tid.values])
    c = ((W.rec.values == 1) & (d > Rhi)) | ((W.rec.values == 0) & (d < Rlo))
    return np.bincount(W.tid.values, weights=c.astype(float), minlength=len(T))

def vote_score(W, T, Rlo, Rhi, cx="px", cy="py"):
    c = count_contradictions(W, T, Rlo, Rhi, cx, cy)
    n = np.bincount(W.tid.values, minlength=len(T))
    return c / np.maximum(n, 1)

def window_mean(T, score, K):
    """Mean of score over the last K transmissions of the same pseudonym (causal)."""
    if K <= 1: return score
    df = pd.DataFrame({"a": T.alias.values, "f": T.folder.values, "t": T.sendTime.values, "s": score, "i": np.arange(len(T))})
    df = df.sort_values(["f", "a", "t"]).reset_index(drop=True)
    m = df.groupby(["f", "a"], sort=False)["s"].rolling(K, min_periods=1).mean().reset_index(level=[0, 1], drop=True)
    out = np.empty(len(T)); out[df.i.values] = m.sort_index().values
    return out

def receiver_features_W(W, T, cx="px", cy="py"):
    """Single-receiver witness context (ART-like): distance between each actual receiver and the claimed position."""
    Wr = W[W.rec.values == 1]
    d = np.hypot(Wr.wx.values - T[cx].values[Wr.tid.values], Wr.wy.values - T[cy].values[Wr.tid.values])
    a = pd.DataFrame({"tid": Wr.tid.values, "d": d}).groupby("tid").d.agg(["mean", "max", "min"])
    out = np.full((len(T), 3), -999.0); out[a.index.values] = a.values
    return pd.DataFrame(out, columns=["rd_mean", "rd_max", "rd_min"])

# ----------------------------------------------------------------- sender-stream features
def stream_features(T, leaky=False):
    df = T[["folder", "alias", "sendTime", "px", "py", "spd", "acl", "hed"]].copy()
    df["i"] = np.arange(len(T))
    df = df.sort_values(["folder", "alias", "sendTime"])
    g = df.groupby(["folder", "alias"], sort=False)
    F = pd.DataFrame(index=df.index)
    F["spd"] = df.spd; F["acl"] = df.acl; F["absacl"] = df.acl.abs()
    hr = np.radians(df.hed.values)
    for L in (1, 2, 3):
        dt = df.sendTime - g.sendTime.shift(L); dx = df.px - g.px.shift(L); dy = df.py - g.py.shift(L)
        disp = np.hypot(dx, dy)
        F[f"dt{L}"] = dt; F[f"disp{L}"] = disp
        F[f"vres{L}"] = disp / dt - (df.spd + g.spd.shift(L)) / 2
        F[f"ares{L}"] = (df.spd - g.spd.shift(L)) / dt - df.acl
        F[f"dhed{L}"] = np.abs(((df.hed - g.hed.shift(L)) + 180) % 360 - 180)
        ang = np.arctan2(dy, dx)
        # two heading conventions (math: atan2 order; compass: 0=north clockwise)
        F[f"hdiff_m{L}"] = np.abs(np.angle(np.exp(1j * (ang - hr))))
        F[f"hdiff_c{L}"] = np.abs(np.angle(np.exp(1j * (ang - (np.pi / 2 - hr)))))
    F["dspd1"] = df.spd - g.spd.shift(1); F["dacl1"] = df.acl - g.acl.shift(1)
    if leaky:
        F["cnt_so_far"] = g.cumcount(); F["alias_num"] = df.alias.astype(float); F["t_abs"] = df.sendTime
        F["n_alias_total"] = g.sendTime.transform("size")
    F = F.fillna(-999.0)
    out = np.empty((len(T), F.shape[1])); out[df.i.values] = F.values
    return pd.DataFrame(out, columns=F.columns)

def receiver_features(R, T):
    """Single-receiver witness context (ART-like): distance between receiver and claimed position, aggregated per transmission."""
    m = R[["folder", "mid", "rx", "ry"]].merge(T[["folder", "mid", "px", "py", "tid"]], on=["folder", "mid"])
    m["d"] = np.hypot(m.rx - m.px, m.ry - m.py)
    a = m.groupby("tid").d.agg(["mean", "max", "min"])
    out = np.full((len(T), 3), -999.0); out[a.index.values] = a.values
    return pd.DataFrame(out, columns=["rd_mean", "rd_max", "rd_min"])

def seq_tensor(T, F, L=10):
    """Last-L feature vectors of the same pseudonym (zero padded) for the LSTM."""
    df = pd.DataFrame({"f": T.folder.values, "a": T.alias.values, "t": T.sendTime.values, "i": np.arange(len(T))}).sort_values(["f", "a", "t"])
    X = F.values.astype(np.float32); X = np.where(X == -999.0, 0.0, X)
    mu = X.mean(0); sd = X.std(0) + 1e-6; X = (X - mu) / sd
    X = np.clip(X, -10, 10)
    order = df.i.values; grp = (df.f.astype(str) + "|" + df.a.astype(str)).values
    seq = np.zeros((len(T), L, X.shape[1]), np.float32)
    pos_in = df.groupby(["f", "a"]).cumcount().values
    for lag in range(L):
        src = np.roll(order, lag)
        valid = pos_in >= lag
        seq[order[valid], L - 1 - lag] = X[src[valid]]
    return seq

# ----------------------------------------------------------------- metrics
def fast_auc(y, s, w=None):
    y = np.asarray(y); s = np.asarray(s, float)
    if w is None: w = np.ones(len(y))
    o = np.argsort(s, kind="mergesort"); s = s[o]; y = y[o]; w = w[o]
    # tie groups
    _, idx, cnt = np.unique(s, return_index=True, return_counts=True)
    wp = w * (y == 1); wn = w * (y == 0)
    gp = np.add.reduceat(wp, idx); gn = np.add.reduceat(wn, idx)
    cn = np.cumsum(gn) - gn
    P = gp.sum(); N = gn.sum()
    if P == 0 or N == 0: return np.nan
    return float((gp * (cn + 0.5 * gn)).sum() / (P * N))

def thr_at_fpr(neg_scores, fpr):
    neg = np.sort(np.asarray(neg_scores, float))
    if len(neg) == 0: return np.inf
    k = int(np.ceil((1 - fpr) * len(neg))) - 1
    return float(neg[min(max(k, 0), len(neg) - 1)])

def delong(y, s1, s2):
    """Paired DeLong test (fast, Sun & Xu 2014). Returns auc1, auc2, z, p."""
    from scipy.stats import norm, rankdata
    y = np.asarray(y); pos = y == 1; neg = ~pos
    m, n = pos.sum(), neg.sum()
    if m < 2 or n < 2: return np.nan, np.nan, np.nan, np.nan
    V = []
    aucs = []
    for s in (s1, s2):
        s = np.asarray(s, float)
        x, z = s[pos], s[neg]
        tx = rankdata(x); tz = rankdata(z); tall = rankdata(np.concatenate([x, z]))
        auc = (tall[:m].sum() - m * (m + 1) / 2) / (m * n)
        v01 = (tall[:m] - tx) / n; v10 = 1 - (tall[m:] - tz) / m
        V.append((v01, v10)); aucs.append(auc)
    s01 = np.cov(np.vstack([V[0][0], V[1][0]])); s10 = np.cov(np.vstack([V[0][1], V[1][1]]))
    S = s01 / m + s10 / n
    var = S[0, 0] + S[1, 1] - 2 * S[0, 1]
    zv = (aucs[0] - aucs[1]) / np.sqrt(max(var, 1e-12))
    return float(aucs[0]), float(aucs[1]), float(zv), float(2 * (1 - norm.cdf(abs(zv))))

def eval_scores(y, s, thr, groups, n_boot=1000, seed=0, thr01=None):
    """AUROC, AUPRC, TPR/FPR at fixed threshold with sender-cluster bootstrap CIs."""
    from sklearn.metrics import average_precision_score
    y = np.asarray(y); s = np.asarray(s, float)
    s = np.nan_to_num(s, nan=-1e9, posinf=1e9, neginf=-1e9)
    res = {"n": int(len(y)), "n_pos": int(y.sum()), "auroc": fast_auc(y, s),
           "auprc": float(average_precision_score(y, s)) if 0 < y.sum() < len(y) else np.nan}
    flag = s > thr
    res["tpr"] = float(flag[y == 1].mean()) if y.sum() else np.nan
    res["fpr"] = float(flag[y == 0].mean()) if (y == 0).sum() else np.nan
    if thr01 is not None:
        f2 = s > thr01; res["tpr_at_0.1"] = float(f2[y == 1].mean()) if y.sum() else np.nan; res["fpr_at_0.1"] = float(f2[y == 0].mean())
    # cluster bootstrap (scores sorted once; O(n) per resample)
    ug, gi = np.unique(groups, return_inverse=True)
    o = np.argsort(s, kind="mergesort"); ss = s[o]; yo = y[o]; go = gi[o]
    _, idx = np.unique(ss, return_index=True)
    rng = np.random.default_rng(seed); B = {"auroc": [], "tpr": [], "fpr": []}
    for b in range(n_boot):
        c = rng.integers(0, len(ug), len(ug))
        cw = np.bincount(c, minlength=len(ug)).astype(float)
        wo = cw[go]
        gp = np.add.reduceat(wo * (yo == 1), idx); gn = np.add.reduceat(wo * (yo == 0), idx)
        Pp, Nn = gp.sum(), gn.sum()
        B["auroc"].append(float((gp * (np.cumsum(gn) - 0.5 * gn)).sum() / (Pp * Nn)) if Pp > 0 and Nn > 0 else np.nan)
        w = cw[gi]
        wp = w * (y == 1); wn = w * (y == 0)
        B["tpr"].append((wp * flag).sum() / max(wp.sum(), 1e-9)); B["fpr"].append((wn * flag).sum() / max(wn.sum(), 1e-9))
    for k, v in B.items():
        v = np.array(v, float); v = v[~np.isnan(v)]
        res[k + "_ci"] = [float(np.quantile(v, 0.025)), float(np.quantile(v, 0.975))] if len(v) else [np.nan, np.nan]
    return res

def prevalence_eval(y, s, thr, veh, att_veh, pi, seed):
    """Resample test vehicles so a fraction pi of senders are attackers; precision/recall/F1 at thr."""
    rng = np.random.default_rng(seed)
    uv = np.unique(veh); A = np.array([v for v in uv if v in att_veh]); Bn = np.array([v for v in uv if v not in att_veh])
    if len(A) == 0 or len(Bn) == 0: return {}
    nA = len(A); nB = len(Bn)
    if nA / (nA + nB) > pi: nA = max(1, int(round(pi * nB / (1 - pi))))
    else: nB = max(1, int(round(nA * (1 - pi) / pi)))
    keep = set(rng.choice(A, min(nA, len(A)), replace=False)) | set(rng.choice(Bn, min(nB, len(Bn)), replace=False))
    m = np.array([v in keep for v in veh])
    yy = np.asarray(y)[m]; ff = (np.asarray(s)[m] > thr)
    tp = (ff & (yy == 1)).sum(); fp = (ff & (yy == 0)).sum(); fn = ((~ff) & (yy == 1)).sum()
    prec = tp / max(tp + fp, 1); rec = tp / max(tp + fn, 1)
    return {"pi": pi, "veh_att": int(min(nA, len(A))), "veh_ben": int(min(nB, len(Bn))), "msg_prev": float(yy.mean()) if len(yy) else np.nan,
            "precision": float(prec), "recall": float(rec), "f1": float(2 * prec * rec / max(prec + rec, 1e-9))}

def poisson_binomial_cdf(probs, f):
    """P[sum Bernoulli(probs) <= f] via DP (f small)."""
    dp = np.zeros(f + 2); dp[0] = 1.0
    for p in probs:
        dp[1:] = dp[1:] * (1 - p) + dp[:-1] * p; dp[0] *= (1 - p)
    return float(dp[: f + 1].sum())
