# Design Scorecard, Option Template & 17 Archetype Presets

## 1. Product Design Scorecard (1–5 Scale)

| Dimension | 1 (Poor) | 3 (Acceptable) | 5 (Excellent) |
| :--- | :--- | :--- | :--- |
| **Proportions & Silhouette** | Awkward, unbalanced, top-heavy | Functional, neutral massing | Harmonious, intentional, poised in all views |
| **Form Flow & Radii Hierarchy** | Arbitrary mixed radii, raw intersections | Mostly consistent edges | Cohesive 2–3 radius family; smooth blended transitions |
| **Gap, Flush & Parting Lines** | Accidental seams magnify tolerances | Standard clearance seams | Intentional shadow gaps / crisp flushness |
| **Part Consolidation & Economy** | Redundant brackets/fasteners | Reasonable split for process | Optimal merged geometry for chosen process (incl. AM freedom) |
| **Semantics & Affordance** | Unclear grips, buttons, or access | Basic labeling/clarity | Self-explanatory interaction, obvious service points (`VDI 2424`) |
| **CMF, Haptics & Cleanability** | Glossy touch zones, dirt traps | Standard industrial finish | Tactile, low-glare, durable, cleanable, honest materials |
| **Archetype / Brand Consistency** | Clashing styles | Mostly fits target context | Unmistakable fit with selected design-language preset |

## 2. Deliverable Template (`product-design-review.md`)

1. **Context & Selected Preset:** Preset name, target process, environment, key constraint.
2. **Strengths to Keep:** 2–4 concrete positive qualities already present.
3. **Current Scorecard:** Table with 1–5 ratings + 1-line evidence per row.
4. **Options (A / B / C):**
   - **Option A (Minimum Effort / Low Cost):** Fast wins (radii, alignment, seam cleanup, basic finish).
   - **Option B (Balanced / Premium):** Proportions, blended transitions, targeted part merging, refined CMF.
   - **Option C (Signature Redesign):** Full archetype expression, advanced consolidation (e.g., AM or molded enclosure).
   - For each option include:
     - **Form & CMF Changes** (in plain words)
     - **Consolidation / Transition Notes** (what gets merged or blended + process feasibility)
     - **Conflict Check (`DFM` / `Mechanics` / `BOM`):** honest cost, draft, tooling, strength, or thermal impact
     - **Optional Visuals:** Concept image (tagged **`CONCEPT_ONLY`**) and/or dimensioned sketch / SVG view
5. **Operator Selection Box:**
   ```text
   Selection: [ A | B | C ]
   Preset override (optional): [ keep | <preset-id> ]
   Part consolidation: [ yes | no | only low-cost ]
   Optional visuals requested: [ none | concept image (CONCEPT_ONLY) | sketch/SVG ]
   ```

## 3. All 17 Design-Language Presets (`core/presets/design-languages/`)

Load **one** preset at a time via:
`python3 core/scripts/release/lookup_preset.py --category design-languages --name <preset-id>`

### Classics & Core Industrial (4)
- `rams-minimal` — Dieter Rams / Braun / Vitsœ: quiet, timeless, honest, minimal.
- `apple-precision` — Apple Accessory Design Guidelines: monolithic precision, tight gaps, bead-blasted aluminum.
- `te-industrial-honest` — Teenage Engineering: exposed hardware, raw honesty, high-contrast functional accents.
- `german-machine-tool` — Festo / Trumpf / machine tools: structured neutral frame, clear control & service zones.

### Industry, Lab & Special Tech (5)
- `medtech-hygienic` — Siemens Healthineers / Dräger: seamless cleanability, soft inner radii, off-white/light grey, clear patient/operator coding.
- `swiss-precision-instrument` — Leica / Mettler Toledo / Rohde & Schwarz: fine-mechanical knurling, engraved scales, low-glare dark finishes.
- `rugged-field-ready` — Hilti / Fluke / Pelican: elastomer bumpers, stiffening/grip ribs, sealed caps, high-visibility accents.
- `friendly-cobot` — Franka Robotics / KUKA LBR iiwa: organic curves, pinch-free seams, calm subtle light cues.
- `aerospace-lightweight` — Drones / high-performance mechanics: topology-optimized load paths, milled ribs or carbon.

### Manufacturing & Circular Economy (2)
- `circular-modular` — Fairphone / Framework: unpainted mono-materials, uniform standard screws, molded recycling codes, modular swap bays.
- `sheet-metal-utilitarian` — Tooling-free enclosures: bent sheet metal, visible bend radii/reliefs, PEM nuts, functional vent patterns.

### Consumer, Domestic & Materiality (3)
- `soft-domestic` — Sonos / Bang & Olufsen / Muji: textiles, warm matte polymers, wood, hidden LEDs behind fabric/diffusers.
- `craft-heritage` — La Marzocco / Rimowa: solid brass, brushed stainless, leather, heavy tactile switches, honest patina.
- `transparent-exposed` — Nothing / Clear-Tech: translucent shells, clean PCB layout, deliberate cable routing as visual feature.

### Expressive & Dynamic (3)
- `faceted-stealth` — Modern powertools / drones / e-mobility: crisp chamfers, polygonal facets, matte dark surfaces, visible cooling fins.
- `retro-instrument-80s` — Cassette futurism: sloped consoles, warm grey/beige, tactile toggle switches, recessed displays.
- `automotive-sculptural` — E-mobility / high-end appliances: taut surfacing, crisp character & light lines, flush transitions.
