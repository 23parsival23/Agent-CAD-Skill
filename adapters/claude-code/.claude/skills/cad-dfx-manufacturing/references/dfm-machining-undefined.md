# DFM: Cutting with Geometrically Undefined Edges (Abrasive Finishing)

> Covers **cylindrical grinding** (external/internal/centerless), **surface & profile grinding**, **honing**, **lapping**, **superfinishing**, **mass finishing/tumbling**, and **blasting**. All numbers are `TYPICAL_STARTING_VALUE` — confirm with the grinding shop.

## 1. When Undefined-Edge Finishing Is Required

- Hardened steels (`> 45–50 HRC`) where carbide cutting degrades or distorts.
- Form/position tolerances tighter than **`IT6`** (roundness, cylindricity, flatness `0.002–0.01 mm`).
- Fine surface finish **`Ra ≤ 0.4 µm`** or specific **lead-free / cross-hatch** surface textures (seals, hydraulic bores, cylinder liners).
- Post-LPBF / post-EDM / post-heat-treat corrective finishing.

## 2. Grinding (External, Internal, Surface, Profile, Centerless)

- **Grinding reliefs / undercuts (`DIN 509` Form E/F):** Mandatory whenever a cylindrical ground face meets a square shoulder — prevents wheel-corner wear from creating a rounded fillet that blocks bearing/seal seating!
- **Grinding stock allowances (per side, `TYPICAL_STARTING_VALUE`):**
  - Pre-machined small/medium parts (no heavy distortion): **`0.10–0.25 mm/side`**
  - After hardening / heat treatment: **`0.20–0.50 mm/side`** *(larger for slender/long shafts prone to warp!)*
- **Wheel accessibility & runout:** Provide clear **wheel over-travel / exit zones** on surface and cylindrical grinding. Avoid closed internal pockets blocking the wheel diameter.
- **Internal grinding:** Keep bore **`L/D ≤ 3–4`** (spindle deflection!) and ensure sufficient front clearance for the quill/arbor.
- **Centerless grinding:** Requires uninterrupted constant-OD cylindrical zone with no protruding flanges/shoulders blocking through-feed.
- **Datum continuity:** Machine **center holes (`DIN 332`)** accurately on shafts *before* heat-treat/grinding — protect centers with protective chamfers so the shaft mounts repeatably between centers!
- **Thermal damage / grinding burn:** Avoid excessive stock removal on thin walls or sharp heat-concentration transitions; call out **grinding-burn inspection (e.g., nital etch / Barkhausen)** in `extended` mode for critical hardened gears/bearings!
- **Rotary shaft seal seats:** Explicitly require **plunge grinding (lead-free, zero axial feed spiral)** at `Ra 0.2–0.5 µm`, `≥ 45 HRC`.
- **Edge protection:** Heavy abrasive wheels leave razor-sharp burrs — specify controlled deburring/chamfering (`ISO 13715`) after grinding.

## 3. Honing

- Used for **precision bores** (hydraulic cylinders, bearing housings, sleeves) requiring tight cylindricity, `IT4–IT6`, `Ra 0.05–0.4 µm`, and **controlled cross-hatch oil-retention angle** (typical `30°–60°`).
- **Allowances:** **`0.02–0.10 mm`** on diameter after precision boring/grinding.
- **Over-travel:** Blind bores **must** have a bottom relief groove for stone over-travel; otherwise bore tapers at the bottom!
- **Avoid interrupted cuts:** Large cross-holes/slots cause stone bounce and bell-mouthing — specify chamfered port intersections or plateau honing.

## 4. Lapping & Superfinishing

- **Lapping:** Achieves ultra-high flatness (`≤ 0.001–0.003 mm`) and fine `Ra 0.02–0.2 µm` on sealing plates, gauge blocks, valve seats.
  - Keep lapped faces **flat, unobstructed, and accessible** without raised bosses protruding above the plane.
  - Beware **embedded abrasive grit** on soft/porous metals (aluminum, copper) — specify thorough cleaning for hydraulic/optical/cleanroom parts!
- **Superfinishing (microfinishing):** Refines bearing raceways/shaft journals (`Ra 0.02–0.1 µm`, improved bearing ratio `Rmr`) after grinding.

## 5. Mass Finishing (Tumbling / Vibratory) & Blasting

- **Tumbling / vibratory finishing:** Rounds sharp burrs and improves uniform matte appearance; **rounds precision functional edges** too! Mask/exclude sharp metering edges or knife seals, and avoid deep blind holes that trap abrasive media!
- **Bead/grit blasting:** Creates uniform matte texture (`Ra ~0.8–3.2 µm` depending on media) or prepares adhesive/coating bonding. Protect **precision fits, bearing seats, O-ring grooves, and threads** with explicit masking instructions!

## 6. Typical Achievable Tolerances & Roughness (`TYPICAL_STARTING_VALUE`)

| Process | Tolerance Class | Typical `Ra` (µm) | Key Geometry Requirement |
| :--- | :--- | :--- | :--- |
| Surface grinding | Flatness `0.005–0.02 mm` | 0.2–0.8 | Clear wheel exit path, magnetic/fixtured clamping |
| Cylindrical grinding | `IT4–IT6` | 0.1–0.8 | `DIN 509` relief, `DIN 332` centers |
| Honing | `IT4–IT6` | 0.05–0.4 | Through-bore or blind-bore stone relief |
| Lapping | Flatness `≤ 0.002 mm` | 0.02–0.2 | Unobstructed flat plane, grit-cleanliness note |
| Tumbling | Non-precision edge break | 0.4–1.6 | No trapped-media blind pockets |
