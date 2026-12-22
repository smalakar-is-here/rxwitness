# CupCarbon prototype: cooperative position verification (Topic 1 / Part A)

Purpose: a visual proof of concept and figures for the papers. The main quantitative results
come from Veins/F2MD; these CupCarbon runs are illustrative.

Status: the scripts are tested in CupCarbon 8.3, and all scenarios were run and snapshotted.
See `SIM_REPORT.md` for what was built, what the runs show, how to reproduce them and the figure captions.

## Layout
- `scripts/honest.csc`, `scripts/attacker.csc`: the tested SenScript sources (v1). Earlier drafts are in `scripts/draft_v0/`.
- `tools/`: `CCDriver.java` (headless control of a CupCarbon instance through a local socket),
  `cc.py`, `driver.py`, `gen_project.py`, `build_scenarios.py`, `run_scenario.py`,
  `make_figures.py`, `sweep.py`, `analyze.py`
- `sim/`: the generated CupCarbon projects. Open any `*.cup` in CupCarbon (Project > Open Project).
- `snapshots/`: the PNG figures. `results/`: printfile logs, console dumps and `detection_sweep.csv`.

## Quick manual run (GUI)
1. Start CupCarbon (`03_CupCarbon\app\cupcarbon_windows\cupcarbon_win.bat`).
2. Project > Open Project and select `sim\A_static_const\A_static_const.cup`.
3. Click Run Simulation. The attacker S13 shows a blue LED. Neighbours that detect it turn red,
   and the links to the attacker are highlighted. Nodes that confirm the attacker only through
   their neighbours' accusations turn orange.

LED colours in 8.3: 1 = yellow-green, 2 = red, 3 = blue, 4 = green, 5 = orange.
