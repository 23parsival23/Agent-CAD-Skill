# DFM: Cutting with Geometrically Defined Edges (Machining)

> Covers **milling** (2.5D, 3-axis, 3+2, 5-axis), **turning**, **drilling/reaming/countersinking**, **threading**, and **broaching/slotting**. All numeric limits below are `TYPICAL_STARTING_VALUE` — confirm with the chosen machine/shop.

## 1. Milling (2.5D / 3-Axis / 5-Axis)

- **Internal vertical corners:** Every milled pocket needs a corner radius **`R ≥ 1.1 × r_tool`** (prevents full-engagement tool chatter/squeal). Avoid `R < 0.5 × tool_radius` or zero-radius corners (forces wire EDM / broaching!).
- **Pocket depth-to-width / `L/D`:** Standard end-mill reach **`≤ 3–4× D`** (up to `6× D` with reduced feed/long-reach tools; deeper triggers chatter, taper, and huge cost jumps).
- **Floor-to-wall fillets:** Avoid arbitrary compound bottom radii requiring ball-nose profiling unless functionally needed — prefer flat floors or standard bull-nose corner radii.
- **Walls & ribs:** Minimum wall thickness typically **`≥ 0.8–1.0 mm`** (aluminum) / **`≥ 1.0–1.5 mm`** (steel) to avoid chatter and clamping distortion; keep unsupported rib height **`≤ 4–5×`** thickness.
- **Setup minimization & accessibility:** Group features onto **1–3 orthogonal setups** (3-axis) whenever possible; use 5-axis only when fewer setups save real cost or access is impossible otherwise. Check **tool-holder collision clearance** on deep pockets near tall walls!
- **Deep slots / thin bosses:** Keep slot width ≥ `2–3 mm` for standard cutters; use step-downs to limit deflection.

## 2. Turning (Lathe / Mill-Turn)

- **Length-to-diameter (`L/D`):** Unsupported cantilever **`≤ 3–4× D`**; use tailstock center hole (`DIN 332`) for `L/D > 4` or steady rest for slender shafts.
- **Undercuts & reliefs:** Provide **`DIN 509`** relief grooves at bearing/shaft shoulders so mating faces sit flush (no radius interference!), and **`DIN 76`** thread runout undercuts where full threads must reach near a shoulder.
- **Internal bores & grooving:** Boring-bar reach **`≤ 4× D`** (carbide/damped bars up to `6–8× D` at higher cost). Reserve tool withdrawal clearance inside blind bores.
- **Faces & chucking:** Provide parallel, rigid chucking lands and clear axial datum faces. Avoid thin-walled rings that deform into a trilobe under 3-jaw chuck clamping!
- **Sealing lands:** Avoid single-point turning spiral leads on rotary shaft seal seats — call out plunge grinding (`dfm-machining-undefined.md`).

## 3. Drilling, Reaming & Countersinking

- **Standard drill diameters:** Match ISO/DIN standard series (avoid odd decimal diameters unless reamed).
- **Depth-to-diameter (`L/D`):** Standard twist drills **`≤ 5× D`**; peck/deep-hole drills `≤ 10× D` (watch drill drift on cross-drillings!).
- **Entry & exit faces:** Drill **perpendicular** to entry/exit surfaces — angled surfaces cause drill walk/breakage! Provide spotfaces on cast/curved bosses.
- **Hole-to-edge distance:** Maintain **`≥ 1.5–2× D`** edge margin to avoid breakout/bulging.
- **Bottom shape:** Standard blind holes have a **118° or 140° conical bottom** (never force a flat blind bottom unless milled/reamed).
- **Through vs. blind:** Prefer through-holes for easy chip evacuation and inspection.
- **Reaming:** Add material allowance (`~0.15–0.3 mm` on diameter depending on size) and avoid intersecting cross-holes that chip the reamer.

## 4. Threading (Tapping, Thread Milling, Forming)

- **Thread depth:** Effective engagement **`1.0–1.5× D`** in steel, **`1.5–2.0× D`** in aluminum/cast iron; extra depth beyond `3× D` adds almost zero strength while raising tap-breakage risk.
- **Blind-hole margin:** Add drill/tap clearance beyond full thread (`+3–5 pitches` minimum for standard taps; specify thread milling if tighter bottom clearance is required).
- **Thread inserts (`Helicoil` / `ENSAT`):** Strongly recommended for frequent assembly cycles or high-load threads in aluminum/magnesium.
- **Avoid half-threads:** Keep threads clear of intersecting slots/cross-holes.

## 5. Broaching & Slotting (Keyways, Splines, Polygons)

- **DIN 6885 keyways:** Provide broaching runout/through-clearance on blind hubs, or switch to milling/shaping relief grooves.
- Avoid sharp blind internal splines without a circumferential recess for tool runout.

## 6. Clamping, Datums, Tolerances & Edge Breaks

- **Datum continuity:** Machine functional datums (`[A|B|C]`) in the **same setup** wherever tolerances are tight (`< 0.05 mm`).
- **Typical achievable tolerances & roughness (`TYPICAL_STARTING_VALUE`):**
  - Standard milled/turned: `IT8–IT10`, `±0.05–0.15 mm`, `Ra 1.6–3.2 µm`
  - Finish milled/turned / reamed: `IT6–IT7`, `Ra 0.4–1.6 µm`
- **Edge breaks (`ISO 13715`):** Explicitly call out deburring/chamfers (`0.2–0.5 mm × 45°` typical) on handling and mating edges; specify sharp corners only where functionally required.
- **Cost cliffs:** Every extra setup, tight tolerance (`< ±0.02 mm`), deep narrow slot, or non-standard cutter diameter spikes cycle time and tooling cost.
