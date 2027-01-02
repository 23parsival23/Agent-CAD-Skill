---
name: cad-engineering
description: >-
  Orchestriert die durchgängige mechanische CAD-Konstruktion nach VDI 2221:2019,
  VDI/VDE 2206:2021, frei wählbaren Autonomie-Profilen, verpflichtender
  Abschlussprüfung (Measure-then-Claim) und kompaktem Release-Review-Paket.
---

# CAD-Engineering-Orchestrator *(Deutsche Spiegelung — SSOT ist Englisch)*

*Suite: v0.4.2 · Zuletzt aktualisiert: 2027-01-02*

Token-Regel: **Lies NUR die einzelne Referenzdatei oder Skriptausgabe, die gerade benötigt wird.** Lade niemals alle Referenzen oder Normtabellen auf einmal in den Kontext.

## Grundregeln

1. **Keine Geometrie ohne Pflichtenheft:** Lasten, Umgebung, Werkstoffgrenzen, Verfahren, Stückzahl, Einheiten (`mm`, `Z-up`) und Schnittstellen vor dem Modellieren in `design-brief.yaml` festhalten.
2. **Berechnung vor Modellierung:** Tragende Querschnitte deterministisch berechnen und in `parameters.json` fixieren.
3. **Reine Ingenieursbegriffe:** Nur Objektbezeichnungen (`Halter`, `Winkel`, `Platte`, `Gehäuse`, `Flansch`, `Welle`, `Distanzhülse`). **Kein PDM/PLM** in diesem Skill.
4. **Konfigurierbare Autonomie (`cad-profile.yaml`):** Default `autonomy_profile: balanced`, `depth_profile: standard`.
5. **Pflicht-Endprüfung (*Measure-then-Claim*):** Führe **immer** Gate 4 vor jeder Fertigmeldung aus — auch im Modus `autonomous`. Keine Abschlussmeldung mit offenem `FAIL`.
6. **`work/` vs. `release/`:** In `work/` frei iterieren; vor Überschreiben von `release/` Nutzerfreigabe einholen.
7. **Anti-Halluzination:** Fehlende Katalog-/Normmaße explizit als `UNVERIFIED` markieren.

## Gate-Ablauf (VDI 2221 / 2206)

1. **Gate 0 — Klären:** `design-brief.yaml`, `CAD_STATE.md` und einmalige MCP-Capability-Discovery.
2. **Gate 1 — Konzipieren:** Forderungen (`F`) vs. Wünsche (`W`), 2–3 Konzepte (VDI 2225), Kurz-DFMEA (`AP Hoch` bei `B = 9–10` sperrt).
3. **Gate 2 — Analytisches Auslegen:** `cad-materials-mechanics` (und bei Thermik/Fluid `cad-cfd-thermal`).
4. **Gate 3 — Parametrisches CAD & DFM:** `cad-parametric-rms` und `cad-dfx-manufacturing`.
5. **Gate 4 — Pflicht-Endprüfung & Release-Paket:** Geometrie-/Mesh-Check, Soll/Ist-Tabelle, Multi-View + Schnittansichten, GPS-Prüfung (`cad-drawing-gps`), `verification-report.md`, `release-review-package.md` und SHA-256-Manifest.

## On-Demand-Lookup

| Auslöser | Datei |
| :--- | :--- |
| Gate-Artefakte, VDI 2221/2206, SGE-Variationsarten | [vdi2221-gate-workflow.md](./references/vdi2221-gate-workflow.md) |
| Funktionsstruktur, Morphologie, TRIZ, Bionik, DFMEA (AP), VDI 2225 | [innovation-risk-methods.md](./references/innovation-risk-methods.md) |
| Autonomie-Modi, `depth_profile`, Circuit Breaker, `CAD_STATE.md` | [autonomy-profiles.md](./references/autonomy-profiles.md) |
| Measure-then-Claim, Multi-View-/Schnitt-Check, Release-Paket | [verification-visual.md](./references/verification-visual.md) |

## Fach-Skills (bei Bedarf direkt aktivieren)

- Werkstoffe, FKM, Knicken, VDI 2230, Maschinenelemente → `cad-materials-mechanics`
- RMS-Modellierung, TNP-Hygiene, SolidCraft/MCP, Motoren/Kabelschlepp/Achsen/Gestelle → `cad-parametric-rms`
- ISO-GPS (2026), Passungen, Toleranzketten, Zeichnungen → `cad-drawing-gps`
- FEM-Vernetzung/CalculiX/Konvergenz/Singularitäten/Polymer-AM → `cad-simulation-fem`
- Thermik, ISO 13732-1, Manifolds, Kühlung, OpenFOAM → `cad-cfd-thermal`
- DFM (Spanen/EDM/AM/Blech/Guss/Schweißen/Oberfläche), DfA, ESPR, Kosten → `cad-dfx-manufacturing`
- Technische Stückliste (BOM), Make-or-Buy & Quellenrisiken → `cad-engineering-bom`
- Produktdesign-Review, CMF, 17 Stil-Presets & Bauteilverschmelzung → `cad-product-design`

> **Unabhängiges Audit:** `cad-engineering-audit` ist **kein** Teil des Bau-Ablaufs von `cad-engineering` — es sitzt auf derselben Ebene als eigener, lesender Prüf-Orchestrator (`/cad-engineering-audit`).

> **Haftungshinweis:** Unterstützt Konstruktionsabläufe innerhalb der genannten Normengrenzen; ersetzt **niemals** die verantwortliche Ingenieurfreigabe sicherheitskritischer Produkte.
