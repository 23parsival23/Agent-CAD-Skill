# Product Design Guidelines, Handbooks & CMF Reference

## 1. Foundational Handbooks & Manifestos

| Source | Scope | Practical CAD Takeaway |
| :--- | :--- | :--- |
| **Dieter Rams / Braun / Vitsœ** — *10 Principles for Good Design* | Timeless industrial design | Innovative, useful, aesthetic, understandable, unobtrusive, honest, long-lasting, thorough to the last detail, environmentally friendly, *as little design as possible*. |
| **Apple** — *Accessory Design Guidelines for Apple Devices* (`developer.apple.com/accessories/Accessory-Design-Guidelines.pdf`, public PDF) | Precision hardware & accessories | Tight, intentional gap & flush tolerances, clean material transitions, controlled surface finishes, repeatable coatings. *(Note: Apple's internal styling handbook is non-public; cite only the official public Accessory Design Guidelines.)* |
| **Teenage Engineering** — *Constraints as Aesthetic* | Honest technical design | Exposed standard fasteners, raw honest materials, high-contrast functional accents (e.g. signal orange on black), monospaced technical legends. |
| **VDI 2424 (2023)** — *Industrial Design* | German engineering + ID bridge | Connects VDI 2221 mechanical design with product semantics (clear visual distinction between structure, grip, control, and service access). |

## 2. Form, Proportions & Part Consolidation

- **Proportion Discipline:** Keep overall silhouette, component ratios, and wall/rib/bezel thicknesses harmonious within the part and across the assembly. Avoid arbitrary jumps in mass distribution or visual center of gravity.
- **Radius & Chamfer Hierarchy:** Define at most 3 coordinated edge families (e.g., **primary shell radius**, **secondary feature radius**, **edge break / chamfer**) instead of mixing unrelated radii randomly.
- **Smooth Blended Transitions:** Where geometry permits, blend adjacent bodies via fillets, chamfers, tapers, or lofted shoulders so shapes flow naturally into one another instead of colliding at raw 90° steps.
- **Gap, Flush & Shadow-Gap Rules:** Treat parting lines as intentional shadow gaps (typically `0.5–1.5 mm` in precision housings, `TYPICAL_STARTING_VALUE`) rather than leaving accidental flush seams that magnify assembly tolerances.
- **Part Consolidation (Merging):** Before accepting multi-part brackets, covers, or gussets, evaluate merging them into one part to eliminate fasteners, interfaces, misalignment, and visual clutter:
  - **Additive manufacturing (FDM, SLS, MJF, SLA, LPBF):** Near-total geometric freedom for organic, hollow, topology-optimized, consolidated single-piece designs. Check escape/drain holes and support access in `cad-dfx-manufacturing`.
  - **CNC machining / turning:** Merge only where tool reach, setup count, and stock-removal waste stay economical.
  - **Sheet metal:** Merge brackets into tabs/flanges if the flat pattern nests cleanly without collision.
  - **Injection molding / die casting:** Merge ribs, bosses, and snap features while respecting constant wall thickness, draft angles, and undercut limits.
- **Minimum-Effort / Maximum-Impact Ladder:** Always try cheap levers first:
  1. Unify radii/chamfers and align fastener rows/heads.
  2. Clean up proportions and remove visual noise / unused bosses.
  3. Add deliberate shadow gaps or edge breaks.
  4. Consolidate redundant parts/brackets.
  5. Upgrade finish/CMF spec (before proposing costly multi-part or tooling redesigns).

## 3. CMF (Color, Material, Finish) & Surface Standards

- **Color Specification:** Always specify physical references (`RAL`, `NCS`, or `Pantone`) plus gloss level (matte / satin / semi-gloss / gloss) rather than vague adjectives like "dark grey".
- **Mold & Texture Standards (Injection Molding / Tooling):**
  - **VDI 3400** (spark-eroded EDM matte scale, German/EU standard, `VDI 12` fine to `VDI 45` coarse; approximate rule: every `+6` VDI steps roughly doubles `Ra`).
  - **Typical Minimum Draft for VDI 3400 (`TYPICAL_STARTING_VALUE`):** `VDI 12–18`: ≥ `0.5°` | `VDI 21–27`: ≥ `1.0°` | `VDI 30–36`: ≥ `1.5°` | `VDI 39–45`: ≥ `2.0–3.0°`.
  - **Mold-Tech (MT-xxxxx)** and **SPI (A-1 to D-3)** may be referenced as cross-equivalents when working with international moldmakers.
- **Mandatory Safety Colors (`ISO 3864-1 / -4`, `ISO 7010`):**
  - **Red (`RAL 3001`):** Stop / prohibition / fire equipment (white contrast).
  - **Yellow (`RAL 1003`):** Warning (black contrast).
  - **Blue (`RAL 5005`):** Mandatory action (white contrast).
  - **Green (`RAL 6032`):** Safe condition / escape / OK (white contrast).
  - *Rule:* Brand or styling colors must never mimic or mask safety markings.
- **Haptics, Cleaning & Sustainability:** Check fingerprint visibility (avoid high-gloss on touch zones), glare on operator panels, dirt traps (prefer cleanable inner radii in hygienic/field contexts), mono-material recyclability, and low-VOC/uncoated finishes where compatible with `circular-modular` or cost goals.
