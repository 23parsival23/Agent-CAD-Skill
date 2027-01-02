---
name: cad-materials-mechanics
description: >-
  Performs DIN EN material selection (Ashby indices, temperature, corrosion,
  tribology), FKM/buckling strength checks, VDI 2230 bolted-joint sizing, and
  sizing/design checks for shafts, bearings, power transmission, seals, springs,
  and linear axes. Use for structural sizing, material choice, fastener checks,
  or machine-element design.
---

# Materials, Mechanics & Machine Elements

*Suite: v0.4.1 · Last updated: 2026-12-27*

Token rule: **open ONLY the single reference matching the element under design.** Query `core/data/*.json` via CLI scripts — never read entire norm tables into context.

## Workflow

1. **Free-Body Diagram First:** Define load cases (nominal, operating factor `K_A`, peak/static, cyclic `R`-ratio), support degrees of freedom, and operating temperature `T`.
2. **Material Check:** Verify current DIN EN designation (not obsolete St37/GG25), size effect `d_eff`, `E(T)`/`R_p0.2(T)`, thermal mismatch `Δα`, galvanic corrosion, and tribology if moving.
3. **Deterministic Calculation:** Run the matching script in `core/scripts/calc/`. Record script version, standard edition, and utilization `≤ 1.0`. If a tool reports `NOT_INSTALLED` or a norm row is `UNVERIFIED_PLACEHOLDER`, flag it explicitly instead of guessing.
4. **Update Parameters:** Write locked values (bolt size, bearing bore, wall thickness, groove depth) to `parameters.json` before CAD modeling.
5. **Limits Check:** FKM excludes buckling/stability — run stability checks separately for slender/thin-walled compression parts.

## On-Demand Lookup (Open ONE File Only When Needed)

| Trigger | Read |
| :--- | :--- |
| DIN EN materials, Ashby indices, `d_eff`, corrosion (ISO 12944), plastics, composites (VDI 2014), tribology (GfT 7) | [materials-selection-din.md](./references/materials-selection-din.md) |
| FKM 7th ed. (static/fatigue), FKM Nonlinear (`pyLife`), Euler/Tetmajer buckling & plate stability | [strength-fkm-buckling.md](./references/strength-fkm-buckling.md) |
| VDI 2230 Part 1 (R0–R13), bolt groups (Part 2), tightening/surface pressure `p_G` | [fasteners-vdi2230.md](./references/fasteners-vdi2230.md) |
| Gears (ISO 6336), timing/V-belts, chains, lead/ball screws, couplings | [design-power-transmission.md](./references/design-power-transmission.md) |
| O-ring grooves (ISO 3601), flat/form gaskets, shaft seals (DIN 3760 / ISO 6194-1), IP54–IP68 | [design-seals-gaskets.md](./references/design-seals-gaskets.md) |
| Helical/disc springs (EN 13906), retaining rings (DIN 471/472), snap fits, living hinges, flexures | [design-springs-flexures.md](./references/design-springs-flexures.md) |
| Fixed/floating bearings (ISO 281), shafts (DIN 743), shaft-hub (DIN 6885/7190/5480), linear guides, end stops, bellows | [design-linear-axes-guides.md](./references/design-linear-axes-guides.md) |

## Scripts

- `python3 core/scripts/calc/lookup_standard.py --dataset <name> --key <key>` — targeted lookup in `core/data/*.json`.
- `python3 core/scripts/calc/vdi2230_bolt.py --help` — VDI 2230 interface (check status tag in JSON output).
- `python3 core/scripts/calc/fkm_linear.py --help` — FKM 7th ed. interface (check status tag in JSON output).
- `python3 core/scripts/calc/iso281_bearing.py --help` — ISO 281 bearing life interface.
- `python3 core/scripts/calc/ashby_select.py --help` — material index & thermal mismatch helper.

## Validity Bounds

Always record the applied standard edition (e.g., FKM 7th ed. 2020, VDI 2230-1:2015, DIN 743-3:2024-07). Catalog dimensions (bearing shoulders, belt profiles, rail blocks) require verified datasheet/STEP input or an explicit `UNVERIFIED` marker.
