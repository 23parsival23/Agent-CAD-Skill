# Verification Report — Pump Bearing Housing (`LB-40-HT`)

- **Object:** Pump bearing housing (`examples/03-bearing-housing-lb40ht`)
- **Final Verdict:** `PASS_WITH_ASSUMPTIONS` *(analytical/GPS checks PASS; live CAD STEP/FEM pending optional solvers)*

## Checks Executed

| Check | Script | Result | Key Value |
| :--- | :--- | :---: | :--- |
| Thermal fit mismatch (`Ø90`, `ΔT=75 K`) | `iso286_fits.py` | **PASS** | `Al`: `+67.5 µm` (rejected) → `EN-GJS-400-15`: `+2.03 µm` |
| Bearing life (`ISO 281`) | `iso281_bearing.py` | **PASS** | `6208`: `13,682.2 h` (FAIL) → `6308`: `27,761.1 h` |
| Housing surface temp (`ISO 13732-1`) | `thermo_fluids.py` | **PASS** | Smooth: `97.2 °C` (FAIL) → Finned 1 m/s: `54.2 °C` |
| Neck strength (`FKM 7th ed.`) | `fkm_linear.py` | **PASS** | `a_BK,s = 0.258`, `a_BK,D = 0.171` |
| Bolted joint (`VDI 2230 R10`) | `vdi2230_bolt.py` | **PASS** | Direct: `564.0 MPa` (FAIL) → Washer: `260.1 MPa` |
| Axial stack-up (`WC/RSS/MC`) | `tolerance_stackup.py` | **PASS** | WC `[0.02, 0.28] mm` (binding-free) |
| Drawing GPS audit | `audit_drawing_gps.py` | **PASS** | Zero legacy/undated callouts |

## Known Limitations / Gaps
- B-Rep STEP verification (`verify_brep_ocp.py`), Gmsh/CalculiX FEM, and live SolidCraft renders are not bundled in this stdlib-only CI fixture.
