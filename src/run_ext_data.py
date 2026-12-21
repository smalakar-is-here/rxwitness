# Driver: VeReMi Extension (in-simulation attacks, physical receptions) + adaptive offset injection on benign senders.
EXT_ATT = os.environ.get("RXW_EXT_ATT", "ConstPos_1416,ConstPosOffset_1416,RandomPos_1416,RandomPosOffset_1416,EventualStop_1416,DataReplay_1416").split(",")
BASE_ARCH = os.environ.get("RXW_EXT_BASE", "ConstPosOffset_1416")
MAXF = int(os.environ.get("RXW_MAXF", "0")) or None
METHODS = os.environ.get("RXW_METHODS", "rxw,count,vote,art,catch,xgb,lgbm,rf,gbdt_rcv,pampos,lstm,fused").split(",")
FAMS = os.environ.get("RXW_FAMS", "offset").split(",")
TAG = "ext"; RES = OUT + "/results"; ALL = []; SC_ROC = {}
def save(): pd.DataFrame(ALL).to_csv(f"{RES}/{TAG}_main.csv", index=False)
def roc_points(y, s, n=200):
    from sklearn.metrics import roc_curve
    f, t, _ = roc_curve(y, s)
    k = np.unique(np.r_[np.searchsorted(f, np.logspace(-4, 0, n)), len(f) - 1].clip(0, len(f) - 1))
    return f[k].tolist(), t[k].tolist()
def calib(T, roles, W):
    m = (roles[W.tid.values] == "train") & (T.y.values[W.tid.values] == 0)
    d = np.hypot(W.wx.values[m] - T.px.values[W.tid.values[m]], W.wy.values[m] - T.py.values[W.tid.values[m]])
    return PD(d, W.rec.values[m])
def ext_load(arch):
    R, G, GT = parse_ext(dl(20090854, f"{arch}.zip"), MAXF)
    att = G.drop_duplicates(["folder", "vid"]).set_index(["folder", "vid"]).att
    R["attacker"] = [int(att.get((f, s), 0) != 0) for f, s in zip(R.folder.values, R.sender.values)]
    R["sender"] = R.sender.astype(str); R["rcv"] = R.rcv.astype(str)
    T = build_transmissions(R)
    gt = GT.drop_duplicates(["folder", "mid"]).assign(sender=lambda d: d.sender.astype(str))
    T = T.merge(gt[["folder", "mid", "tx", "ty"]], on=["folder", "mid"], how="left")
    T["tx"] = T.tx.fillna(T.px); T["ty"] = T.ty.fillna(T.py)
    T["veh"] = T.folder + "|" + T.sender
    S = G[["folder", "vid", "t", "x", "y"]].copy(); S["vid"] = S.vid.astype(str)
    return R, S, T
def ext_testmask(T, salt=99):
    u = {v: int(hashlib.md5(f"test{salt}|{v}".encode()).hexdigest()[:8], 16) / 0xFFFFFFFF for v in np.unique(T.veh)}
    return np.array([u[v] < 0.15 for v in T.veh.values])

Wmax = float(os.environ.get("RXW_WMAX", "0")) or None; tuned_all = {}  # A9: pin Wmax to the original run when archives are split
for arch in EXT_ATT:
    try: R, S, T = ext_load(arch)
    except Exception as e: log("load fail", arch, repr(e)); continue
    log(arch, "receptions", len(R), "transmissions", len(T), "attack msg rate", float(T.y.mean()))
    if Wmax is None:
        cal = T[T.y == 0].sample(min(20000, int((T.y == 0).sum())), random_state=0)
        Tc, Wc = witness_pairs(cal, S, R, radius=3000.0)
        dc = np.hypot(Wc.wx.values - Tc.px.values[Wc.tid.values], Wc.wy.values - Tc.py.values[Wc.tid.values])
        pd0 = PD(dc, Wc.rec.values); Wmax = 1.5 * pd0.R[0.99]
        log("calibration", json.dumps(pd0.summary()), "Wmax", Wmax)
        json.dump({"Wmax": Wmax, "calibration_pass": pd0.summary()}, open(f"{RES}/{TAG}_data.json", "w"), indent=1)
    T, W = witness_pairs(T, S, R, radius=Wmax + 50.0)
    log(arch, "witness rows", len(W))
    tm = ext_testmask(T); tuned = {}
    for seed in SEEDS:
        roles = assign_roles(T, seed, tm, val_frac=0.15 / 0.85)
        pdm = calib(T, roles, W)
        recs, ch, sc = run_family(f"dataset:{arch}", T, W, roles, seed, pdm, tuned, Wmax, {"all": np.ones(len(T), bool)}, METHODS)
        if not tuned: tuned = ch
        ALL.extend(recs); save()
        if seed == SEEDS[0]:
            te = roles == "test"
            for m, s in sc.items():
                if s is not None: SC_ROC[f"dataset:{arch}|{m}"] = roc_points(T.y.values[te], np.nan_to_num(np.asarray(s, float))[te])
            json.dump(SC_ROC, open(f"{RES}/{TAG}_roc.json", "w"))
        log(arch, "seed", seed, "done")
    if arch == BASE_ARCH:
        keep = T.y.values == 0  # benign senders only; attackers remain as (honest-reporting) witnesses
        T0 = T[keep].copy(); T0["y"] = 0
        T0, W0 = witness_pairs(T0.drop(columns=["tid"]), S, R, radius=Wmax + 320.0, ref=("tx", "ty"))
        TESTMASK = ext_testmask(T0)
    del R, S, T, W
# T0, W0, TESTMASK, Wmax defined -> adaptive.py follows
