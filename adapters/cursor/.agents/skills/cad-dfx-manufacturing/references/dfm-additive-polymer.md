# DFM: Additive Manufacturing — Polymer (FDM, SLA, SLS, MJF, PolyJet)

> All numeric limits are `TYPICAL_STARTING_VALUE` (printer-, nozzle-, layer-, and resin-dependent). Verify against the matching preset in `core/presets/manufacturing/`.

## 1. Universal Polymer-AM Rules

- **Anisotropy:** Design load paths **in the XY plane** — Z-axis interlayer strength is markedly weaker (especially FDM!). Never pull snaps, cantilevered hooks, or thin bosses in pure Z-tension.
- **No blanket metal tolerances:** Account for shrinkage, warping, stair-stepping, and post-curing/dyeing.
- **Threads:** Avoid tiny printed threads (`< M6`) for repeated assembly — use **brass heat-set inserts** (FDM), captive nuts, or tapped thick bosses!
- **Bolted joints & creep:** Never carry sustained high bolt preload on bare polymer alone — use **metal compression limiters** (gold standard), `DIN 9021` washers, `DIN 2093` disc springs (`DIN 127` split rings are ineffective!), and local `100%` infill modifiers. Avoid standard anaerobic threadlockers (e.g., Loctite) on **`ABS`/`ASA`/`PC`** (environmental stress cracking — use `DIN 985` or plastic-safe grades).
- **Clearances for moving/mating parts:** Start wider than CNC (`0.2–0.5 mm` depending on process); test-print coupon fits for critical enclosures.

## 2. FDM / FFF (Filament Extrusion)

- **Wall thickness:** Multiples of nozzle width (e.g., `0.4 mm` nozzle → min `1.2 mm` / 3 perimeters; structural `≥ 2.0–3.2 mm`).
- **Overhangs & bridges:** Keep unsupported overhangs **`≤ 45°`** from vertical (chamfers over bottom fillets!). Bridges up to `~10–25 mm` work cleanly with cooling.
- **Horizontal holes:** Add **teardrop or flat-top crest** for clean sag-free bores, or plan post-drilling/reaming.
- **Bed adhesion & warping:** Add chamfered elephant-foot compensation (`0.4–0.6 mm` at `Z=0`) and avoid huge sharp flat corners in `ABS`/`ASA`/`PC` (add corner fillets/tabs or switch to `PETG`/chambered printer).
- **Orientation:** Choose a flat print face maximizing XY load flow, clean cosmetic face, and minimal supports (`3MF` export with `lay_on_print_faces: true` where supported).
- **Slicer dry-run:** If `PrusaSlicer`/`OrcaSlicer` CLI exists, dry-run slice to catch floating islands, missing perimeters, and print time!

## 3. SLA / MSLA / DLP (Vat Photopolymerization)

- **Feature detail:** Very fine detail (`~0.5–0.8 mm` supported walls, `≥ 1.0–1.5 mm` unsupported).
- **Hollow parts & drainage (CRITICAL!):** Hollow thick parts (`2–3 mm` wall) with **≥ 2 drain/vent holes (`Ø3–5 mm`)** placed at opposite ends to prevent suction cups during peeling and trapped uncured resin (cracks parts over time!).
- **Support marks:** Place supports away from sealing lands, optical windows, and fine text.
- **UV aging & creep:** Standard resins are brittle and creep under sustained bolt preload — use engineering/tough resins, metal inserts, or load-spreading washers.
- **Warping:** Avoid large thin unsupported flat plates; add ribs and post-cure uniformly.

## 4. SLS & MJF (Polymer Powder Bed Fusion, e.g., PA12 / TPU)

- **Self-supporting:** No sacrificial supports needed — enables complex internal channels, living assemblies, and dense 3D nesting!
- **Minimum walls & gaps:** Walls typically **`≥ 0.8–1.0 mm`** (structural `≥ 1.5–2.0 mm`); clearance for moving trapped assemblies **`≥ 0.5–0.7 mm`**.
- **Powder removal (CRITICAL!):** Every hollow cavity needs **escape holes (`≥ Ø4–6 mm`, preferably ≥ 2)** — trapped powder stays inside and ruins weight/function!
- **Thermal distortion:** Avoid huge solid blocks next to thin walls (sintering shrinkage warps flat plates).
- **Post-processing:** Plan for bead blasting, dyeing, **vapor smoothing** (seals porosity, slightly rounds crisp edges and thickens thin gaps!), or tumbling.

## 5. PolyJet / Material Jetting

- Supports multi-material/Shore-hardness overmolds, optical clarity, and crisp prototypes.
- Watch support-removal accessibility in deep blind channels and lower long-term thermal/chemical durability compared to `PA12` or injection-molded plastics.

## 6. Post-Processing & Hybrid Interfaces

- Specify clearly on drawing/brief: **as-printed** vs. drilled/reamed fits, heat-set inserts, vapor smoothing, painting/EMI shielding, or sealing coat (`IP` housings!).
