# DFM: Sheet Metal & 2D Cutting (Laser, Waterjet, Plasma, Punching)

> All numeric limits are `TYPICAL_STARTING_VALUE` — confirm K-factor and tooling with the sheet-metal shop.

## Bending (`Abkanten`)

- **Minimum inside bend radius:** Typically **`≥ 1.0× t`** (mild steel/soft alu); **`≥ 1.5–2.0× t`** (harder alloys like `EN AW-6061-T6`, stainless) to prevent outer cracking.
- **K-factor & bend deduction:** Model with shop-specific K-factor (typical `~0.33–0.44` air bending) and verify **flat pattern** before DXF export.
- **Hole-to-bend distance:** Keep holes/slots **`≥ 2.5–3× t + R_inside`** from the bend tangent line to avoid distortion.
- **Minimum flange length:** Typically **`≥ 4× t + R_inside`** (needs solid support on the V-die shoulders!).
- **Bend reliefs:** Add corner/bend relief notches (`width ≥ t`, `depth ≥ t + R_inside`) wherever a flange meets an uncut edge.
- **Die interference:** Check reverse bends / U-channels against press-brake punch clearance.

## 2D Cutting & DXF Hygiene

- **Minimum slot/bridge width:** Laser typically `≥ t` (steel/alu) and `≥ 1.5× t` between adjacent cutouts to avoid heat warping; waterjet slightly coarser kerf + slight taper on thick plates.
- **DXF export rules (`1:1`, `mm`, closed loops, zero duplicate lines!):** Use clear layers — `CUT`, `ENGRAVE`, `SCORE`, `BEND` — plus a bend table (`angle`, `direction`, `radius`).
