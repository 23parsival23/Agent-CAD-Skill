# SolidCraft MCP Operating Patterns

SolidCraft evolves rapidly (pre-1.0); **always run `list_commands` / `describe_command` once at session start** instead of relying on memorized argument schemas.

## Required Launch / Safety Flags

- Enable `--param-check strict` to reject typoed parameter keys before mutating geometry.
- Restrict filesystem access via `--allow-path <project_dir>`.
- Modes: **stdio** (default), **bridged** (`--connect 127.0.0.1:7878` for live UI), **headless** (`--headless --structured` for CI/batch), **Streamable HTTP** (loopback + token only).

## Modeling & Verification Patterns

1. **Parameters First:** Define all driving dimensions from `parameters.json` via `set_parameter` before sketching.
2. **Atomic `batch` with Rollback:** Wrap multi-step features and especially volatile booleans/fillets in `batch` calls with rollback enabled so a failure leaves the timeline clean.
3. **Deterministic Selection:** Use ray-casting (`execute:view.pick` with origin/direction) instead of guessed face/edge indices.
4. **Measure & Inspect:** Call `measure` (volume, surface area, COM, bbox, topology counts) + `inspect_design` + `screenshot` or async `render.preflight → render.start → render.status → render.export`.
5. **Pre-1.0 Limits:** Export durable archive copies as **`STEP AP242`** alongside native `.sc`. Route unsupported native FEM/CAM or planned drawing annotations (surface texture, weld, parts list) to external OSS tools (Gmsh/CalculiX, SVG/DXF post-processing, FreeCAD TechDraw).
6. **Slicer-Ready Export:** Use `3MF` (supports color and `lay_on_print_faces: true`) as preferred 3D-print output.
