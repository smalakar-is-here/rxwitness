# PREREG A14/A15 on VeReMi Extension (1416 archives). Runs after ext_defs.py and a14_core.py. Frozen A7 configs.
_TUNED = json.load(open(os.environ["RXW_EXT_TUNED"])) if os.environ.get("RXW_EXT_TUNED") else json.loads(os.environ["RXW_EXT_TUNED_JSON"])
WMAX_ORIG = 582.1419064283143  # results/raw/ext/ext_data.json, as in A7
for arch in [a for a in os.environ.get("RXW_EXT_ATT", "ConstPosOffset_1416").split(",") if a]:
    R, S, T = ext_load(arch)
    T, W = witness_pairs(T, S, R, radius=WMAX_ORIG + 50.0); del R, S
    log(arch, "transmissions", len(T), "witness rows", len(W))
    c = _TUNED[f"dataset:{arch}"]; tm = ext_testmask(T)
    for seed in SEEDS: a14_cell(f"dataset:{arch}", T, W, seed, {"all": np.ones(len(T), bool)}, tm, c["rxw"], c["lgbm"], WMAX_ORIG, val_frac=0.15 / 0.85)
    del T, W
log("A14 DONE")
