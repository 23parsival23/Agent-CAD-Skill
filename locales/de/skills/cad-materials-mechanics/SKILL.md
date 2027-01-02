---
name: cad-materials-mechanics
description: >-
  DIN-EN-Werkstoffauswahl (Ashby-Indizes, Temperatur, Korrosion, Tribologie),
  FKM-/Stabilitätsnachweis, VDI-2230-Schraubenverbindungen sowie Auslegung von
  Wellen, Lagern, Antriebselementen, Dichtungen, Federn und Linearachsen.
---

# Werkstoffe, Mechanik & Maschinenelemente *(Deutsche Spiegelung — SSOT ist Englisch)*

*Suite: v0.4.2 · Zuletzt aktualisiert: 2026-12-27*

Token-Regel: **Öffne NUR die einzelne Referenzdatei zum aktiven Bauteil.** Normdaten per CLI (`lookup_standard.py`) abfragen, nie ganze Tabellen einlesen.

## Ablauf

1. **Freischnitt zuerst:** Lastkollektiv (`K_A`, Spitzenlast, zyklisches `R`), Freiheitsgrade und Temperatur `T` klären.
2. **Werkstoffprüfung:** Aktuelle DIN-EN-Bezeichnung (kein St37/GG25), Größeneinfluss `d_eff`, `E(T)`/`R_p0,2(T)`, thermische Differenzdehnung `Δα`, Kontaktkorrosion und Tribologie (`GfT 7`).
3. **Deterministische Rechnung:** Skript in `core/scripts/calc/` ausführen; Normenausgabe und Auslastung `≤ 1,0` dokumentieren (`NOT_INSTALLED`/`UNVERIFIED_PLACEHOLDER` ehrlich melden).
4. **Parameter sperren:** Werte in `parameters.json` vor CAD-Start eintragen.
5. **Stabilität getrennt prüfen:** FKM schließt Knicken/Beulen aus!

## On-Demand-Lookup

| Auslöser | Datei |
| :--- | :--- |
| DIN-EN-Werkstoffe, Ashby, `d_eff`, Korrosion, Kunststoffe, FKV, Tribologie | [materials-selection-din.md](./references/materials-selection-din.md) |
| FKM 7. Aufl., FKM Nichtlinear (`pyLife`), Euler/Tetmajer-Knicken | [strength-fkm-buckling.md](./references/strength-fkm-buckling.md) |
| VDI 2230 Bl. 1 (R0–R13), Bl. 2, Flächenpressung `p_G` | [fasteners-vdi2230.md](./references/fasteners-vdi2230.md) |
| Zahnräder (ISO 6336), Riemen, Ketten, Spindeln, Kupplungen | [design-power-transmission.md](./references/design-power-transmission.md) |
| O-Ring (ISO 3601), Flachdichtungen, RWDR (DIN 3760), IP54–IP68 | [design-seals-gaskets.md](./references/design-seals-gaskets.md) |
| Federn (EN 13906), Sicherungsringe (DIN 471/472), Schnapphaken, Flexures | [design-springs-flexures.md](./references/design-springs-flexures.md) |
| Fest-/Loslager (ISO 281), Wellen (DIN 743), WNV, Linearführungen & Endlagen | [design-linear-axes-guides.md](./references/design-linear-axes-guides.md) |
