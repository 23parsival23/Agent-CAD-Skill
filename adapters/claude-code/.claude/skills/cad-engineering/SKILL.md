---
name: cad-engineering
description: >-
  Orchestrates end-to-end mechanical CAD design following VDI 2221:2019,
  VDI/VDE 2206:2021, configurable autonomy profiles, mandatory post-design
  Measure-then-Claim verification, and release-review packaging. Use when a user
  asks to design, revise, review, or prepare a complete part or assembly across
  requirements, calculation, CAD modeling, DFM, and export. Do not load for a
  single narrow calculation or PDM/PLM numbering tasks.
---

# CAD Engineering Orchestrator

*Suite: v0.4.4 · Last updated: 2027-01-02*

Token rule: **read ONLY the single reference or script output needed right now.** Never preload all references or norm tables into context.

## Core Rules

1. **No Spec, No Sketch:** Capture loads, environment, material constraints, process, quantity, units (`mm`, `Z-up`), and mating interfaces in `design-brief.yaml` before modeling.
2. **Calculate Before Extrude:** Run deterministic scripts for load-bearing sizing and store results in `parameters.json` before invoking CAD features.
3. **Engineering Object Names Only:** Use plain object terms (`bracket`, `angle`, `plate`, `housing`, `flange`, `shaft`, `spacer`). Keep PDM/PLM numbering out of this workflow.
4. **Configurable Autonomy (`cad-profile.yaml`):** Default `autonomy_profile: balanced`, `depth_profile: standard`. Read [autonomy-profiles.md](./references/autonomy-profiles.md) only when resolving an approval gate or breaker.
5. **Mandatory End-of-Design Verification (*Measure-then-Claim*):** ALWAYS execute Gate 4 verification before claiming completion — even in `autonomous` mode. Never report done with an open `FAIL` or unmeasured claim.
6. **Work vs. Release:** Iterate freely inside `work/`. Require explicit user sign-off before overwriting `release/`.
7. **Anti-Hallucination:** Tag missing catalog/standard dimensions as `UNVERIFIED`. Never invent DIN/ISO values.

## Gate Workflow (VDI 2221 / 2206)

1. **Gate 0 — Clarify:** Create/read `design-brief.yaml` and `CAD_STATE.md`. Run MCP capability discovery once. Ask targeted questions in `balanced`/`strict`; log conservative `ASSUMPTION` entries in `autonomous`.
2. **Gate 1 — Concept:** Separate demands (`F`) from wishes (`W`). Compare 2–3 concepts (VDI 2225) and screen critical risks (`DFMEA`, AP High at S=9–10).
3. **Gate 2 — Analytical Sizing:** Route to `cad-materials-mechanics` (and `cad-cfd-thermal` if heat/fluid matters). Lock `parameters.json`.
4. **Gate 3 — Parametric CAD & DFM:** Route to `cad-parametric-rms` for RMS modeling and `cad-dfx-manufacturing` for process checks.
5. **Gate 4 — Mandatory Verification & Release Package:** Always run geometry/mesh verification (`verify_brep_ocp.py` / `check_mesh.py`), brief-vs-measured table, multi-view + section inspection, tolerance/GPS check (`cad-drawing-gps`), and write `verification-report.md` + `release-review-package.md`. Run `export_manifest.py` for deliverables.

## On-Demand Lookup (Open ONE File Only When Needed)

| Trigger | Read |
| :--- | :--- |
| Gate artifacts, VDI 2221/2206 tailoring, SGE variation types | [vdi2221-gate-workflow.md](./references/vdi2221-gate-workflow.md) |
| Function structure, morphology, TRIZ, bionics, DFMEA (AP), VDI 2225 | [innovation-risk-methods.md](./references/innovation-risk-methods.md) |
| Autonomy modes (`autonomous`/`balanced`/`strict`), `depth_profile`, breakers, `CAD_STATE.md` | [autonomy-profiles.md](./references/autonomy-profiles.md) |
| Final Measure-then-Claim check, multi-view/section checklist, release package | [verification-visual.md](./references/verification-visual.md) |

## Companion Skills (Activate Directly Only If Needed)

- Materials, FKM, buckling, VDI 2230, machine elements → `cad-materials-mechanics`
- RMS CAD modeling, TNP hygiene, SolidCraft/MCP, motors/drag chains/axes/frames → `cad-parametric-rms`
- ISO-GPS (2026), fits, tolerance stack-ups, drawings → `cad-drawing-gps`
- FEM meshing/CalculiX/convergence/singularities → `cad-simulation-fem`
- Thermal sizing, ISO 13732-1, manifolds, cooling, OpenFOAM → `cad-cfd-thermal`
- Manufacturing DFM (cutting/EDM/AM/sheet/cast/weld/surface), DfA, ESPR, cost → `cad-dfx-manufacturing`
- Engineering BOM, make-vs-buy, cost-driver & sourcing risk analysis → `cad-engineering-bom`
- Industrial/product design review, CMF, 17 style presets, part consolidation → `cad-product-design`

> **Independent Audit:** Do **not** invoke `cad-engineering-audit` as part of the `cad-engineering` build flow — it sits at the same top level as a separate read-only Audit Orchestrator (`/cad-engineering-audit`).

## Scripts (Emit Compact JSON)

- `python3 core/scripts/release/lookup_preset.py --help` — query a single preset without loading full YAML trees.
- `python3 core/scripts/verify/check_mesh.py <file.stl>` — fallback mesh oracle when B-Rep/OCP is absent.
- `python3 core/scripts/release/export_manifest.py --dir <release_dir> --revision <rev>` — generate SHA-256 manifest.

## Validity Bounds

This skill enforces engineering discipline within stated standard limits. It never replaces certified engineering sign-off, CE/Machinery Regulation conformity assessment, or physical testing of safety-critical parts.
