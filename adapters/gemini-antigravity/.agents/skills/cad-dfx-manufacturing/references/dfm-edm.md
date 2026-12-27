# DFM: Electrical Discharge Machining (EDM / Erodieren)

> Covers **wire EDM (Drahterodieren)**, **die-sinking EDM (Senkerodieren)**, and **fast-hole drilling EDM (Startlocherodieren)**. All numeric values are `TYPICAL_STARTING_VALUE`.

## 1. Fundamental Prerequisites

- **Electrical conductivity:** Workpiece **must** be electrically conductive (hardened tool steel, carbide, titanium, inconel, copper, aluminum, conductive ceramics). Non-conductive polymers/ceramics cannot be EDMed!
- **Key advantage:** Cuts hardened materials (`60+ HRC`) with **zero mechanical cutting force** — ideal for thin walls, flexures, sharp internal pockets, and complex mold cavities.
- **Process cost:** Significantly slower than milling — reserve EDM for features impossible or uneconomic to cut conventionally!

## 2. Wire EDM (Drahterodieren)

- **Through-features only** (exception: limited recessed features via special fixtures). Specify **start-hole location** for closed internal profiles (typical start hole `Ø0.5–3.0 mm` drilled before heat-treat or fast-hole EDMed).
- **Minimum internal corner radius:** Driven by **wire radius + spark gap + overcut**!
  - Common `Ø0.25 mm` wire → min corner radius typically **`≥ 0.15–0.20 mm`**
  - Fine `Ø0.10 mm` wire → **`≥ 0.07–0.10 mm`** *(slower, higher cost!)*
  - Never call out mathematically "true zero" sharp corner — always state max allowable radius (e.g., `R ≤ 0.20 mm`).
- **Taper cutting:** Most wire EDMs cut tapers up to **`15°–30°`** depending on thickness (verify height-vs-taper limit — tall parts restrict max angle!).
- **Flushing:** Keep top and bottom nozzles close to the workpiece; stepped outer contours force larger nozzle gaps, slower feeds, and more wire lag/barreling.
- **Skim cuts:** Rough cut alone leaves coarser recast; add **1–4 skim passes** for tight tolerances (`±0.002–0.005 mm`) and fine surface (`Ra 0.2–0.8 µm`).
- **Slug drop / clamping:** Design tab/retention plan and verify finished slug can be removed safely.

## 3. Die-Sinking EDM (Senkerodieren)

- **Blind cavities & sharp ribs:** Primary choice for deep narrow mold ribs, sharp internal corners (not reachable by milling cutters), and textured cavities.
- **Electrode design:** Account for **electrode undersize (spark gap)** per roughing/finishing stage (typical `0.05–0.30 mm/side`), electrode wear (especially sharp corners!), and material (copper, graphite, CuW).
- **Aspect ratio:** Keep deep narrow ribs within **`≤ 5–10×`** slot width (flushing degrades sharply, causing carbon buildup, arcing, and taper!).
- **Flushing holes:** Add electrode flushing ports or orbital/planetary motion for deep blind cavities.
- **Draft on mold cavities:** Even though EDM produces vertical walls, injection-molded cavities still require draft angles!

## 4. Recast Layer ("White Layer") & Surface Integrity

- High-energy rough cuts leave a brittle, micro-cracked **recast layer (`weiße Schicht`)** + heat-affected zone (HAZ) of typical **`2–30 µm`** (rough) vs. **`< 1–5 µm`** (fine skim cuts).
- **Fatigue / aerospace / medical critical parts:** Explicitly specify **skim-cut finishing** and/or **post-EDM grinding, lapping, polishing, or chemical/electropolishing removal** of the recast layer!
- **Surface notation:** Reference **`VDI 3400`** classes (e.g., `VDI 24` ≈ `Ra 1.6 µm`, `VDI 18` ≈ `Ra 0.8 µm`) alongside `DIN EN ISO 21920` `Ra`/`Rz` for unambiguous inspection.

## 5. Fast-Hole Drilling EDM (Startlocherodieren)

- Produces tiny deep holes (`Ø0.3–3.0 mm`, `L/D` up to `50–100+`!) in hardened steel/carbide for wire-EDM start holes, cooling channels, and bleed vents.
- Specify acceptable entrance/exit burrs and diameter tolerance (typically coarser than reamed holes).
