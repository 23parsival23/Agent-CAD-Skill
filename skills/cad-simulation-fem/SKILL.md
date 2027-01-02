---
name: cad-simulation-fem
description: >-
  Guides structural FEA/FEM workflows: defeaturing, quadratic meshing (Gmsh),
  realistic boundary conditions and contacts (CalculiX), mesh convergence,
  singularity diagnosis, hand-calc reconciliation, and fatigue mapping (pyLife).
  Use when verifying stresses, deflections, modes, or contact behavior via FEM.
  Prefer extended depth_profile or explicit user request.
---

# Structural Simulation (FEM / FEA)

*Suite: v0.4.4 · Last updated: 2027-01-02*

Token rule: **open ONLY the single reference needed for the current step.** Never dump solver logs or mesh files into context — parse compact JSON summaries.

## Mandatory 6-Step Workflow

1. **Hand Calculation First:** Do NOT mesh before an analytical estimate (nominal stress/deflection) exists from `cad-materials-mechanics`.
2. **Defeature Wisely:** Suppress non-structural engraving, cosmetic chamfers `< 1 mm`, and tiny non-load fillets. Keep all load-path and notch radii exact.
3. **Quadratic Meshing (`Gmsh`):** Use second-order elements (`C3D10` or `C3D20R` — never linear `C3D4` for bending/stress). Target ≥ 2–3 elements through load-bearing walls and ≥ 6 elements along a 90° notch arc. Pass inverted-element gate.
4. **Realistic BCs & Contacts:** Avoid over-constraining whole faces rigidly. Use bearing cosine distributions, distributing couplings, `*PRE-TENSION SECTION` for bolts, and frictional contacts where mating parts bear.
5. **Solve & Check Convergence/Singularities:** Run at least 2 mesh densities (1.5–2.0× refinement at hotspots). If peak stress diverges at a sharp edge while stress 1–2 mm away stabilizes `< 5%`, classify as a **numerical singularity** — never blindly report part failure or ignore a real notch.
6. **Reconcile & Evaluate:** Reaction-force balance error `< 0.5%`. Escalate if FEM vs. hand calc differs `> 25%` without documented 3D stiffening cause. Feed verified notch stresses/gradients to FKM / `pyLife`.

## On-Demand Lookup (Open ONE File Only When Needed)

| Trigger | Read |
| :--- | :--- |
| Defeaturing rules, Gmsh meshing quality, contacts, bolt pretension | [fem-preprocessing-meshing.md](./references/fem-preprocessing-meshing.md) |
| Convergence gate (`< 5%`), singularity triage, reaction equilibrium, hand-calc comparison | [fem-validation-singularities.md](./references/fem-validation-singularities.md) |
| CalculiX 2.24, Code_Aster, Elmer FEM, FEniCSx, Bosch pyLife fatigue mapping | [solver-backends-fem.md](./references/solver-backends-fem.md) |
| 3D-printed/polymer FEM: anisotropy (`σ_z`/`σ_1`/Tsai-Wu/`ε_1`), creep `E_c`, fatigue, plastic bolts | [fem-polymer-additive.md](./references/fem-polymer-additive.md) |
| Dynamic FEM: modal, pre-stressed, FRF/PSD, implicit/explicit CFL trap, real polymer damping `ζ` | [fem-dynamics-vibration.md](./references/fem-dynamics-vibration.md) |
| Post-processing plots, von Mises vs. principal, 4 golden plot rules, 7-section report | [fem-postprocessing-report.md](./references/fem-postprocessing-report.md) |

## Scripts

- `python3 core/scripts/sim/gmsh_mesh.py --help` — wrapper (reports `NOT_INSTALLED` cleanly if `gmsh` absent).
- `python3 core/scripts/sim/run_calculix.py --help` — wrapper (reports `NOT_INSTALLED` cleanly if `ccx` absent).
- `python3 core/scripts/sim/check_fem_plausibility.py --help` — reaction balance, convergence & hand-calc gate.

## Validity Bounds

Color plots alone prove nothing. Without a converged mesh, equilibrium check, and hand-calc comparison, mark FEM results `UNVERIFIED_PRELIMINARY`.
