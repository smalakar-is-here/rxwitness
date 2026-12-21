# Aggregate VM run outputs into tables (markdown + csv) and figures. Runs on the VM (light).
import os, glob, json, math, sys
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.stats import poisson
B = os.path.expanduser("~/V2X_SECURITY/rxwitness"); OUTD = f"{B}/report"; os.makedirs(f"{OUTD}/results", exist_ok=True); os.makedirs(f"{OUTD}/figures", exist_ok=True)
plt.rcParams.update({"font.size": 8, "figure.dpi": 150, "axes.spines.top": False, "axes.spines.right": False})
MORDER = ["rxw", "fused", "count", "vote", "art", "gbdt_rcv", "catch", "xgb", "lgbm", "rf", "lstm", "pampos"]
MNAME = {"rxw": "RxWitness", "fused": "RxWitness+GBDT", "count": "RxW count rule", "vote": "Neighbour vote", "art": "ART",
         "gbdt_rcv": "GBDT+rcv-dist", "catch": "CaTCH-style", "xgb": "XGBoost", "lgbm": "LightGBM", "rf": "RandomForest",
         "lstm": "LSTM", "pampos": "PAMPOS-style"}
SENDER_ONLY = {"catch_noart": None, "xgb": 1, "lgbm": 1, "rf": 1, "lstm": 1, "pampos": 1}
COL = dict(zip(MORDER, plt.cm.tab20(np.linspace(0, 1, len(MORDER)))))

def load(pattern, excl="_a3_"):
    fs = [f for f in glob.glob(f"{B}/runs/*/results/{pattern}") if excl not in os.path.basename(f)]
    return pd.concat([pd.read_csv(f).assign(src=f.split("/runs/")[1].split("/")[0]) for f in fs], ignore_index=True) if fs else pd.DataFrame()


def scen_of(src):
    s = src.replace("_stress_v2", "").replace("_stress", "").replace("_v2", "").replace("_ds", "")
    return {"hw2": "ng_highway_2", "ub2": "ng_urban_2"}.get(s, s)

def ci_str(m, lo, hi, d=3):
    return f"{m:.{d}f} [{lo:.{d}f}, {hi:.{d}f}]" if not (pd.isna(m)) else "n/a"

def agg(df):
    """Mean over seeds; CI = envelope (min lower, max upper) of per-seed sender-cluster bootstrap CIs (conservative)."""
    rows = []
    for k, g in df.groupby(["scen", "family", "subset", "method"]):
        r = dict(zip(["scen", "family", "subset", "method"], k)); r["seeds"] = g.seed.nunique()
        for m in ("auroc", "tpr", "fpr"):
            r[m] = g[m].mean()
            if f"{m}_ci" in g:
                cis = g[f"{m}_ci"].dropna().apply(lambda s: json.loads(s) if isinstance(s, str) else s)
                r[f"{m}_lo"] = min(c[0] for c in cis) if len(cis) else np.nan; r[f"{m}_hi"] = max(c[1] for c in cis) if len(cis) else np.nan
        for c in ("auprc", "tpr_at_0.1", "pi3_precision", "pi10_precision", "pi30_precision", "pi3_f1", "pi10_f1", "pi30_f1"):
            if c in g: r[c] = g[c].mean()
        rows.append(r)
    return pd.DataFrame(rows)

