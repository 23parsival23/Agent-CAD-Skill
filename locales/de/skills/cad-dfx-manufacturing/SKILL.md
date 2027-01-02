---
name: cad-dfx-manufacturing
description: >-
  DFM-Prüfung für Fertigungsverfahren (ausführlich: bestimmte & unbestimmte
  Schneide, Erodieren/EDM, Polymer- & Metall-AM; plus Blech, Guss, Spritzguss,
  Schweißen/Fügen, Oberfläche/Wärmebehandlung, Prozessketten, Holz/ECAD),
  DfA/Wartung, ESPR/DPP und qualitatives Kosten-Scoring.
---

# DfX & Fertigungsgerechtes Konstruieren *(Deutsche Spiegelung — SSOT ist Englisch)*

*Suite: v0.4.4 · Zuletzt aktualisiert: 2027-01-02*

Token-Regel: **Öffne NUR die DFM-Referenz(en) des aktiven Fertigungsverfahrens.** Presets gezielt über `lookup_preset.py` abfragen.

## Ablauf

1. Verfahren, Werkstoff, Losgröße und Toleranzziel prüfen.
2. Passendes `dfm-*.md` laden und mit Preset-Startwerten vergleichen.
3. Bei ≥ 2 Fertigungsstufen `process-chains.md` für Aufmaße und Bezugssysteme öffnen.
4. Qualitatives Kosten-/Losgrößen-Scoring (keine erfundenen Preise!) und DfA-/Service-Check.
5. Kompakte DFM-Ampel (`GREEN` / `AMBER` / `RED`) ausgeben.

## On-Demand-Lookup

| Verfahren / Thema | Datei |
| :--- | :--- |
| **Bestimmte Schneide** (Fräsen, Drehen, Bohren, Reiben, Gewinden, Räumen, DIN 509/76) | [dfm-machining-defined.md](./references/dfm-machining-defined.md) |
| **Unbestimmte Schneide** (Schleifen, Honen, Läppen, Superfinishen, Gleitschleifen, Strahlen) | [dfm-machining-undefined.md](./references/dfm-machining-undefined.md) |
| **Erodieren (EDM)** (Draht-, Senk-, Startlocherodieren, weiße Schicht, VDI 3400) | [dfm-edm.md](./references/dfm-edm.md) |
| **Additive Fertigung: Polymer** (FDM/FFF, SLA/MSLA/DLP, SLS, MJF, PolyJet) | [dfm-additive-polymer.md](./references/dfm-additive-polymer.md) |
| **Additive Fertigung: Metall** (LPBF/SLM/DMLS, EBM, DED/WAAM, Binder Jetting, Nacharbeit) | [dfm-additive-metal.md](./references/dfm-additive-metal.md) |
| **Blech & 2D-Trennen** (Abkanten, K-Faktor, Freischnitte, Laser/Wasserstrahl, DXF-Layer) | [dfm-sheetmetal-cutting.md](./references/dfm-sheetmetal-cutting.md) |
| **Gießen** (Sand-, Kokillen-, Druck-, Feinguss; Heuvers, Chvorinov, ISO 8062-3) | [dfm-casting.md](./references/dfm-casting.md) |
| **Spritzguss** (ISO 20457 / DIN 16742, Wandstärken, Rippen, Dome, Schrägen) | [dfm-injection-molding.md](./references/dfm-injection-molding.md) |
| **Schweißen & Fügen** (ISO 5817:2023, ISO 10042, ISO 13920, ISO 2553, Kleben, Löten) | [dfm-welding-joining.md](./references/dfm-welding-joining.md) |
| **Oberfläche & Wärmebehandlung** (Eloxieren, Härten, Nitrieren, Pulver, Maskierung, Aufmaß) | [dfm-surface-heat-treatment.md](./references/dfm-surface-heat-treatment.md) |
| **Hybride Prozessketten** (Stufenfolge, Aufmaße, Bezugssystem-Kontinuität) | [process-chains.md](./references/process-chains.md) |
| **2.5D-Holz & ECAD↔MCAD** (Dogbones, reale Plattenstärke, KiCad-STEP, Keep-Outs) | [dfm-wood-ecad.md](./references/dfm-wood-ecad.md) |
| **DfA, Wartung (DIN 31051), VDI 2243, ESPR/DPP & Kosten-Scoring** | [dfa-maintenance-espr-cost.md](./references/dfa-maintenance-espr-cost.md) |
