# FEM-Post-Processing, Plot-Auswahl & Kurznachweis

## 1. Von-Mises (`σ_v`) vs. Hauptspannungen (`σ_1`, `σ_3`)

| Kriterium | Von-Mises (`σ_v`) | Hauptspannungen (`σ_1`, `σ_3`) |
| :--- | :--- | :--- |
| **Einsatzbereich** | **Duktile Metalle** (Stahl, Alu, Ti) | **Spröde Werkstoffe** (Guss, Keramik, **viele Kunststoffe**), Schweißnähte, Ermüdung |
| **Zug vs. Druck** | Nicht unterscheidbar (immer `≥ 0`) | Erhalten (`+` Zug, `−` Druck) |
| **Vergleichswert** | Streckgrenze (`R_e` / `R_p0,2`) | `R_m` für `σ_1`, Druckfestigkeit für `σ_3` |

## 2. Plot-Auswahl nach Ziel & Versagensart

| Ziel / Versagensart | Beste Darstellung | Grenzwert |
| :--- | :--- | :--- |
| Kritische Zonen schnell erkennen | **Falschfarben / Kontur**, **Isoflächen** | Zulässige Spannung / SF |
| Steifigkeit & Kollision | **Verformung** (**skaliert UND 1:1**) | Max. Weg (`mm`) |
| Kraftfluss & Zug/Druck | **Vektorplot** (Hauptspannungen) | — |
| Bauteilinneres / Kerben | **Schnittplot**, **XY-Pfadplot** | Lokale Spannung |
| Statisches Fließen | **Sicherheitsfaktor**, Isoflächen | `R_e` / `R_p0,2` |
| Duktiler Gewaltbruch | Plastische Dehnung (`ε_pl` / `PEEQ`) + Kraft-Weg | Bruchdehnung `A` |
| Sprödbruch / Delamination | **`σ_1`** oder **`σ_z`** (gedeckelte Skala) | `R_m` bzw. Z-Festigkeit |
| Knicken / Beulen | Skalierte Beulmode + Lastfaktor | Krit. Lastfaktor (`< 1,0`) |
| Schwingung / Zeitverlauf | **Animation** + **XY-Diagramm** | Resonanzabstand / `1σ–3σ` |
| Netzprüfung | **Mesh-Plot** an Radien & Bohrungen | Jacobian / Aspect Ratio |

## 3. Die 4 goldenen Regeln für FEM-Bilder

1. **Keine Auto-Skala:** Legende manuell auf den Grenzwert begrenzen und Überschreitungen warnfarbig (z. B. Magenta/Schwarz) markieren.
2. **Gleiche Skala & Blickwinkel** beim Vergleich von Varianten A vs. B.
3. **Klare Legenden** mit Einheiten (`MPa`, `mm`, `%`) und Maximalwerten.
4. **Heller / weißer Hintergrund** für Berichte und Folien.

## 4. Prüffähiger 7-Punkte-Kurznachweis (2–3 Seiten / 6–7 Folien)

1. **Titel & Executive Summary:** Bauteil, Material, Verfahren, Lastfall (inkl. Temperatur), klares Fazit.
2. **Randbedingungen & Annahmen *(Pflichtbild)*:** 3D-Setup mit Kräften (`N`), Lagern, **Z-Druckrichtung**, `E_c` / Infill / Temperatur.
3. **Netzqualität & Singularitäten:** Detailaufnahme an Radien/Bohrungen, transparente Einordnung von Singularitäten.
4. **Verformungsnachweis:** Gesamtverschiebung (`mm`, Kriech-Lastfall bei Dauerlast), Ist vs. Soll (`1:1` + skaliert).
5. **Festigkeit & Schichthaftung:** `σ_z` / `σ_1` / Tsai-Wu mit gedeckelter Skala (ggf. `ε_1`).
6. **Detailcheck Schraubverbindung:** Druckspannung `σ_3` unter Scheibenfläche + konstruktive Absicherung (Stützhülse, `DIN 9021`, `DIN 2093`, `100 %`-Infill-Modifier).
7. **Zusammenfassung & Fertigungsvorgaben:** Tabelle `Kriterium | Ist | Grenzwert | Status` + verbindliche Druckausrichtung, Wandlinien, Infill & Schrauben.