M = load("*_main.csv")
if len(M):
    M["scen"] = M.src.map(scen_of)
    M["cfg"] = M.get("cfg")
    for c in ("auroc_ci", "tpr_ci", "fpr_ci"):
        if c in M: M[c] = M[c].apply(lambda s: s.replace("nan", "NaN") if isinstance(s, str) else s)
    main = M[~M.method.astype(str).str.startswith("DELONG") & ~M.family.astype(str).str.startswith("inflation")]
    A = agg(main); A.to_csv(f"{OUTD}/results/summary_all.csv", index=False)
    D = M[M.method.astype(str).str.startswith("DELONG")]
    if len(D):
        Dg = D.groupby(["src", "family", "subset", "method"]).agg(auroc_rxw=("auroc", "mean"), auroc_other=("auroc_other", "mean"),
                                                                p_max=("p", "max"), p_min=("p", "min")).reset_index()
        Dg.to_csv(f"{OUTD}/results/delong.csv", index=False)
    I = M[M.family.astype(str).str.startswith("inflation")].copy(); I["src"] = I.scen
    if len(I): I.to_csv(f"{OUTD}/results/inflation_raw.csv", index=False)

    md = []
    def table(title, sub_df, cols=("auroc", "tpr", "fpr"), extra=("pi3_precision", "pi10_precision")):
        md.append(f"\n### {title}\n")
        hdr = "| scenario | family/subset | method | AUROC [95% CI] | TPR@1%FPR [95% CI] | test FPR | " + " | ".join(extra) + " | seeds |"
        md.append(hdr); md.append("|" + "---|" * (hdr.count("|") - 1))
        sub_df = sub_df.assign(o=sub_df.method.map({m: i for i, m in enumerate(MORDER)})).sort_values(["scen", "family", "subset", "o"])
        for _, r in sub_df.iterrows():
            md.append(f"| {r.scen} | {r.family} / {r.subset} | {MNAME.get(r.method, r.method)} | {ci_str(r.auroc, r.get('auroc_lo'), r.get('auroc_hi'))} | "
                      f"{ci_str(r.tpr, r.get('tpr_lo'), r.get('tpr_hi'))} | {r.fpr:.3f} | " + " | ".join(f"{r.get(e, np.nan):.3f}" for e in extra) + f" | {r.seeds} |")
    table("Table B: official dataset attacks (leakage-free, vehicle-disjoint; threshold = 1% FPR on benign validation)", A[A.family.str.startswith("dataset")])
    table("Table C: adaptive suite (content-only injection on clean base traces)", A[A.family.isin(["offset", "replay", "drift", "power"])])
    st = A[A.family.str.startswith("stress")]
    if len(st): table("Table S: channel stress (log-normal shadowing re-draw of receptions)", st)
    if len(I):
        md.append("\n### Table A: inflation, random message split with count/ID features vs leakage-free (AUROC)\n")
        md.append("| scenario | attack | model | random split, leaky features | leakage-free (vehicle-disjoint, no count/ID) | delta |"); md.append("|---|---|---|---|---|---|")
        for (src, fam, meth), g in I.groupby(["src", "family", "method"]):
            att = fam.split(":")[1]
            lf = A[(A.scen == src) & (A.family == f"dataset:{att}") & (A.method == meth)]
            v = lf.auroc.values[0] if len(lf) else np.nan
            md.append(f"| {src} | {att} | {meth} | {g.auroc.mean():.3f} | {v:.3f} | {g.auroc.mean() - v:+.3f} |")
    if len(D):
        md.append("\n### DeLong tests, RxWitness vs each method (per seed; max p over seeds shown)\n")
        md.append("| scenario | family/subset | comparison | AUROC RxW | AUROC other | max p over seeds |"); md.append("|---|---|---|---|---|---|")
        for _, r in Dg.iterrows():
            md.append(f"| {r.src} | {r.family} / {r.subset} | {r.method.replace('DELONG_rxw_vs_', 'vs ')} | {r.auroc_rxw:.3f} | {r.auroc_other:.3f} | {r.p_max:.2g} |")
    open(f"{OUTD}/results/tables.md", "w").write("\n".join(md))

    # Fig: offset sweep TPR@1%FPR vs delta
    for scen in sorted(A.scen.unique()):
        for fam, xs in (("offset", [5, 10, 20, 50, 100, 200, 300]), ("replay", [2, 5, 10])):
            S = A[(A.scen == scen) & (A.family == fam) & A.subset.str.startswith(fam + "=")]
            if not len(S): continue
            fig, ax = plt.subplots(figsize=(3.4, 2.4))
            for m in MORDER:
                s = S[S.method == m]
                if not len(s): continue
                x = s.subset.str.split("=").str[1].astype(float); o = np.argsort(x.values)
                ax.errorbar(x.values[o], s.tpr.values[o], yerr=[s.tpr.values[o] - s.tpr_lo.values[o], s.tpr_hi.values[o] - s.tpr.values[o]],
                            label=MNAME[m], color=COL[m], lw=1.4 if m in ("rxw", "fused") else 0.8, marker="o", ms=2, capsize=1.5)
            ax.axhline(0.01, color="k", ls=":", lw=0.6)
            ax.set_xscale("log"); ax.set_xlabel("offset δ (m)" if fam == "offset" else "replay delay τ (s)"); ax.set_ylabel("TPR at 1% val-FPR"); ax.set_ylim(-0.02, 1.02)
            ax.legend(fontsize=5, ncol=2, frameon=False); ax.set_title(f"{scen}: {fam}")
            fig.tight_layout(); fig.savefig(f"{OUTD}/figures/fig_{fam}_sweep_{scen}.pdf"); fig.savefig(f"{OUTD}/figures/fig_{fam}_sweep_{scen}.png"); plt.close(fig)

