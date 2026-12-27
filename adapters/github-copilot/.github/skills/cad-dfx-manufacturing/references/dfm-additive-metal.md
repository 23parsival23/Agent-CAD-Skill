# DFM: Additive Manufacturing — Metal (LPBF, EBM, DED/WAAM, Binder Jetting)

> Covers **LPBF / SLM / DMLS** (laser powder bed), **EBM** (electron beam powder bed), **DED / LMD / WAAM** (directed energy / wire arc), and **metal binder jetting**. All numeric limits are `TYPICAL_STARTING_VALUE` — always confirm with the AM bureau!

## 1. Universal Metal-AM Engineering Rules

- **Think process chain, never "print and ship":** Functional metal-AM parts almost always follow:
  *Build → De-powder → Stress-relief (on build plate!) → Cut off plate → Support removal → Optional HIP / aging → CNC finish machining of datums & fits → Grinding/honing/NDT*.
- **Design for support removal:** A printed support you **cannot physically reach** with saws, pliers, burr grinders, or EDM wire is a manufacturing defect!
- **No blanket tight tolerances as-built:** Keep precision fits, threads, bearing seats, and O-ring grooves machined **after** heat treatment!

## 2. LPBF / SLM / DMLS (Laser Powder Bed Fusion)

- **Overhangs & self-supporting features:**
  - Safe angle without supports typically **`≥ 45°`** from horizontal (down to `~35°–40°` depending on alloy/machine; **down-skin faces are rougher!**).
  - **Horizontal circular bores > `~6–8 mm`:** Convert to **teardrop** or **diamond/arch** cross-section — or print undersized and **ream/bore post-build**!
  - Bridges over `~2–4 mm` sag unless supported or arched.
- **Minimum walls, pins & gaps:**
  - Structural walls **`≥ 0.8–1.2 mm`** (`AlSi10Mg`, `316L`, `Ti6Al4V` vary by bureau — `≥ 1.5 mm` safest for load/machining).
  - Minimum clearance between separate surfaces **`≥ 0.3–0.5 mm`** (watch sintering/powder fusion).
- **Powder removal / drainage (CRITICAL!):**
  - Enclosed cavities and conformal cooling channels **must** include **powder-escape ports** (typically **`≥ Ø3–6 mm`**, ideally ≥ 2 for blow-through/flushing!).
  - Inspect channel bends with virtual section cuts — avoid dead-end powder traps!
- **Build orientation & thermal distortion:**
  - Minimize large sudden cross-section jumps (massive residual stress → warping/recoater crash!).
  - Angle large flat faces slightly or add robust support anchors to the **build plate**.
  - Account for **wire-EDM / bandsaw cut-off allowance** at the base (`+2–5 mm`).
- **Surface roughness (as-built):** Typically **`Ra 6–15 µm`** (worse on down-skin!). Impacts **fatigue** severely unless shot-peened, tumbled, chemically polished, or machined!

## 3. Hybrid Finishing & Machining Allowances (Mandatory for Functional Faces!)

- Add **machining stock** (`TYPICAL_STARTING_VALUE`: **`+0.8–2.0 mm`** per functional face; **`+1.5–3.0 mm`** on large warp-prone parts or datum bases).
- Model **machined reference/datum pads & clamping tabs** (or sacrificial fixturing ears) so the CNC shop can hold and probe the organic/complex AM part repeatably!
- Cut **threads** post-build (never rely on as-printed fine threads `< M8`!).
- Mark as-built vs. machined zones unambiguously on the drawing (`ISO 21920`).

## 4. Heat Treatment, HIP & Fatigue Integrity

- **Stress relief (`Spannungsarmglühen`)** while still welded to the build plate reduces springback/cracking upon cut-off.
- **Solution heat treat / aging** (e.g., `AlSi10Mg`, `Inconel 718`, `17-4PH`) or **annealing** (`Ti6Al4V`).
- **HIP (Hot Isostatic Pressing):** Closes internal porosity for safety-/fatigue-critical parts (`aerospace`/`medical`/high-pressure manifolds).
- Specify NDT (`CT` / X-ray / dye penetrant) inside `extended` mode for critical internal channels and pressure boundaries.

## 5. EBM (Electron Beam Melting)

- Runs hot in **vacuum** (great for `Ti6Al4V` — very low residual stress!).
- **Thicker minimum walls**, rougher as-built surface (`Ra ~20–35 µm`), sintered cake powder must be **blasted out** — avoid tiny tortuous internal passages!

## 6. DED / LMD / WAAM (Directed Energy Deposition)

- Near-net-shape for **large parts** and **repair/cladding** onto existing forged/machined substrates.
- Coarse bead resolution → **high machining allowance** (`+2–6 mm/side` typical), thicker walls (`≥ 3–8 mm` depending on wire/powder). Always design as **hybrid additive + subtractive**!

## 7. Metal Binder Jetting

- High throughput, **no welded build-plate supports** during printing — requires **sintering shrinkage compensation (`~15–22%` isotropic/anisotropic!)** and **setter support** to prevent sag in the furnace!
- Avoid long unsupported cantilevers and extreme mass variations causing differential sintering warp.
- Check density/infiltration requirements (sintered-only vs. bronze-infiltrated vs. HIP).
