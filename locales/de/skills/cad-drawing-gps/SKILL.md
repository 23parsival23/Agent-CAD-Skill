---
name: cad-drawing-gps
description: >-
  Spezifiziert ISO-GPS (Stand 2026: ISO 2768:2026, ISO 22081, DIN 2769,
  ISO 14405-1:2026, ISO 5459:2024, ISO 21920), ISO-286-Passungen, Toleranzketten
  (Worst-Case, RSS, Monte Carlo) und 2D/3D-Zeichnungsprüfungen.
---

# Technisches Zeichnen, Toleranzen & ISO-GPS (2026) *(Deutsche Spiegelung — SSOT ist Englisch)*

*Suite: v0.4.4 · Zuletzt aktualisiert: 2026-12-27*

Token-Regel: **Öffne NUR die relevante Referenzdatei.** Toleranztabellen per Python-Skript abfragen.

## Ablauf

1. **Toleranzsystem explizit datieren:** Standard `ISO 8015 | ISO 2768:2026-m | ISO 22081` mit Bezugssystem `[A|B|C]` (oder `DIN 2769`). Altbestand nur datiert als `ISO 2768-mK (1989)`!
2. **3-2-1-Bezugssystem (`DIN EN ISO 5459:2024`):** Funktions-, fertigungs- und prüfgerecht.
3. **Größen- vs. Nichtgrößenmaße (`ISO 14405-1:2026-05` / `-2`):** Abstände/Positionen über TED + `ISO 1101`, nicht `±`!
4. **Oberfläche (`DIN EN ISO 21920`):** Keine veralteten `ISO 1302`/N-Klassen/`λ_c`.
5. **Toleranzkette berechnen:** `tolerance_stackup.py` vor teurer Toleranzeinengung ausführen.

## On-Demand-Lookup

| Auslöser | Datei |
| :--- | :--- |
| ISO 8015, ISO 1101, ISO 5459:2024, ISO 14405, ISO 2692, ISO 14253-1 | [iso-gps-core-2026.md](./references/iso-gps-core-2026.md) |
| Migration `ISO 2768` → `ISO 2768:2026` + `ISO 22081` + `DIN 2769`; Guss/Kunststoff/Schweißen | [general-tolerances-2026.md](./references/general-tolerances-2026.md) |
| Rauheit `DIN EN ISO 21920-1/-2/-3` | [surface-iso21920.md](./references/surface-iso21920.md) |
| 2D-Ansichten (DIN ISO 128 Methode E), Schriftkopf (ISO 7200), Checkliste | [drawing-standards-hoischen.md](./references/drawing-standards-hoischen.md) |
