# Power Transmission: Gears, Belts, Chains & Screws

> **Anti-hallucination rule:** Pull exact gear geometry, belt pitch/pulley profiles, and screw/nut dimensions from verified standards/vendor STEP catalogs. Flag missing catalog values `UNVERIFIED`.

## Gears (`ISO 6336:2019` for Spur/Helical)

- Specify module `m`, tooth count `z`, pressure angle (typically `20°`), profile shift `x`, center distance `a`, helix angle `β`, face width `b`, backlash, and lubrication method.
- Screen undercut limit (`z_min ≈ 17` for standard `20°`, `x = 0`).
- **Modeling rule:** Generate true **involute** tooth geometry via gear generator/API — never approximate teeth with hand-sketched arcs/splines for functional gears.

## Timing & V-Belts

- Record belt profile (`GT2`, `HTD`, `T5`/`T10`, `AT5`/`AT10`, V-belt section), pulley tooth count, wrap angle (`≥ 120°` typical on small pulley), pitch length, flange guards (keep belt tracking), and **tensioning slot / idler travel** (do not hard-code nominal center distance with zero adjustment!).

## Chains, Couplings & Screws

- **Roller chains:** Even link count preferred, idler/tensioner, lubrication & guard.
- **Shaft couplings:** Match misalignment tolerance (angular, radial, axial), torsional stiffness (servo!), and backlash.
- **Lead / ball screws:** Check critical whirling speed, column buckling (`fixed-free` vs `fixed-fixed`), axial thermal growth (`Δα·L·ΔT`), and nut wiper/lubrication access.