# Fig: ROC curves
for f in glob.glob(f"{B}/runs/*/results/*_roc.json"):
    scen = scen_of(f.split("/runs/")[1].split("/")[0]); R = json.load(open(f))
    for key in ("offset=50", "offset=20", "replay=5", "dataset:constantPositionOffset", "dataset:ConstPosOffset_1416"):
        ks = [k for k in R if k.split("|")[0] == key]
        if not ks: continue
        fig, ax = plt.subplots(figsize=(3.0, 2.6))
        for k in ks:
            m = k.split("|")[1]; fp, tp = R[k]
            ax.plot(np.maximum(fp, 1e-4), tp, label=MNAME.get(m, m), color=COL.get(m), lw=1.4 if m in ("rxw", "fused") else 0.8)
        ax.axvline(0.01, color="k", ls=":", lw=0.6); ax.set_xscale("log"); ax.set_xlim(1e-4, 1); ax.set_xlabel("FPR (test)"); ax.set_ylabel("TPR")
        ax.set_title(f"{scen}: {key}", fontsize=7); ax.legend(fontsize=5, frameon=False)
        fig.tight_layout(); nm = key.replace(":", "_").replace("=", "")
        fig.savefig(f"{OUTD}/figures/fig_roc_{scen}_{nm}.pdf"); fig.savefig(f"{OUTD}/figures/fig_roc_{scen}_{nm}.png"); plt.close(fig)

# Fig + table: bound vs empirical
rows = []
for f in glob.glob(f"{B}/runs/*/results/*bound_raw.csv"):
    src = scen_of(f.split("/runs/")[1].split("/")[0]); b = pd.read_csv(f)
    if "sigma" not in b: b["sigma"] = -1
    metas = [json.load(open(x)) for x in glob.glob(os.path.dirname(f) + "/*bound_meta_s*.json")]
    lam = np.nanmean([m["lambda_linear_est"] for m in metas]) if metas else np.nan
    g = b.groupby(["sigma", "delta", "f"]).agg(pred=("pred_evade_pb", "mean"), obs=("obs_evade", "mean"), n=("obs_evade", "size")).reset_index()
    g["obs_lo"] = g.obs - 1.96 * np.sqrt(g.obs * (1 - g.obs) / g.n); g["obs_hi"] = g.obs + 1.96 * np.sqrt(g.obs * (1 - g.obs) / g.n)
    g["src"] = src; g["lambda"] = lam; g["disk1d"] = [poisson.cdf(f_, 2 * lam * d) if d > 0 else 1.0 for f_, d in zip(g.f, g.delta)]
    rows.append(g)
    for sig, gs in g.groupby("sigma"):
        fig, ax = plt.subplots(figsize=(3.4, 2.4))
        for f_, c in zip(range(4), plt.cm.viridis(np.linspace(0, 0.85, 4))):
            s = gs[(gs.f == f_) & (gs.delta > 0)].sort_values("delta")
            ax.plot(s.delta, s.pred, color=c, ls="--", lw=1); ax.errorbar(s.delta, s.obs, yerr=[s.obs - s.obs_lo, s.obs_hi - s.obs], color=c, marker="o", ms=2.5, lw=0, elinewidth=0.7, label=f"f={f_}")
            if not np.isnan(lam) and sig == -1: ax.plot(s.delta, s.disk1d, color=c, ls=":", lw=0.7)
        ax.set_xscale("log"); ax.set_xlabel("offset δ (m)"); ax.set_ylabel("P[evade] (count rule C_f)"); ax.set_ylim(-0.02, 1.02)
        ttl = f"{src}" + (f", shadowing σ={sig:g} dB" if sig >= 0 else ", simulator channel")
        ax.set_title(ttl + "\n dots: observed; dashed: T2 Poisson-binomial; dotted: 1-D disk", fontsize=6); ax.legend(fontsize=6, frameon=False)
        fig.tight_layout(); fig.savefig(f"{OUTD}/figures/fig_bound_{src}_s{sig:g}.pdf"); fig.savefig(f"{OUTD}/figures/fig_bound_{src}_s{sig:g}.png"); plt.close(fig)
