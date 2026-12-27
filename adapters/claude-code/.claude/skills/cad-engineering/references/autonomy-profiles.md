# Autonomy Profiles, Depth Profiles & Circuit Breakers

Both profiles are user-selectable via `cad-profile.yaml` or directly in the prompt. Goal: **maximize autonomous engineering execution so the human engineer primarily reviews and releases.**

## Autonomy Profiles (`autonomy_profile`)

| Profile | Gate 0–1 (Clarify/Concept) | Gate 2–3 (Calc/CAD/DFM) | Gate 4 (Final Verify & Release) | Destructive / `release/` Writes |
| :--- | :--- | :--- | :--- | :--- |
| **`autonomous`** | Fill non-critical gaps with conservative logged `ASSUMPTION` tags | Execute end-to-end, auto-iterate failures inside `work/` | **Mandatory** final verification runs automatically; packages `release-review-package.md` | **Ask before** deleting sources or overwriting approved `release/` |
| **`balanced`** *(default)* | Brief targeted questions only for critical missing inputs (skipped if brief is complete) | Run autonomously end-to-end inside `work/` with self-correction | **Mandatory** final verification + review package; wait for user sign-off to promote `work/` → `release/` | **Ask before** destructive ops or `release/` overwrite |
| **`strict`** | Explicit approval required after Gate 0 and Gate 1 | Pause for approval before CAD writes and exports | Explicit approval before every release artifact write | **Ask per action** |

## Depth Profiles (`depth_profile`)

- **`standard` *(default)*:** Analytical hand-calc checks, 1D tolerance stack-up, ISO-GPS core + 2D checklist, DFM traffic light, VDI 2221-light, surface/heat-treat allowances, Design ADRs, CTQ list, changelog.
- **`extended` *(on demand)*:** Full FEM/CFD pipeline (`Gmsh`/`CalculiX`/`OpenFOAM`), strict `ISO 21920`/`ISO 2553`/CTQ-SPC drawing tags, part-family config tables, corrosion/media/service-life classes (`ISO 12944`/`ISO 9227`), CE/Machinery Regulation checklist, full DFMEA, `EN 10204 3.1` material-cert notes, parametric cost estimates (when user provides cost rates).

## Circuit Breakers (Prevent Runaway Loops)

- **Same-Error Cap:** Stop after **2–3 consecutive identical failures** on the same feature/command/script. Roll back to last valid checkpoint (`work/checkpoints/` or `batch` rollback) and report root cause + 2 concrete options.
- **Physical Contradiction:** Stop immediately when physics/process conflict (e.g., `±0.02 mm` on raw sand casting, thermal fit loss, utilization `> 1.0` with no headroom).
- **Mandatory End Check:** Even in `autonomous`, **never** bypass Gate 4 verification.
