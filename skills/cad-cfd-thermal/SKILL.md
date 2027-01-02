---
name: cad-cfd-thermal
description: >-
  Guides 1D thermal and fluid sizing (VDI Heat Atlas principles, CoolProp,
  convection/radiation, pressure drop, NPSH cavitation, ISO 13732-1 touch
  temperature), cooling plates/airflow design, hydraulic/pneumatic manifolds,
  and OpenFOAM/foamlib CFD workflows. Use for heat transfer, enclosures, cooling,
  vacuum, or flow-channel design.
---

# Thermal Management, Fluid Design & CFD

*Suite: v0.4.2 · Last updated: 2026-12-27*

Token rule: **open ONLY the single reference needed for the active thermal/fluid problem.** Run 1D checks before touching 3D CFD.

## Workflow

1. **1D Energy & Flow Budget First:** Quantify heat loads `Q` (W), fluid/ambient temperature `T`, mass flow/velocity, allowable surface temp, and pressure drop. Never use room-temperature fluid properties at elevated `T` or pressure.
2. **Radiation & Touch-Safety Check:** Include thermal radiation (often `> 50%` of free convection on painted metals!). Check touchable surfaces against `DIN EN ISO 13732-1` (typically ≤ 60–65 °C for brief accidental metal contact; otherwise guard or apply warning sign `W017`).
3. **Thermal Expansion Check:** Verify bearing fits and long frames for `Δα·L·ΔT` — add floating supports/slots where needed.
4. **3D CFD Only When Needed:** Build OpenFOAM cases dependency-aware (`mesh → checkMesh → BCs → solve → residual/mass-balance`). Verify `non-orthogonality < 70°`, `skewness < 4`, appropriate `y+` (`30–300` wall functions or `≈ 1` resolved), and mass balance `< 0.1%`.

## On-Demand Lookup (Open ONE File Only When Needed)

| Trigger | Read |
| :--- | :--- |
| VDI Heat Atlas correlations, free/forced convection, radiation, fin efficiency, `ISO 13732-1` | [thermal-analytic-vdi.md](./references/thermal-analytic-vdi.md) |
| Diffusers, bends (`R/D ≥ 1.5`), pressure drop, cavitation (`NPSH_A > NPSH_R + 0.5 m`) | [fluid-design-rules.md](./references/fluid-design-rules.md) |
| Hydraulic/pneumatic manifolds, cross-drillings, plugs, ports (ISO 228/6149/NPT), vacuum venting | [design-fluid-manifolds.md](./references/design-fluid-manifolds.md) |
| Air cooling, filters, fan clearance, short-circuit prevention, liquid cold plates, leak protection | [design-thermal-cooling.md](./references/design-thermal-cooling.md) |
| OpenFOAM / `foamlib` dependency-aware automation, `checkMesh`, `y+`, `preCICE` CHT/FSI | [openfoam-automation.md](./references/openfoam-automation.md) |

## Scripts

- `python3 core/scripts/calc/thermo_fluids.py --help` — 1D thermal/fluid interface (uses `CoolProp`/`fluids`/`ht` if installed; stdlib radiation & conduction helpers available).
- `python3 core/scripts/sim/openfoam_case.py --help` — wrapper (reports `NOT_INSTALLED` cleanly if `foamlib`/OpenFOAM absent).

## Validity Bounds

Always verify correlation validity ranges (`Re`, `Ra`, `Pr`, `L/D`). Unconfirmed pressure-vessel or hazardous-media designs require certified specialist review.
