# CAD MCP Backend Capability Contract (9 Classes)

Skill workflows target **abstract capabilities**, never vendor-specific tool names. At session start, perform **capability discovery** once (e.g., list commands/tools and version) and select the matching backend mapping from `core/contracts/backends/`.

## Capability Classes

| # | Class | Operations | Fallback if Unavailable |
| :-: | :--- | :--- | :--- |
| 1 | `session.lifecycle` | New/open/save document, query revision, atomic transaction (`begin`/`commit`/`rollback`) | Manual checkpoint copy into `work/checkpoints/` before risky ops |
| 2 | `params.manage` | Create/list/update/evaluate named parameters with units & expressions | Store parameters in `parameters.json` and pass explicitly |
| 3 | `datum.sketch` | Create datum planes/axes, constrained 2D sketches (`DOF = 0`), inspect sketch status | Verify DOF & closure before extruding; report unverified constraints |
| 4 | `solid.feature` | RMS-ordered features (`extrude`, `revolve`, `sweep`, `loft`, `hole`, `thread`, `shell`, `draft`, `pattern`, `fillet`, `chamfer`, sheet metal) | Document missing feature and use safe geometric equivalent |
| 5 | `topology.query` | Deterministic selection via ray-casting (`view.pick`) or semantic B-Rep selectors | Avoid raw volatile indices; re-select via datum/coordinate anchor |
| 6 | `assembly.joint` | Create/insert components, joints/DOFs, interference check, BOM extraction | Export components to STEP/STL and run bounding/mesh overlap check |
| 7 | `measure.inspect` | Exact volume, surface area, center of mass, inertia tensor, bbox, feature errors | Export STEP → `verify_brep_ocp.py`, or STL → `check_mesh.py` |
| 8 | `render.visual` | Orthogonal multi-view PNGs (iso, front, top, right) and section cuts | Export mesh and render externally or flag `VISUAL_REVIEW_PENDING` |
| 9 | `drawing.export` | 2D drawing views/sections/annotations + export (`STEP`, `DXF`, `3MF`, `STL`, `PDF`/`SVG`) | Post-process missing symbols (`ISO 21920`, `ISO 2553`) via SVG/DXF or TechDraw |

## Security & Session Rules

1. **Path Sandboxing:** Always restrict MCP file access to the active project directory (e.g., SolidCraft `--allow-path <project_dir>`).
2. **Strict Parameter Validation:** Enable strict parameter checking where supported (e.g., SolidCraft `--param-check strict`).
3. **Version Gate (Fusion 360):** Before calling Autodesk Fusion's local MCP server, verify build version **≥ 2703.1.20** (mitigation for `CVE-2026-10789`) and start read-only.
4. **Loopback Only:** Local HTTP MCP endpoints must bind to `127.0.0.1` with token auth — never expose unauthenticated CAD MCP ports to LAN/WAN.
5. **No Silent Destructive Actions:** Never overwrite `release/` artifacts or delete source CAD files without explicit user confirmation.
6. **Honest Gaps:** When a backend lacks a capability (e.g., SolidCraft pre-1.0 native FEM/CAM or planned weld/surface-texture drawing symbols), route to external Open-Source tools or record the gap in `verification-report.md`.
