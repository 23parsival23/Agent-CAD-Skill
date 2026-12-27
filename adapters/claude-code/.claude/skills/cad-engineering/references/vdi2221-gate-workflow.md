# VDI 2221 / VDI-VDE 2206 Gate Workflow

Tailor process depth to context factors (VDI 2221:2019 Part 2): new design vs. adaptation, batch size, safety criticality, and interdisciplinary scope (VDI/VDE 2206:2021 V-model for mechanics + electronics + software).

## SGE Variation Classification

- **Carryover variation (ÜV):** Reuse proven reference part/interface; lowest risk.
- **Embodiment variation (AV):** Keep working principle, adjust dimensions/material/process; verify scaled loads and tolerances.
- **Principle variation (PV):** New working principle; requires full Gate 1 comparison + DFMEA before CAD.

## Gate Artifacts & Hard Circuit Breakers

| Gate | Required Artifacts | Hard Circuit Breaker |
| :--- | :--- | :--- |
| **0 — Clarify** | `design-brief.yaml`, `cad-profile.yaml`, `CAD_STATE.md` | Missing load/interface data in `balanced`/`strict`; physically contradictory demands |
| **1 — Concept** | Function structure, 2–3 concept comparison (VDI 2225), short DFMEA (AIAG-VDA) | Unmitigated DFMEA AP **High** at Severity `S = 9–10` |
| **2 — Analytical Sizing** | Material card, calculation JSON (`FKM`/`VDI 2230`/`ISO 281`/thermal), `parameters.json` | Utilization `> 1.0`, `p_G` exceeded, thermal fit loss, script error |
| **3 — Parametric CAD & DFM** | RMS model, B-Rep/mesh check, `±10%` rebuild check, DFM traffic light, multi-view renders | Invalid solid, unrecovered feature error, fillet acting as parent, `RED` DFM violation |
| **4 — Mandatory Verification & Release** | `verification-report.md`, brief-vs-measured table, GPS check, `release-review-package.md`, SHA-256 manifest | Missing end-of-design check, open `FAIL`, FEM-vs-hand-calc `> 25%` unexplained, missing datums |

## `CAD_STATE.md` Discipline

Maintain a compact state log (`≤ 60 lines`) inside the target CAD project directory: active parameters, last valid checkpoint/revision, `ASSUMPTION` list, `UNVERIFIED` dimensions, open `FAIL`/`AMBER` items, and next step. Update after each gate so long sessions resume cleanly after context compaction.
