# FEM für 3D-gedruckte & Kunststoff-Bauteile (Anisotropie, Kriechen, Ermüdung & Schrauben)

> Alle Zahlenwerte sind `TYPICAL_STARTING_VALUE` — gegen Filament-/Harz-Datenblatt, Druckrichtung, Temperatur und Prototyp-Tests prüfen.

## 1. Versagenskriterien & Post-Processing nach AM-Verfahren

Bei 3D-gedruckten Kunststoffen reicht die **Von-Mises-Spannung (`σ_v`)** allein fast nie aus, da sie **Schicht-Anisotropie** und **Zug-/Druck-Unterschiede** ausblendet.

| Verfahren / Werkstoffklasse | Empfohlener Ergebnis-Plot | Typisches Versagen |
| :--- | :--- | :--- |
| **FDM — spröde (`PLA`, CF-Blends)** | Normalspannung **`σ_z`** + **`σ_1`** (oder **Tsai-Wu** `> 1,0`) | Delamination, Sprödbruch |
| **FDM — zäh (`PETG`, `ABS`, `ASA`, `PA`)** | Normalspannung **`σ_z`** + Hauptdehnung **`ε_1`** (oder **Tsai-Wu**) | Delamination, Fließen / Crazing |
| **SLA / DLP (Standard-/Tough-Resin)** | **`σ_1`** gedeckelt auf Zugfestigkeit (nahezu isotrop) | Sprödbruch |
| **SLS / MJF (`PA12`, `PA11`)** | **`σ_1`** oder **`ε_1`** (weitgehend isotrop) | Rissbildung bei Zug |
| **TPU / Elastomere** | **`ε_1`** + **Verformungsplot 1:1** | Funktionsverlust durch Verformung |

### Praxisregeln für FDM
1. **Z-Achse exakt ausrichten:** Senkrecht zu den späteren Druckschichten.
2. **Infill berücksichtigen:** Standard-Volumen-FEM rechnet mit `100 %` Vollmaterial. Bei Teil-Infill (z. B. `25 %` + 3 Wandlinien) als Shell modellieren oder Sicherheitsfaktor erhöhen (`S ≥ 2,5–3,0`).
3. **Pragmatischer Fallback:** Ohne orthotrope Materialkarte **`σ_1`** plotten und die Legende konservativ auf die schwächere **Z-Schichtfestigkeit** (oft nur `40–60 %` der XY-Datenblatt-Zugfestigkeit) kappen.

## 2. Kriechen & Dauerlast (Kriechmodul-Methode)

Linear-statische FEM hat keine Zeitachse → für Dauerlasten Materialkopie mit reduziertem **Kriechmodul (`E_c`)** nutzen (`~23 °C`, Vollmaterial, `TYPICAL_STARTING_VALUE`):

| Werkstoff | Kriechneigung | `E_c` (% vom Datenblatt-`E`) | Zul. Dauer-Zugspannung (% von `R_m`) | Empfohlene Grenzdehnung `ε_zul` |
| :--- | :--- | :---: | :---: | :---: |
| **`PLA`** | **Sehr hoch (kritisch)** | `20–35 %` | max. `15–20 %` (oft `< 8 MPa`) | `≤ 0,5 %` |
| **`PETG`** | Mittel | `40–55 %` | `25–35 %` | `≤ 0,8–1,0 %` |
| **`ABS` / `ASA`** | Gering–mittel | `50–65 %` | `30–40 %` | `≤ 1,0–1,5 %` |

- **Temperatur-Einbruch:** `PLA` verliert ab ca. `40–45 °C` nahezu seine gesamte Dauerfestigkeit.
- **Z-Dauerlast:** Wirkt die Dauerlast quer zu den Druckschichten (`σ_z`), zulässige Spannung nochmals halbieren.

## 3. Zyklische Ermüdung & Selbsterwärmung

- **XY** (`σ_1` / `σ_v` gegen XY-Wöhlerlinie) und **Z** (`σ_z` gegen abgeminderte Z-Wöhlerlinie) **getrennt** bewerten.
- **Palmgren-Miner** wegen FDM-Streuung konservativ auf **`D = 0,3–0,5`** begrenzen (statt `1,0`).
- **Selbsterwärmung:** Bei Anregung **`> 10 Hz`** und zyklischer Dehnungsamplitude **`> 0,15–0,20 %`** Einsatztemperatur pauschal `+10–15 K` erhöhen oder Thermografie am Prototyp planen.

## 4. Kunststoff-Schraubverbindungen in FEM (4 Schritte)

1. **Split Face:** Auf der Vorderseite eine ringförmige Teilfläche mit dem exakten Unterlegscheiben-Außendurchmesser anlegen.
2. **Drucklager hinten:** Rückseite als **Compression-Only Support** (bzw. reibungsfrei) definieren, damit die Zugseite realistisch abheben kann.
3. **Klemm-/Schraubenlast:** `Fixed Support` **ausschließlich** auf der Scheiben-Ringfläche (Screening) oder **Bolt Connector / `*PRE-TENSION SECTION`**.
4. **Bohrungsinnenseite:** Frei lassen bei Reibschluss; zylindrisches/Pin-Lager (axial frei) nur bei Pass-/Scherbelastung.
- **Lokaler Check:** Druckspannung **`σ_3`** unter der Scheibenfläche prüfen.
- **Heat-Set Inserts:** Gewinde nicht ausmodellieren → vereinfachter Messingzylinder (Bonded) oder gleichmäßige Krafteinleitung über die Mantelfläche.

## 5. Konstruktive Absicherung gegen Kriechen & Losdrehen

- **Metall-Stützhülsen (*Compression Limiter*, Goldstandard):** Metall-auf-Metall-Kraftfluss, Kunststoff wird nicht zerdrückt.
- **Große Karosseriescheiben (`DIN 9021`):** Senken die lokale Flächenpressung deutlich.
- **Tellerfedern (`DIN 2093`):** Halten Vorspannkraft beim Relaxieren *(Federringe `DIN 127` sind wirkungslos!)*.
- **Formschluss statt Reibschluss:** Anschläge/Passstifte nehmen Querkräfte auf.
- **Slicer-Modifier:** `100 %` Infill (oder `5–6` Wandlinien) im gesamten Scheibenbereich.
- **Warnung vor flüssiger Schraubensicherung (z. B. Loctite):** Viele anaerobe Sicherungen lösen bei **`ABS`, `ASA` und `PC`** Spannungsrisskorrosion aus — besser `DIN 985` oder explizit kunststoffverträgliche Produkte nutzen!
