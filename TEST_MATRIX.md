# Test & Compatibility Matrix

Tracks honestly what is **verified automatically in CI** versus **documented/planned**.

| Component | Status | Notes |
| :--- | :--- | :--- |
| `validate_skill.py` (7 SKILL.md, ≤ 200 lines, 1-level refs, token cap) | **Verified (CI)** | ~660 total startup tokens |
| `check_i18n.py` (EN SSOT ↔ `locales/de/`) | **Verified (CI)** | 50 EN / 50 DE markdown files |
| `sync_adapters.py --check` (5 agent adapters) | **Verified (CI)** | Deterministic SHA-256 tree match |
| Pure-stdlib calculators (`iso286_fits.py`, `tolerance_stackup.py`, `ashby_select.py`, `iso281_bearing.py`, `vdi2230_bolt.py`, `fkm_linear.py`, `thermo_fluids.py`) | **Verified (CI)** | `tests/test_suite.py` (12/12 passing) |
| Pure-stdlib oracles (`check_mesh.py`, `inspect_step_tree.py`, `audit_drawing_gps.py`) | **Verified (CI)** | `tests/test_suite.py` |
| Lifecycle hooks (`pre_cad_gate.py`, `stop_claim_gate.py`) | **Verified (CI)** | Tested block/allow paths |
| Release packaging (`scripts/build_release.py`) | **Verified** | English-only SSOT ZIP + SHA-256 |
| Heavy solver/oracle wrappers (`OCP`, `Gmsh`, `CalculiX`, `OpenFOAM`, `pyLife`) | **Probe-only (`NOT_INSTALLED`)** | Phase 3 integration; never fakes output |
| Live MCP runs (SolidCraft, FreeCAD, Fusion 360, Onshape) | **Not yet CI-tested** | Backend contracts & patterns documented |
