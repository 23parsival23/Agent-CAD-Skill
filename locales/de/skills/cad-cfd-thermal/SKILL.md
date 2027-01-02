---
name: cad-cfd-thermal
description: >-
  1D-Thermo- und Fluidauslegung (VDI-Wärmeatlas, CoolProp, Strahlung,
  Druckverlust, Kavitation/NPSH, ISO 13732-1 Berührungstemperatur), Kühlplatten,
  Steuerblöcke/Manifolds und OpenFOAM/foamlib-Workflows.
---

# Thermomanagement, Fluidtechnik & CFD *(Deutsche Spiegelung — SSOT ist Englisch)*

*Suite: v0.4.4 · Zuletzt aktualisiert: 2026-12-27*

Token-Regel: **Öffne NUR die relevante Referenzdatei.** 1D-Auslegung immer vor 3D-CFD.

## Ablauf

1. **Energie- & Strömungsbilanz zuerst:** Reale Stoffwerte bei Betriebstemperatur (`CoolProp`).
2. **Strahlung & Berührungsschutz (`DIN EN ISO 13732-1`):** Metall bei kurzzeitigem Kontakt typ. `≤ 60–65 °C`, sonst Schutz oder `W017`.
3. **Wärmedehnung prüfen:** `Δα·L·ΔT` bei Lagersitzen und langen Achsen.
4. **3D-CFD dependency-aware:** `checkMesh` (`non-orth < 70°`, `skew < 4`), `y+`-Ziel, Massenbilanz `< 0,1%`.

## On-Demand-Lookup

| Auslöser | Datei |
| :--- | :--- |
| VDI-Wärmeatlas, Konvektion, Strahlung, Rippen, `ISO 13732-1` | [thermal-analytic-vdi.md](./references/thermal-analytic-vdi.md) |
| Diffusoren, Krümmer (`R/D ≥ 1,5`), Druckverlust, NPSH-Kavitation | [fluid-design-rules.md](./references/fluid-design-rules.md) |
| Hydraulik-/Pneumatik-Blöcke, Anschlüsse (ISO 228/6149/NPT), Vakuum | [design-fluid-manifolds.md](./references/design-fluid-manifolds.md) |
| Luftkühlung, Filter, Kaltplatten, Leckageschutz, thermische Trennung | [design-thermal-cooling.md](./references/design-thermal-cooling.md) |
| OpenFOAM / `foamlib`, `checkMesh`, `y+`, `preCICE` | [openfoam-automation.md](./references/openfoam-automation.md) |
