---
name: cad-simulation-fem
description: >-
  Strukturmechanische FEM-Workflows: Defeaturing, quadratische Vernetzung (Gmsh),
  realistische Randbedingungen/Kontakte (CalculiX), Netzkonvergenz,
  Singularitäten-Diagnose, Handrechnungs-Abgleich und Ermüdung (pyLife).
---

# Strukturmechanische Simulation (FEM) *(Deutsche Spiegelung — SSOT ist Englisch)*

*Suite: v0.4.4 · Zuletzt aktualisiert: 2027-01-02*

Token-Regel: **Öffne NUR die relevante Referenzdatei.** Solver-Logs nie komplett in den Kontext dumpen.

## 6-Schritt-Pflichtworkflow

1. **Handrechnung zuerst** (`cad-materials-mechanics`).
2. **Defeaturing:** Kosmetik entfernen, Kraftfluss-/Kerbradien behalten.
3. **Quadratische Elemente (`Gmsh`):** `C3D10`/`C3D20R` — niemals `C3D4` für Spannungsnachweise! ≥ 2–3 Elemente durch tragende Wände, ≥ 6 entlang 90°-Kerbrundung.
4. **Realistische Lagerung & Kontakte** (`*PRE-TENSION SECTION`, Reibkontakt).
5. **Konvergenz (`< 5%`) & Singularitäten-Trennung.**
6. **Gleichgewicht (`< 0,5%`) & Handrechnungs-Abgleich (`±25%`).**

## On-Demand-Lookup

| Auslöser | Datei |
| :--- | :--- |
| Defeaturing, Gmsh-Netzregeln, Kontakte, Schraubenvorspannung | [fem-preprocessing-meshing.md](./references/fem-preprocessing-meshing.md) |
| Netzkonvergenz, Singularitäten, Gleichgewicht, Handrechnungs-Abgleich | [fem-validation-singularities.md](./references/fem-validation-singularities.md) |
| CalculiX 2.24, Code_Aster, Elmer FEM, FEniCSx, Bosch pyLife | [solver-backends-fem.md](./references/solver-backends-fem.md) |
| 3D-Druck-/Kunststoff-FEM: Anisotropie (`σ_z`/`σ_1`/Tsai-Wu/`ε_1`), Kriechen `E_c`, Ermüdung, Schrauben | [fem-polymer-additive.md](./references/fem-polymer-additive.md) |
| Dynamische FEM: Modal, Pre-Stressed, FRF/PSD, Implizit/Explizit (CFL), reale Dämpfung `ζ` | [fem-dynamics-vibration.md](./references/fem-dynamics-vibration.md) |
| Post-Processing, Von-Mises vs. Hauptspannungen, 4 goldene Plot-Regeln, 7-Punkte-Kurznachweis | [fem-postprocessing-report.md](./references/fem-postprocessing-report.md) |
