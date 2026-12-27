# FEM Solver Backends & Fatigue Mapping

- **Primary default — `CalculiX` (`ccx`, v2.24+):** Abaqus-compatible `.inp` format; linear/nonlinear statics, modal, buckling, contact, thermomechanics. Runs headless in CI.
- **Fatigue — `Bosch pyLife`:** Rainflow counting, Ramberg-Osgood cyclic stress-strain, stress gradients, `FKM Nonlinear (2nd ed. 2025)` local-strain assessment directly on FE meshes.
- **Optional specialist backends:**
  - `Code_Aster`: Advanced nonlinearities, fracture mechanics, complex industrial contacts.
  - `Elmer FEM`: Multiphysics (electromagnetics, acoustics, coupled fields).
  - `FEniCSx` / `DOLFINx`: Custom Python-native coupled PDEs.
  - `preCICE`: Partitioned coupling between `CalculiX` and `OpenFOAM` (CHT / FSI).

Check binary availability first (`shutil.which("ccx")`, `import gmsh`, `import pylife`). If absent, emit `NOT_INSTALLED` — never fabricate solver outputs.