if rows:
    BD = pd.concat(rows); BD.to_csv(f"{OUTD}/results/bound_vs_empirical.csv", index=False)
    mae = BD[BD.delta > 0].assign(ae=lambda d: (d.pred - d.obs).abs()).groupby(["src", "sigma", "f"]).ae.mean().reset_index()
    mae.to_csv(f"{OUTD}/results/bound_mae.csv", index=False)

# colluders / loss / overhead
C = load("*_colluders.csv")
if len(C):
    C["src"] = C.src.map(scen_of)
    Cg = C.groupby(["src", "mode", "f_trim", "colluders", "delta"]).agg(rate=("rate", "mean"), rate_sd=("rate", "std"), count_rule=("count_rule_rate", "mean"), seeds=("seed", "nunique")).reset_index()
    Cg.to_csv(f"{OUTD}/results/colluders.csv", index=False)
    for src, g in Cg.groupby("src"):
        fig, axs = plt.subplots(1, 2, figsize=(5.6, 2.3))
        for d in (50, 100):
            s = g[(g["mode"] == "evasion") & (g.delta == d)]
            axs[0].plot(s.f_trim, s.rate, marker="o", ms=3, label=f"RxW trimmed, δ={d}"); axs[0].plot(s.f_trim, s.count_rule, marker="s", ms=3, ls="--", label=f"count rule, δ={d}")
        axs[0].set_xlabel("tolerated colluders f"); axs[0].set_ylabel("evasion rate"); axs[0].legend(fontsize=5, frameon=False)
        for f_ in range(4):
            s = g[(g["mode"] == "framing") & (g.f_trim == f_)]
            axs[1].plot(s.colluders, s.rate, marker="o", ms=3, label=f"f={f_}")
        axs[1].set_xlabel("framing colluders c"); axs[1].set_ylabel("honest sender flagged"); axs[1].legend(fontsize=6, frameon=False)
        fig.suptitle(src, fontsize=7); fig.tight_layout(); fig.savefig(f"{OUTD}/figures/fig_colluder_{src}.pdf"); fig.savefig(f"{OUTD}/figures/fig_colluder_{src}.png"); plt.close(fig)
L = load("*_loss.csv")
if len(L):
    L["src"] = L.src.map(scen_of)
    Lg = L.groupby(["src", "rho", "delta"]).agg(tpr=("tpr", "mean"), tpr_sd=("tpr", "std"), fpr_test=("fpr_test", "mean"), seeds=("seed", "nunique")).reset_index()
    Lg.to_csv(f"{OUTD}/results/loss.csv", index=False)
    fig, ax = plt.subplots(figsize=(3.2, 2.3))
    for (src, d), g in Lg.groupby(["src", "delta"]):
        ax.errorbar(g.rho * 100, g.tpr, yerr=g.tpr_sd.fillna(0), marker="o", ms=3, capsize=2, label=f"{src} δ={d}")
    ax.set_xlabel("report loss (%)"); ax.set_ylabel("RxWitness TPR at 1% val-FPR"); ax.legend(fontsize=5, frameon=False); ax.set_ylim(-0.02, 1.02)
    fig.tight_layout(); fig.savefig(f"{OUTD}/figures/fig_loss.pdf"); fig.savefig(f"{OUTD}/figures/fig_loss.png"); plt.close(fig)
O = []
for f in glob.glob(f"{B}/runs/*/results/*_overhead.json"):
    d = json.load(open(f)); d["src"] = f.split("/runs/")[1].split("/")[0]; O.append(d)
