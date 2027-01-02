---
name: cad-engineering-bom
description: >-
  Erstellt ausführliche technische Stücklisten (BOM) inklusive
  Make-or-Buy-Klassifizierung, Losgrößen- und Kostentreiber-Analyse,
  Quellen-/Lieferzeitrisiko-Bewertung und optionalem Kosten-Roll-up aus
  nutzerseitig gepflegten Preisen (erfindet niemals Preise).
---

# CAD-Engineering-BOM, Kosten- & Quellenanalyse (`/cad-engineering-bom`) *(Deutsche Spiegelung — SSOT ist Englisch)*

*Suite: v0.4.4 · Zuletzt aktualisiert: 2026-12-27*

Token-Regel: **Nutze `build_bom.py` für die Zusammenrechnung und öffne `bom-cost-sourcing.md` nur bei Bedarf.** Reine Ingenieursbegriffe nutzen (kein PDM/PLM-Nummernsystem).

## Grundregeln

1. **Keine erfundenen Preise:** Numerische Gesamtkosten **nur** aus ausdrücklich bereitgestellten Nutzerpreisen/Angeboten berechnen (`unit_cost`). Sonst qualitative Klassen (`LOW` | `MEDIUM` | `HIGH` | `UNVERIFIED`).
2. **Klare Make-or-Buy-Trennung:** Eigenfertigung (`make`), Kaufteile (`buy`) und Normteile (`standard`).
3. **Quellen- & Lieferkettenrisiko:** Single-Source-Teile, lange Lieferzeiten, MOQ, Toleranz-Kostentreiber und `UNVERIFIED`-Positionen offen markieren.
4. **Abgleich gegen STEP:** Bei vorhandenen Baugruppen Stückzahlen gegen `inspect_step_tree.py` plausibilisieren.

## Ablauf

1. Positionen aus `inspect_step_tree.py`, Baugruppe, `parameters.json` oder `design-brief.yaml` sammeln.
2. Je Position Kategorie, Material, Verfahren, Masse, Menge, `sourcing_tier`, `lead_time_risk` und `cost_band` (bzw. `unit_cost`) zuordnen.
3. `python3 core/scripts/release/build_bom.py --input <bom.json> --out-dir <dir>` ausführen → erzeugt `BOM.json`, `BOM.csv`, `BOM.md`.
4. Kurzbericht ergänzen: **Top-3-Kostentreiber**, **größte Quellenrisiken**, **Make-vs-Buy-Hebel** und **Vereinheitlichungspotenzial**.

## On-Demand-Lookup

| Auslöser | Datei |
| :--- | :--- |
| BOM-JSON-Schema, Kostentreiber-Checkliste, Quellenrisiko-Stufen | [bom-cost-sourcing.md](./references/bom-cost-sourcing.md) |
