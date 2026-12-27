# SolidCraft MCP Operating Patterns

SolidCraft evolves rapidly (pre-1.0). Default `solidcraft-cli mcp` exposes **core tools**:
`find_commands`, `call_command`, `batch`, `inspect_design`, `measure`, `body_topology`, `screenshot`, `pending`, and `skill_reference` (`--all-tools` or older servers expose `list_commands`, `describe_command`, `execute`, `new_design`, `open`, `save`, `export`).

## Required Launch / Safety Flags

- Enable `--param-check strict` to reject typoed parameter keys before mutating geometry.
- Restrict filesystem access via `--allow-path <project_dir>`.
- Modes: **stdio** (default), **bridged** (`--connect 127.0.0.1:7878`), **headless** (`--headless --structured`), **Streamable HTTP** (loopback + token only).

## Token-Lean Modeling & Verification Loop

1. **Checks Before Build:** Write expected numeric checks first (`bbox`, `volume`, hole spacing/counts) → plan part as numbers → build → `measure` → fix → repeat.
2. **Avoid Huge Replies:** Never request unfiltered command catalogs or full topology dumps; use targeted `find_commands` queries.
3. **Parameters First & Atomic `batch`:** Define driving parameters before sketching. Wrap risky booleans/fillets in atomic `batch` calls with rollback enabled.
4. **Deterministic Selection:** Use ray-casting (`call_command:view.pick` with origin/direction) instead of guessed face/edge indices.
5. **Known Traps to Check Explicitly:**
   - **Silent missed cuts** that still report success — verify volume delta after every cut!
   - **Sketch axis orientation** on the `XZ` plane.
   - **Edge picks** snapping to the nearest unintended edge (confirm via `measure` / screenshot).
6. **Pre-1.0 Limits & Export:** Archive **`STEP AP242`** alongside native `.sc`. Export `3MF` (`lay_on_print_faces: true`) for 3D printing. Route missing native FEM/CAM or planned drawing annotations externally.
