# FEM Preprocessing, Defeaturing & Meshing (`Gmsh`)

## Defeaturing Rules

- **Remove:** Engraved text, cosmetic chamfers `< 1 mm`, minor branding fillets, tiny non-load-bearing steps.
- **Keep exact:** All load-path walls, **notch/transition radii** (critical for stress concentration!), bearing seats, bolt bosses, and contact lands.

## Meshing Rules (`Gmsh`)

- **Element order:** Always **quadratic** (`C3D10` tetrahedra or `C3D20R` hexahedra) for stress/bending. **Never** use linear `C3D4` tetrahedra for stress evaluation!
- **Through-thickness:** ≥ **2–3 elements** across load-bearing walls.
- **Notch arcs:** ≥ **6 elements** along a `90°` fillet arc.
- **Quality gate:** Zero inverted/negative-Jacobian elements; keep aspect ratio & skewness reasonable near hotspots.

## Boundary Conditions & Contacts

- **No lazy rigid clamps** across whole faces unless physically welded/bolted rigidly — artificial restraint creates false peak stresses.
- Apply shaft/bearing loads via **cosine-distributed** pressure or distributing couplings.
- Model bolted flanges with **`*PRE-TENSION SECTION`** + frictional contact (`μ` stated explicitly).
