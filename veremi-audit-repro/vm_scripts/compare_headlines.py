"""Compare headline numbers: shipped CSVs (git HEAD) vs our regenerated CSVs (working tree).
Run from veremi-audit/ on the VM after run_pipeline.sh. Writes ../results/headline_comparison.csv"""
import io, subprocess, sys
import pandas as pd
def shipped(rel):
    return pd.read_csv(io.StringIO(subprocess.check_output(["git", "show", "HEAD:" + rel], text=True)))
def ours(rel):
    return pd.read_csv(rel)
rows = []
def add(claim, metric, a, b):
    rows.append({"claim": claim, "metric": metric, "paper_shipped": a, "reproduced": b,
                 "abs_diff": (None if a is None or b is None else round(abs(a - b), 4))})
P = "workspace/sybilbench/"; V = "workspace/verify/"
# 1. cascade
for src, f in (("shipped", shipped), ("ours", ours)):
    pass
cs, co = shipped(P + "exp9_cascade.csv"), ours(P + "exp9_cascade.csv")
for d in (cs, co): d["key"] = d.archive + "|" + d.stage
m = cs.merge(co, on="key", suffixes=("_s", "_o"))
for _, r in m.iterrows():
    add("C1 cascade", f"AUC {r.key}", r.auc_s if pd.notna(r.auc_s) else None, r.auc_o if pd.notna(r.auc_o) else None)
    add("C1 cascade", f"AUC_sd {r.key}", r.auc_sd_over_seeds_s if pd.notna(r.auc_sd_over_seeds_s) else None,
        r.auc_sd_over_seeds_o if pd.notna(r.auc_sd_over_seeds_o) else None)
# 2. raw message count scalar
ss, so = shipped(P + "exp1b_rate_baseline_v2.csv"), ours(P + "exp1b_rate_baseline_v2.csv")
m = ss.merge(so, on="archive", suffixes=("_s", "_o"))
for _, r in m.iterrows():
    add("C2 msgcount", f"AUC_msgcount {r.archive}", r.AUC_msgcount_alone_s, r.AUC_msgcount_alone_o)
    add("C2 interval", f"AUC_interval {r.archive}", r.AUC_interval_alone_s, r.AUC_interval_alone_o)
add("C2 msgcount", "n archives AUC>0.99", float((ss.AUC_msgcount_alone > 0.99).sum()), float((so.AUC_msgcount_alone > 0.99).sum()))
# 3. pseudonym encoding + decode
es, eo = shipped(V + "v3b_pseudomap.csv"), ours(V + "v3b_pseudomap.csv")
m = es.merge(eo, on="archive", suffixes=("_s", "_o"))
for _, r in m.iterrows():
    add("C3 encoding", f"encoding_pct_pairs {r.archive}", r.encoding_pct_pairs_s, r.encoding_pct_pairs_o)
add("C3 encoding", "min encoding_pct_pairs", es.encoding_pct_pairs.min(), eo.encoding_pct_pairs.min())
add("C3 encoding", "max encoding_pct_pairs", es.encoding_pct_pairs.max(), eo.encoding_pct_pairs.max())
ds, do = shipped(P + "exp13_pseudonym_decode.csv"), ours(P + "exp13_pseudonym_decode.csv")
m = ds.merge(do, on="archive", suffixes=("_s", "_o"))
for _, r in m.iterrows():
    add("C3 decode", f"decode_accuracy {r.archive}", r.decode_accuracy_s, r.decode_accuracy_o)
add("C3 decode", "mean decode_accuracy", round(ds.decode_accuracy.mean(), 4), round(do.decode_accuracy.mean(), 4))
add("C3 decode", "mean decode_accuracy_shuffled", round(ds.decode_accuracy_shuffled.mean(), 4), round(do.decode_accuracy_shuffled.mean(), 4))
# census prevalence
ns, no = shipped(V + "v3c_identity_census.csv"), ours(V + "v3c_identity_census.csv")
m = ns.merge(no, on="archive", suffixes=("_s", "_o"))
for _, r in m.iterrows():
    add("C4 prevalence", f"prevalence_vehicles_pct {r.archive}", r.prevalence_vehicles_pct_s, r.prevalence_vehicles_pct_o)
# exp14
try:
    xs, xo = shipped(P + "exp14_single_factor.csv"), ours(P + "exp14_single_factor.csv")
    for d in (xs, xo): d["key"] = d.archive + "|" + d.factor
    m = xs.merge(xo, on="key", suffixes=("_s", "_o"))
    for _, r in m.iterrows():
        if "delta_s" in r and pd.notna(r.delta_s):
            add("C5 single-factor", f"delta {r.key}", r.delta_s, r.delta_o)
except Exception as e:
    print("exp14 compare skipped:", e)
out = pd.DataFrame(rows)
out.to_csv(sys.argv[1] if len(sys.argv) > 1 else "../results/headline_comparison.csv", index=False)
pd.set_option("display.width", 200); pd.set_option("display.max_rows", 500)
print(out.to_string(index=False))
print("max abs diff:", out.abs_diff.max(), " rows with diff>0.005:", int((out.abs_diff > 0.005).sum()))
