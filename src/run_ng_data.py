# Driver: VeReMi NextGen scenario (dataset attacks + adaptive suite + bound/colluder/loss/inflation/overhead).
SCEN = os.environ.get("RXW_SCEN", "highway_2")
MAXF = int(os.environ.get("RXW_MAXF", "0")) or None
ATTACKS = [a for a in os.environ.get("RXW_ATTACKS", "constantPositionOffset,randomPositionOffset,positionMirroring,suddenStop,constantSpeedOffset").split(",") if a]
FAMS = os.environ.get("RXW_FAMS", "offset,replay,drift").split(",")
METHODS = os.environ.get("RXW_METHODS", "rxw,count,vote,art,catch,xgb,lgbm,rf,gbdt_rcv,pampos,lstm,fused").split(",")
TAG = f"ng_{SCEN}"
RES = OUT + "/results"; ALL = []; SC_ROC = {}
def save():
    pd.DataFrame(ALL).to_csv(f"{RES}/{TAG}_main.csv", index=False)

def roc_points(y, s, n=200):
    from sklearn.metrics import roc_curve
    f, t, _ = roc_curve(y, s)
    k = np.unique(np.r_[np.searchsorted(f, np.logspace(-4, 0, n)), len(f) - 1].clip(0, len(f) - 1))
    return f[k].tolist(), t[k].tolist()

log("scenario", SCEN, "maxfiles", MAXF)
base = parse_ng(dl(19665762, f"InTAS_{SCEN}.zip"), MAXF)
log("base receptions", len(base))
T0 = build_transmissions(base)
T0["tx"] = T0.px; T0["ty"] = T0.py
T0["sim"] = np.where(T0.folder == "Test", "test", "tv"); T0["veh"] = T0.sim + "|" + T0.sender
S = tracks_from_receptions(base)
# calibration pass for radius (benign, non-test transmissions only; never test)
cal = T0[T0.folder != "Test"].sample(min(20000, (T0.folder != "Test").sum()), random_state=0)
Tc, Wc = witness_pairs(cal, S, base, radius=3000.0)
dc = np.hypot(Wc.wx.values - Tc.px.values[Wc.tid.values], Wc.wy.values - Tc.py.values[Wc.tid.values])
pd0 = PD(dc, Wc.rec.values)
Wmax = 1.5 * pd0.R[0.99]; RADIUS = Wmax + 320.0
log("calibration", json.dumps(pd0.summary()), "Wmax", Wmax)
T0, W0 = witness_pairs(T0, S, base, radius=RADIUS)
log("transmissions", len(T0), "witness rows", len(W0), "receivers/msg", float(W0.rec.sum() / len(T0)))
json.dump({"scenario": SCEN, "n_receptions": int(len(base)), "n_transmissions": int(len(T0)), "n_witness_rows": int(len(W0)),
           "n_senders": int(T0.veh.nunique()), "Wmax": Wmax, "radius": RADIUS, "calibration_pass": pd0.summary()},
          open(f"{RES}/{TAG}_data.json", "w"), indent=1)
# overhead: distinct messages heard per vehicle per second
hb = base.assign(sec=np.floor(base.rcvTime)).groupby(["folder", "rcv", "sec"]).mid.nunique()
ov = {"heard_per_s_mean": float(hb.mean()), "heard_per_s_p95": float(hb.quantile(0.95)), "heard_per_s_max": int(hb.max())}
for n in ("mean", "p95"):
    k = ov[f"heard_per_s_{n}"]
    ov[f"bloom_bytes_fp1pct_{n}"] = float(-k * math.log(0.01) / (math.log(2) ** 2) / 8)
    ov[f"hash32_bytes_{n}"] = float(k * 4)
json.dump(ov, open(f"{RES}/{TAG}_overhead.json", "w"), indent=1)
del base

def calib(T, roles, W):
    m = (roles[W.tid.values] == "train") & (T.y.values[W.tid.values] == 0)
    d = np.hypot(W.wx.values[m] - T.px.values[W.tid.values[m]], W.wy.values[m] - T.py.values[W.tid.values[m]])
    return PD(d, W.rec.values[m])

tuned_all = {}
key = T0[["folder", "mid", "tid", "tx", "ty", "sim", "veh"]]
# ---------------- dataset attacks
for att in ATTACKS:
    try:
        Ra = parse_ng(dl(19665762, f"InTAS_{SCEN}_{att}.zip"), MAXF)
    except Exception as e:
        log("attack load fail", att, repr(e)); continue
    Ta = build_transmissions(Ra); del Ra
    Ta = key.merge(Ta.drop(columns=["sender"]), on=["folder", "mid"], how="left")
    miss = Ta.px.isna().sum(); log(att, "aligned", len(Ta), "missing", int(miss), "pos rate", float(Ta.y.mean()))
    Ta = Ta.fillna({"y": 0}); Ta["y"] = Ta.y.astype(int)
    for c in ("px", "py", "spd", "acl", "hed", "alias", "sendTime"):
        Ta[c] = Ta[c].fillna(T0[c])
    Ta["sender"] = T0.sender.values
    off = np.hypot(Ta.px - Ta.tx, Ta.py - Ta.ty)
    log(att, "claimed-true offset on attack msgs: median", float(off[Ta.y == 1].median()) if Ta.y.sum() else None)
    tuned = {}
    for seed in SEEDS:
        roles = assign_roles(Ta, seed, (Ta.folder == "Test").values)
        pdm = calib(T0.assign(y=0), roles, W0)
        recs, ch, sc = run_family(f"dataset:{att}", Ta, W0, roles, seed, pdm, tuned, Wmax, {"all": np.ones(len(Ta), bool)}, METHODS)
        if not tuned: tuned = ch
        ALL.extend(recs); save()
        if seed == SEEDS[0]:
            te = roles == "test"
            for m, s in sc.items():
                if s is not None: SC_ROC[f"dataset:{att}|{m}"] = roc_points(Ta.y.values[te], np.nan_to_num(np.asarray(s, float))[te])
            # inflation: random message split with leaky features vs leakage-free (same model family/config)
            Fl = stream_features(Ta, leaky=True).values; yv = Ta.y.values
            rr = np.random.default_rng(seed).random(len(Ta)) < 0.7
            for k in ("lgbm", "xgb"):
                cfg = tuned.get(k) or sample_cfgs(k, np.random.default_rng(0), 1)[0]
                p = fit_predict_gbdt(k, cfg, Fl[rr], yv[rr], [Fl[~rr]], seed)[0]
                ALL.append({"family": f"inflation:{att}", "subset": "random_split_leaky", "method": k, "seed": seed, "auroc": fast_auc(yv[~rr], p)})
        log(att, "seed", seed, "done")
    tuned_all[att] = tuned
json.dump(SC_ROC, open(f"{RES}/{TAG}_roc.json", "w"))

TESTMASK = (T0.folder == "Test").values
