# Extension loader definitions, extracted from run_ext_data.py (lines before the run loop). Used by recal_ext.py (PREREG A7).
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

