# Assemblies, Joints, Kinematics & BOM

## Structure & Naming

- Group parts cleanly with plain engineering object names (`bracket`, `plate`, `housing`, `shaft`, `spacer`, `cover`). Do not introduce PDM/PLM part numbering schemas here.
- Ground **one** base component; constrain all others with explicit joints matching real physical DOFs (rigid, revolute, slider, cylindrical, planar) — avoid redundant over-constraints.

## Checks

1. **Static Interference Check:** Zero unintended solid overlaps across fasteners, seats, housings, and covers (intentional press-fits and threaded pairs must be explicitly whitelisted!).
2. **Kinematic Sweep Check:** Inspect moving assemblies at **min, mid, and max stroke/angle** — include cables, hoses, drag chains, bellows, connectors, and tool swing envelopes.
3. **Mass & Center of Gravity:** Verify total mass and COG (critical for lifting points, gantries, mobile bases, and cantilever loads).
4. **Bill of Materials (`BOM`):** Separate **in-house / custom machined/printed parts** from **standard / bought-in parts** (quantity, plain name, material, mass, spec reference, `UNVERIFIED` flags).
