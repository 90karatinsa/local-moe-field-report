# The nine agentic tasks

Each file is the prompt the agent received, verbatim. The agent gets a shell and a fresh directory; it runs until it stops or 1800 s pass. Scoring is 0-1.0 by an automated checker plus a reviewing model - see [../scripts/PROTOCOL.md](../scripts/PROTOCOL.md).

| File | What it asks for |
|---|---|
| [k1_debug.md](k1_debug.md) | warehouse-billing bug |
| [k2_ozellik.md](k2_ozellik.md) | partial refunds in an order ledger |
| [k3_cikar.md](k3_cikar.md) | remove a legacy pager channel from a notification tool |
| [k4_algo.md](k4_algo.md) | instant reservations along a maintenance corridor |
| [p1_pcb.md](p1_pcb.md) | repair a four-connector control board |
| [p2_devre.md](p2_devre.md) | USB-C powered 3.3 V clock generator |
| [d1_parca.md](d1_parca.md) | ribbed wall bracket (OpenSCAD) |
| [d2_duzelt.md](d2_duzelt.md) | parametric box + screw joint (OpenSCAD) |
| [d3_egpu.md](d3_egpu.md) | single-piece card tray for a PSU-top eGPU stand (OpenSCAD) |

Notes: these are small, self-contained jobs with checkable artifacts, not SWE-bench issues. Some are synthetic (the CAD and electronics ones), some are simplified versions of real work. They are published so the scores can mean something; the checker code is not included.
