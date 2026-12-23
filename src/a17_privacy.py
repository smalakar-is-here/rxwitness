# PREREG A17: privacy cost of heard-lists (pseudonym linkability). Runs after rxw_core.py and rxw_exp.py.
# Each benign vehicle changes pseudonym once, at a uniformly random time in the middle 60% of its trace, then stays silent for q s.
# An eavesdropper with full coverage links each vanished old pseudonym to a new pseudonym that first appears in
# [t_c + q, t_c + q + 2]. Linkers:
#   K   = dead-reckoning distance;
#   H   = Jaccard distance of heard sender-pseudonym sets, 5 s before vs 5 s after;
#   K+H = sum of the two ranks.
SCEN = os.environ.get("RXW_SCEN", "highway_2"); ARCH = os.environ.get("RXW_A17_ARCH", "constantPositionOffset")
MAXF = int(os.environ["RXW_MAXF"]) if os.environ.get("RXW_MAXF") else None
QS = (0.0, 2.0, 5.0, 10.0); WIN = 2.0; HW = 5.0; os.makedirs(f"{OUT}/results", exist_ok=True)
R = parse_ng(dl(19665762, f"InTAS_{SCEN}_{ARCH}.zip"), MAXF)
R["rcv"] = R["rcv"].astype(str); R["sender"] = R["sender"].astype(str)
att = set(R.loc[R.attacker == 1, "sender"])
B = R.drop_duplicates(["folder", "mid"])[["folder", "sender", "sendTime", "px", "py"]]
ids_s = set(B.sender); ids_r = set(R.rcv)
log("A17", SCEN, "receptions", len(R), "beacons", len(B), "senders", len(ids_s), "receivers", len(ids_r),
    "id overlap", len(ids_s & ids_r), "attackers", len(att))
rows = []
for seed in SEEDS:
    rng = np.random.default_rng(seed + 1717)
    for folder, Bf in B.groupby("folder", sort=False):
        Rf = R[R.folder == folder][["rcv", "rcvTime", "sender", "sendTime"]]
        span = Bf.groupby("sender").sendTime.agg(["min", "max"])
        span = span[(span["max"] - span["min"] >= 20.0) & ~span.index.isin(att)]
        tc = pd.Series(span["min"].values + (0.2 + 0.6 * rng.random(len(span))) * (span["max"] - span["min"]).values, index=span.index)
        tc_all = pd.Series(np.inf, index=Bf.sender.unique()); tc_all.loc[tc.index] = tc
        for q in QS:
            # pseudonym = (vehicle, 0 before t_c / 1 from t_c + q); messages in the silent period are dropped
            tcb = tc_all.reindex(Bf.sender).values
            keep = (Bf.sendTime.values < tcb) | (Bf.sendTime.values >= tcb + q)
            Bq = Bf[keep].assign(ps=lambda d: d.sender + "#" + (d.sendTime.values >= tc_all.reindex(d.sender).values).astype(int).astype(str))
            first = Bq.groupby("ps").sendTime.min(); lastb = Bq.sort_values("sendTime").groupby("ps").tail(2)
            tcr = tc_all.reindex(Rf.sender).values
            Rk = Rf[(Rf.sendTime.values < tcr) | (Rf.sendTime.values >= tcr + q)].copy()
            Rk["sps"] = Rk.sender + "#" + (Rk.sendTime.values >= tc_all.reindex(Rk.sender).values).astype(int).astype(str)
            Rk["rps"] = Rk.rcv + "#" + (Rk.rcvTime.values >= tc_all.reindex(Rk.rcv).fillna(np.inf).values).astype(int).astype(str)
            Rk = Rk[(Rk.rcvTime.values < tc_all.reindex(Rk.rcv).fillna(np.inf).values) | (Rk.rcvTime.values >= tc_all.reindex(Rk.rcv).fillna(np.inf).values + q)]
            heard = {k: g for k, g in Rk.groupby("rps")[["rcvTime", "sps"]]}
            def hset(ps, t0, t1):
                g = heard.get(ps)
                return set() if g is None else set(g.sps.values[(g.rcvTime.values >= t0) & (g.rcvTime.values < t1)])
            for v, t in tc.items():
                old = v + "#0"; tgt = v + "#1"
                if tgt not in first.index or old not in first.index: continue
                cand = first[(first.values >= t + q) & (first.values < t + q + WIN)].index.tolist()
                if tgt not in cand or len(cand) < 2: continue
                lb = lastb[lastb.ps == old]
                if len(lb) < 2: continue
                (t1, x1, y1), (t2, x2, y2) = lb[["sendTime", "px", "py"]].values[-2:]
                vx, vy = (x2 - x1) / max(t2 - t1, 1e-3), (y2 - y1) / max(t2 - t1, 1e-3)
                fb = Bq[Bq.ps.isin(cand)].sort_values("sendTime").groupby("ps").head(1).set_index("ps").loc[cand]
                dk = np.hypot(fb.px.values - (x2 + vx * (fb.sendTime.values - t2)), fb.py.values - (y2 + vy * (fb.sendTime.values - t2)))
                Ho = hset(old, t - HW, t)
                dh = np.array([1.0 - len(Ho & (Hn := hset(c, ft, ft + HW))) / max(len(Ho | Hn), 1) for c, ft in zip(cand, fb.sendTime.values)])
                rk = pd.Series(dk).rank(method="min").values; rh = pd.Series(dh).rank(method="min").values
                ti = cand.index(tgt)
                def hit(score, tie):
                    best = np.lexsort((tie, score))[0]; return int(best == ti)
                rows.append(dict(scen=SCEN, seed=seed, folder=folder, q=q, n_cand=len(cand), heard_old=len(Ho),
                                 K=hit(dk, rng.random(len(cand))), H=hit(dh, rng.random(len(cand))), KH=hit(rk + rh, dk)))
        log("A17", SCEN, "seed", seed, folder, "changes so far", len(rows))
    df = pd.DataFrame(rows); df.to_csv(f"{OUT}/results/{SCEN}_a17_links.csv", index=False)
    log("A17 seed", seed, df[df.seed == seed].groupby("q")[["K", "H", "KH", "n_cand"]].mean().round(3).to_dict())
log("A17 DONE")
