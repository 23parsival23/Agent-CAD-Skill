# DfA, Maintenance (`DIN 31051`), Sustainability (`ESPR`) & Cost Scoring

## Design for Assembly & Service (`Boothroyd/Dewhurst`, `DIN 31051`)

- **Part count & standardization:** Consolidate redundant brackets/spacers where manufacturable; standardize screw drives/sizes.
- **Top-down assembly:** Prefer vertical insertion without flipping the assembly.
- **Poka-Yoke:** Asymmetric bolt patterns or locating pins prevent reversed assembly.
- **Tool & hand clearance:** Verify hex-key, Torx, socket, and wrench swing envelopes in CAD — no trapped fasteners!
- **Maintainability (`DIN 31051`):** Wear parts (seals, bearings, filters, belts, wipers) must be replaceable without full teardown. Place grease nipples, drains, drip trays, and nameplates on accessible faces.

## Qualitative Cost & Make-or-Buy Scoring (Default — No Invented Prices!)

Rate each candidate process/design `GREEN` / `AMBER` / `RED` across:
1. **Batch-size fit:** Proto (`1–10`) → AM / 3-axis CNC / laser-bend; Medium (`50–1,000`) → casting + CNC / die-cut / multi-setup CNC; High (`10k+`) → injection mold / die cast / progressive stamp.
2. **Setup & tooling burden:** Count setups, custom fixtures, EDM electrodes, mold slides, and heat/coat batch trips.
3. **Tolerance cost cliffs:** Flag every unnecessary `< ±0.05 mm` or `Ra < 0.8 µm`.
4. **Make-or-Buy:** Prefer catalog standard parts (bearings, bushings, clamps, motor mounts, hinges, DIN fasteners) over custom-machined equivalents.
- *Optional parametric cost estimate:* Compute rough indicators **only** when the user supplies editable rates in `core/presets/costs/`. Never invent currency prices.

## Circularity & Digital Product Pass (`VDI 2243`, `ESPR (EU) 2024/1781`)

- Favor mono-material designs, detachable joints over permanent adhesives, and labeled polymers.
- In `extended` mode, generate `dpp_manifest.py` metadata (materials, mass, estimated PCF per `ISO 14067` placeholder, disassembly steps, AAS/IEC 61406 compatibility).