if O:
    O = pd.DataFrame(O).drop_duplicates(subset=[c for c in pd.DataFrame(O).columns if c != "src"]); O.to_csv(f"{OUTD}/results/overhead.csv", index=False)
    fig, ax = plt.subplots(figsize=(3.2, 2.2)); x = np.arange(len(O))
    for i, (c, lab) in enumerate((("bloom_bytes_fp1pct_mean", "Bloom 1% (mean n)"), ("bloom_bytes_fp1pct_p95", "Bloom 1% (p95 n)"), ("hash32_bytes_p95", "32-bit hashes (p95 n)"))):
        ax.bar(x + (i - 1) * 0.27, O[c], width=0.27, label=lab)
    ax.set_xticks(x); ax.set_xticklabels(O.src, fontsize=6); ax.set_ylabel("bytes per 1-s beacon"); ax.legend(fontsize=5, frameon=False)
    fig.tight_layout(); fig.savefig(f"{OUTD}/figures/fig_overhead.pdf"); fig.savefig(f"{OUTD}/figures/fig_overhead.png"); plt.close(fig)
# inflation figure
if len(M) and len(I):
    rows = []
    for (src, fam, meth), g in I.groupby(["src", "family", "method"]):
        att = fam.split(":")[1]; lf = A[(A.scen == src) & (A.family == f"dataset:{att}") & (A.method == meth)]
        rows.append({"label": f"{src.replace('ng_', '')}\n{att[:12]}\n{meth}", "random": g.auroc.mean(), "lf": lf.auroc.values[0] if len(lf) else np.nan})
    R_ = pd.DataFrame(rows); R_.to_csv(f"{OUTD}/results/inflation.csv", index=False)
    fig, ax = plt.subplots(figsize=(max(3, 0.45 * len(R_)), 2.4)); x = np.arange(len(R_))
    ax.bar(x - 0.2, R_.random, 0.4, label="random split + count/ID features"); ax.bar(x + 0.2, R_.lf, 0.4, label="leakage-free")
    ax.set_xticks(x); ax.set_xticklabels(R_.label, fontsize=4); ax.set_ylabel("AUROC"); ax.set_ylim(0.4, 1.0); ax.legend(fontsize=5, frameon=False)
    fig.tight_layout(); fig.savefig(f"{OUTD}/figures/fig_inflation.pdf"); fig.savefig(f"{OUTD}/figures/fig_inflation.png"); plt.close(fig)
# A3: deployment-local calibration + fused headline
A3 = pd.concat([pd.read_csv(f).assign(src=scen_of(f.split("/runs/")[1].split("/")[0])) for f in glob.glob(f"{B}/runs/*/results/*_a3_main.csv")], ignore_index=True) if glob.glob(f"{B}/runs/*/results/*_a3_main.csv") else pd.DataFrame()
if len(A3):
    rows = []
    for k, g in A3.groupby(["src", "protocol", "family", "subset", "method"]):
        r = dict(zip(["scen", "protocol", "family", "subset", "method"], k)); r["seeds"] = g.seed.nunique()
        for m in ("auroc", "tpr", "fpr"):
            r[m] = g[m].mean(); cis = g[f"{m}_ci"].apply(lambda s: json.loads(s.replace("nan", "NaN")) if isinstance(s, str) else s)
            r[f"{m}_lo"] = min(c[0] for c in cis); r[f"{m}_hi"] = max(c[1] for c in cis)
        for c in ("pi3_precision", "pi10_precision", "pi30_precision"): r[c] = g[c].mean() if c in g else np.nan
        rows.append(r)
    S3 = pd.DataFrame(rows); S3.to_csv(f"{OUTD}/results/a3_summary.csv", index=False)
    md = ["\n### Table H: headline under deployment-local calibration (A3): RxWitness, sender-stream LightGBM, fused max-ECDF\n",
          "| scenario | protocol | family/subset | method | AUROC [95% CI] | TPR@1%FPR [95% CI] | test FPR [95% CI] | prec pi3 | prec pi10 | seeds |", "|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in S3.sort_values(["scen", "family", "subset", "protocol", "method"]).iterrows():
        md.append(f"| {r.scen} | {r.protocol} | {r.family} / {r.subset} | {r.method} | {ci_str(r.auroc, r.auroc_lo, r.auroc_hi)} | {ci_str(r.tpr, r.tpr_lo, r.tpr_hi)} | {ci_str(r.fpr, r.fpr_lo, r.fpr_hi)} | {r.pi3_precision:.3f} | {r.pi10_precision:.3f} | {r.seeds} |")
    open(f"{OUTD}/results/tables_a3.md", "w").write("\n".join(md))
print("analysis done", flush=True)
