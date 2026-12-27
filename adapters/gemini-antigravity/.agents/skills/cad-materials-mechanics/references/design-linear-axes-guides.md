# Bearings, Shafts, Linear Guides & Axis Design

> Pull exact rail/block dimensions, bearing shoulder heights, and keyways from verified tables/vendor STEP. Mark missing values `UNVERIFIED`.

## Rotary Bearings (`ISO 281`, `ISO/TS 16281`, `DIN 625` / `ISO 15`)

- **Fixed / floating concept:** One bearing locates axially both ways; the floating bearing allows thermal shaft expansion (`Δα·L·ΔT`) without jamming.
- **Fits:** Rotating ring under radial load → tight fit (prevent ring creep); stationary ring → transition/sliding fit. Verify thermal fit loss for steel bearings in aluminum housings!
- **Details:** Include shoulder heights (clear cage/seal!), grinding reliefs (`DIN 509`), retaining ring grooves (`DIN 471`/`472`), lubrication access, and **puller notches / jacking threads** for non-destructive removal.

## Shafts (`DIN 743:2024`) & Shaft-Hub Connections

- Check combined bending + torsion fatigue (`N_G = 10^7`), deflection, and slope at bearings/gears.
- Prefer `DIN 6885` parallel keys, `DIN 7190:2017` cylindrical interference fits, or `DIN 5480` involute splines. Watch keyway stress concentrations.

## Linear Guides, Axes & Gantries

- **Reference & clamping edge:** Define **one master rail** pressed against a machined reference shoulder (`datum`) and **one floating rail** aligned parallel — never over-constrain both rails tightly against rough shoulders!
- **Stroke stack-up:** `Total rail length ≥ useful stroke + carriage length(s) + overrun reserve + buffer stroke + end-cap/bellows block length`.
- **End-of-travel safety:** Place **mechanical bumpers / shock absorbers** *before* hard carriage/actuator bottoming!
- **Protection & sensing:** Reserve space for **bellows / telescopic covers / wipers**, grease-nipple access over stroke, and **reference/limit switch flags**.
