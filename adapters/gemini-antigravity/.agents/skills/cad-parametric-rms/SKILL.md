---
name: cad-parametric-rms
description: >-
  Builds robust parametric 3D CAD models and assemblies over MCP/API using the
  Resilient Modeling Strategy (RMS), TNP prevention, SolidCraft best practices,
  and mechatronic subsystem layout (motors, actuators, drag chains, hoses,
  sensors, guards, frames). Use when creating, editing, reverse-engineering, or
  inspecting parametric CAD geometry or assemblies.
---

# Parametric CAD Modeling (RMS) & Mechatronic Assemblies

*Suite: v0.4.3 · Last updated: 2027-01-02*

Token rule: **read ONLY the single reference matching the task or subsystem.** Discover MCP commands once at session start; never assume stale tool names.

## Workflow

1. **Capability Discovery & Safety:** Read `core/contracts/mcp-backend-contract.md` only if backend is unfamiliar. Enable path sandboxing (`--allow-path`) and strict params (`--param-check strict` on SolidCraft). Verify Fusion 360 build ≥ `2703.1.20` before writes.
2. **Load Parameters & Checks First:** Create named parameters from `parameters.json` first and write down expected numeric checks (`bbox`, volume, key distances) before building. Hardcoded feature coordinates are forbidden for driving dimensions.
3. **Top-Down Skeleton & 6-Group RMS Tree:** Order every part timeline:
   `Ref` → `Construction` → `Core` → `Detail` *(attach to Ref/Core only!)* → `Modify` → `Quarantine` *(fillets/chamfers last; never parent features!)*.
4. **Surgical Editing & Rollback:** Wrap risky booleans/fillets in atomic `batch` transactions with rollback. Edit parameters/timeline instead of delete-and-recreate.
5. **Mandatory Post-Build Verification:** Run B-Rep check (`verify_brep_ocp.py` or backend `measure`), `±10%` parameter rebuild test (`audit_param_rebuild.py` where CLI supports it), bbox/unit sanity check after import/export, and orthogonal + section visual review.

## On-Demand Lookup (Open ONE File Only When Needed)

| Trigger | Read |
| :--- | :--- |
| RMS 6-group rules, VDI 2209, master/skeleton model, reverse engineering (STL/STEP → parametric) | [resilient-modeling-rms.md](./references/resilient-modeling-rms.md) |
| TNP prevention, datum-plane discipline, DOF=0 sketches, parameter naming, surgical edits | [tnp-prevention-hygiene.md](./references/tnp-prevention-hygiene.md) |
| SolidCraft MCP flags, `batch` rollback, `view.pick`, async renders, pre-1.0 limits | [solidcraft-patterns.md](./references/solidcraft-patterns.md) |
| Multi-part assemblies, joints/DOFs, interference checks, kinematics, BOM | [assemblies-kinematics.md](./references/assemblies-kinematics.md) |
| Motors (IEC/NEMA/servo/stepper), gearmotors, couplings, pneumatic/hydraulic/electric cylinders | [design-motors-actuators.md](./references/design-motors-actuators.md) |
| Drag chains (e-chains), cable harnesses, static/dynamic hoses, bend radii, strain relief | [design-routing-dragchains-hoses.md](./references/design-routing-dragchains-hoses.md) |
| Sensors, switch flags, guards/doors, gas struts, aluminum/welded machine frames, leveling, lifting | [design-sensors-guards-frames.md](./references/design-sensors-guards-frames.md) |

## Scripts

- `python3 core/scripts/verify/verify_brep_ocp.py <part.step>` — B-Rep oracle (reports `NOT_INSTALLED` cleanly if OCP is absent).
- `python3 core/scripts/verify/check_mesh.py <part.stl>` — stdlib STL geometry & manifold fallback.
- `python3 core/scripts/verify/inspect_step_tree.py <asm.step>` — kernel-free STEP assembly/unit/schema scanner.
- `python3 core/scripts/verify/audit_param_rebuild.py --help` — `±10%` parametric rebuild stress test interface.

## Validity Bounds

For native/interchange format loss rules (SolidCraft `.sc`, FreeCAD `.FCStd`, NX `.prt`, SolidWorks `.sldprt`, Creo, CATIA, Fusion, Inventor, Onshape, `STEP AP242`, `3MF`, `STL`, `DXF`), open `core/contracts/cad-systems-formats.md` only when converting or exporting.
