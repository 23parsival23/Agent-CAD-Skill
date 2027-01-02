---
name: cad-dfx-manufacturing
description: >-
  Audits designs for manufacturing processes (detailed defined/undefined
  cutting, EDM, detailed polymer & metal AM, sheet metal/2D cutting, casting,
  injection molding, welding/joining, surface/heat treatment, hybrid process
  chains, wood/ECAD), plus DfA/serviceability, ESPR/DPP sustainability, and
  qualitative cost scoring. Use for any DFM, process-selection, or
  post-processing review.
---

# DfX & Manufacturing Process Engineering

*Suite: v0.4.1 · Last updated: 2027-01-02*

Token rule: **open ONLY the DFM reference(s) matching the selected process(es).** Never load unrelated process docs. Query `core/presets/manufacturing/*.yaml` via `lookup_preset.py`.

## Workflow

1. **Confirm Process & Quantity:** Pull process(es), material, batch size, and target tolerances from `design-brief.yaml` / `cad-profile.yaml`.
2. **Check Single-Process DFM:** Load the exact `dfm-*.md` below and compare geometry against preset starting values.
3. **Check Multi-Step Process Chains:** If a part uses ≥ 2 stages (e.g., *LPBF → stress relief → CNC → harden → grind/EDM → hone*), open `process-chains.md` to define machining allowances, datum continuity, and coating build-up offsets.
4. **Qualitative Cost & DfA Check:** Flag cost cliffs (unnecessary tight tolerances, extra setups, slides, custom fasteners) and serviceability/tool clearance.
5. **Output Compact DFM Traffic Light:** Emit `GREEN` / `AMBER` / `RED` findings with concrete geometry fixes and `TYPICAL_STARTING_VALUE` disclaimers.

## On-Demand Lookup (Open ONLY Relevant Process File)

| Process / Topic | Read |
| :--- | :--- |
| **Defined cutting** (milling 2.5D/3/5-axis, turning, drilling, threading, broaching, DIN 509/76) | [dfm-machining-defined.md](./references/dfm-machining-defined.md) |
| **Undefined cutting** (grinding, honing, lapping, superfinishing, tumbling, blasting) | [dfm-machining-undefined.md](./references/dfm-machining-undefined.md) |
| **EDM / Erodieren** (wire EDM, die-sinking EDM, hole drilling, recast layer, VDI 3400) | [dfm-edm.md](./references/dfm-edm.md) |
| **Additive: Polymer** (FDM/FFF, SLA/MSLA/DLP, SLS, MJF, PolyJet) | [dfm-additive-polymer.md](./references/dfm-additive-polymer.md) |
| **Additive: Metal** (LPBF/SLM/DMLS, EBM, DED/WAAM, metal binder jetting, hybrid finishing) | [dfm-additive-metal.md](./references/dfm-additive-metal.md) |
| **Sheet metal & 2D cutting** (bending, K-factor, reliefs, laser/waterjet/plasma, DXF layers) | [dfm-sheetmetal-cutting.md](./references/dfm-sheetmetal-cutting.md) |
| **Casting** (sand, gravity, die, investment; Heuvers, Chvorinov, ISO 8062-3, VDG P 690) | [dfm-casting.md](./references/dfm-casting.md) |
| **Injection molding** (ISO 20457 / DIN 16742, wall uniformity, ribs, bosses, draft, cost) | [dfm-injection-molding.md](./references/dfm-injection-molding.md) |
| **Welding & joining** (ISO 5817:2023, ISO 10042, ISO 13920, ISO 2553, brazing, adhesives, fasteners) | [dfm-welding-joining.md](./references/dfm-welding-joining.md) |
| **Surface & heat treatment** (anodizing, hardening, nitriding, plating, powder coat, masking, allowances) | [dfm-surface-heat-treatment.md](./references/dfm-surface-heat-treatment.md) |
| **Hybrid process chains** (stage sequence, allowances, datum continuity, heat/coat order) | [process-chains.md](./references/process-chains.md) |
| **2.5D wood/sheet goods & ECAD↔MCAD** (dogbones, real thickness, KiCad STEP, keep-outs) | [dfm-wood-ecad.md](./references/dfm-wood-ecad.md) |
| **DfA, maintenance (DIN 31051), VDI 2243, ESPR/DPP, value analysis & cost scoring** | [dfa-maintenance-espr-cost.md](./references/dfa-maintenance-espr-cost.md) |

## Scripts

- `python3 core/scripts/release/lookup_preset.py --category manufacturing --name <preset>` — query preset starting values.
- `python3 core/scripts/verify/check_dfm_brep.py --help` — B-Rep DFM scanner interface (reports `NOT_INSTALLED` cleanly if OCP absent).
- `python3 core/scripts/release/dpp_manifest.py --help` — ESPR/AAS metadata manifest generator.

## Validity Bounds

Preset limits are **typical engineering starting values**, not supplier guarantees. Confirm critical tolerances, allowances, and surface classes with the chosen shop before series release.
