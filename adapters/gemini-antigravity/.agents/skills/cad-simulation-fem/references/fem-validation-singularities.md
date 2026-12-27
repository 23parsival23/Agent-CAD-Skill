# FEM Validation, Convergence & Singularity Diagnosis

## Mandatory Gates

1. **Global equilibrium:** Total reaction force/moment vs. applied load error **`< 0.5%`**.
2. **Mesh convergence:** Run ≥ 2 mesh resolutions (1.5–2.0× refinement in hotspot regions). Stress change **`< 5%`** required before trusting peak values.
3. **Singularity triage:** If peak stress keeps climbing at a sharp inner corner, point load, or rigid constraint edge while stress **1–2 mm away stabilizes `< 5%`**, diagnose a **numerical singularity**. Do **not** blindly report failure — either add the real manufacturing fillet radius or evaluate away from the singularity / use linear-elastic fracture or submodeling.
4. **Hand-calculation reconciliation:** Compare nominal stress & maximum deflection against Gate 2 analytical results. Escalate if difference **`> 25%`** without a proven 3D stiffening/notch explanation.
5. **Post-processing:** Feed verified local stresses and gradients to `FKM Ch. 3/4` (or `pyLife` for elastic-plastic / low-cycle fatigue).
