# DIN EN Material Selection & Blind-Spot Checks

## Current Standard Designations (Never Use Obsolete St37 / GG25 / ISO 10088)

- **Structural steels:** `DIN EN 10025` (e.g., `S235JR`, `S355J2+N`, 1.0038 / 1.0577).
- **Quenched & tempered / bearing steels:** `DIN EN ISO 683` (replaces `EN 10083`, e.g., `42CrMo4` / `1.7225`, `100Cr6` / `1.3505`).
- **Stainless steels:** `DIN EN 10088` (e.g., `1.4301` / `X5CrNi18-10`, `1.4404` / `X2CrNiMo17-12-2`, `1.4571`).
- **Cast irons:** `DIN EN 1561` (`EN-GJL`), `DIN EN 1563` (`EN-GJS-400-15`), `DIN EN 1564` (ADI).
- **Aluminum:** `DIN EN 573` wrought (`EN AW-6061`, `EN AW-6082`, `EN AW-7075-T6`), `DIN EN 1706` cast (`EN AC-42100 T6`).
- **Copper alloys:** `EN 1652` (e.g., `CuZn37` / `CW508L`).
- **Composites:** `VDI 2014` (orthotropic fiber orientation, laminate sequence, matrix temperature).

## Ashby Selection Indices

- Minimum mass, stiff beam: $M = E^{1/2} / \rho$
- Minimum mass, stiff plate: $M = E^{1/3} / \rho$
- Minimum mass, strong tie: $M = R_{p0.2} / \rho$
- Minimal thermal distortion: $M = \lambda / \alpha$

## Four Mandatory Blind-Spot Checks

1. **Size effect (`d_eff`):** Yield/tensile strength drops for thick cross-sections (`DIN EN ISO 683`, `DIN 743-3:2024-07`).
2. **Temperature & Polymers:** Account for `R_p0.2(T)` and `E(T)`. Never model polymers as "soft steel" — check creep, moisture uptake (`PA66`), and `T_g`.
3. **Thermal mismatch & galvanic corrosion:** Compute $\Delta D = D \cdot \Delta\alpha \cdot \Delta T$ for mixed-metal fits (e.g., steel bearing in aluminum housing!). Check electrochemical potential pairing (`DIN EN ISO 8044`, `DIN EN ISO 12944-2` C1–C5/CX).
4. **Tribology (`GfT Worksheet 7`):** For sliding pairs define base body, counter body, lubricant/interfacial medium, and environment; screen adhesion, abrasion, fatigue, and tribo-oxidation.
