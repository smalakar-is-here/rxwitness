# PREREG A14/A15 on VeReMi NextGen official attacks. Runs after run_ng_data.py (RXW_ATTACKS="") and a14_core.py.
# Frozen seed-0 constant-offset configs come from RXW_CFG_RXW / RXW_CFG_LGB (JSON), as used by A3.
CFG_RXW = json.loads(os.environ["RXW_CFG_RXW"]); CFG_LGB = json.loads(os.environ["RXW_CFG_LGB"]); log("A14 cfgs", CFG_RXW, CFG_LGB)
for att in [a for a in os.environ.get("RXW_A14_ATTACKS", "constantPositionOffset,randomPositionOffset,positionMirroring,suddenStop,constantSpeedOffset").split(",") if a]:
    Ra = parse_ng(dl(19665762, f"InTAS_{SCEN}_{att}.zip"), MAXF); Ta = build_transmissions(Ra); del Ra
    Ta = key.merge(Ta.drop(columns=["sender"]), on=["folder", "mid"], how="left")
    Ta = Ta.fillna({"y": 0}); Ta["y"] = Ta.y.astype(int)
    for c in ("px", "py", "spd", "acl", "hed", "alias", "sendTime"): Ta[c] = Ta[c].fillna(T0[c])
    Ta["sender"] = T0.sender.values
    for seed in SEEDS: a14_cell(f"dataset:{att}", Ta, W0, seed, {"all": np.ones(len(Ta), bool)}, TESTMASK, CFG_RXW, CFG_LGB, Wmax)
    del Ta
log("A14 DONE")
