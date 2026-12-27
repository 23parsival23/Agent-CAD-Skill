# Fluid Flow Design Rules

- **Diffusers:** Keep half-angle **≤ 7–10°** to prevent flow separation and pressure loss.
- **Bends:** Prefer centerline radius **`R/D ≥ 1.5`** (avoid sharp mitered 90° turns where pressure drop or erosion matters).
- **Inlets & transitions:** Radiused/bellmouth inlets, smooth step-free transitions, avoid dead-water pockets that trap air, sludge, or corrosion media.
- **Cavitation check (liquids/pumps):** Verify `NPSH_A > NPSH_R + 0.5 m` across worst-case temperature (elevated fluid temperature raises vapor pressure `p_v` sharply!).
- **Pressure drop:** Sum friction (Darcy-Weisbach) + local loss coefficients (`ζ`) before selecting pump/blower.
