# OpenFOAM / `foamlib` Automation

Build CFD cases **dependency-aware** — never advance to solving until the previous gate passes.

1. **Geometry & Mesh:** Export watertight manifold domain; run `snappyHexMesh` / `blockMesh` / `Gmsh`.
2. **`checkMesh` Gate:** Require zero severe errors, **`non-orthogonality < 70°`**, **`skewness < 4`**, and valid patch names.
3. **Boundary Conditions (`0/`):** Match turbulence model (`k-ω SST` typical default) with wall treatment: **`30 < y+ < 300`** for wall functions **or** **`y+ ≈ 1`** for resolved boundary layer.
4. **Fluid Properties:** Inject temperature-adjusted `ρ`, `ν`, `λ`, `c_p` (from `CoolProp`).
5. **Convergence Gate:** Check residuals **and** physical monitors (mass-flow imbalance **`< 0.1%`**, steady outlet temperature/pressure drop).
6. **Coupling:** Use `preCICE` for conjugate heat transfer (CHT) or fluid-structure interaction (FSI) with `CalculiX`.

Check solver availability first (`foamlib`, `blockMesh`, `simpleFoam`). Emit `NOT_INSTALLED` if missing.
