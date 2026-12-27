# Verification Report (*Measure-then-Claim*)

- **Object:** `<plain engineering object name>`
- **Timestamp / Revision:** `<ISO date>` / `<rev>`
- **Final Verdict:** `PASS | FAIL`

## Checks Executed
| Check | Tool / Method | Result | Evidence |
| :--- | :--- | :---: | :--- |
| Geometry / Manifold | `verify_brep_ocp.py` / `check_mesh.py` | | |
| Units & Bounding Box | `mm` sanity check | | |
| Parametric Rebuild (`±10%`) | `audit_param_rebuild.py` | | |
| Visual Multi-View + Section | `render / screenshot` | | |
| GPS / Legacy String Audit | `audit_drawing_gps.py` | | |

## Known Limitations / Gaps
- Document any `NOT_INSTALLED` tool, `UNVERIFIED` catalog value, or backend gap.
