# Dynamische FEM: Modal, Schwingung, Stoß & Polymer-Dämpfung

> Thermoplaste haben einen `20–100×` geringeren E-Modul als Metalle → erste Eigenfrequenzen liegen oft direkt im Anregungsband von Motoren/Lüftern/Fahrzeugen (`10–500 Hz`). Alle Dämpfungswerte sind `TYPICAL_STARTING_VALUE`.

## 1. Entscheidungsmatrix Dynamische Methoden

| Methode | Typischer Einsatz | Normen / Profile | Wichtige Grenzen / Setup |
| :--- | :--- | :--- | :--- |
| **Modal (Standard & Pre-Stressed)** | **Pflicht-Einstieg:** Eigenfrequenzen, Moden, Resonanzabstand | Basis für lineare Dynamik | Bei verschraubten Haltern **Pre-Stressed Modal** nach Vorspannungs-Statik; `> 80–90 %` effektive Masse |
| **Harmonisch (FRF)** | Sinus-Anregung: Motoren, Lüfter, Pumpen | `DIN EN 60068-2-6`, `ISO 16750-3` I/II | Lineare MSUP; **`ζ`** bestimmt Resonanzüberhöhung (`Q ≈ 1/(2ζ)`) |
| **Random Vibration (PSD)** | Breitband-Vibration: Fahrzeug, Transport | `DIN EN 60068-2-64`, `ISO 16750-3` I/IV | Streng linear; `1σ`-RMS & `3σ`-Spitzenwerte + spektrale Ermüdung |
| **Transient Implizit** | Schockpulse (`6–18 ms`) ohne harten Aufprall | `DIN EN 60068-2-27`, `ISO 16750-3` | Unbedingt stabil; SRS als schnelle lineare Alternative |
| **Transient Explizit** | Kurze harte Stöße (`< 5 ms`), Falltest, Bruch | `ISO 16750-3` Drop, `IEC 60068-2-31` | Bedingt stabil (**CFL-Kriterium**); volle Kontakt- & Versagensnichtlinearität |

### CFL-Zeitschritt-Falle bei Metall-Inserts (Explizit)
Stahl (`c ≈ 5172 m/s`) leitet Wellen `~3–4×` schneller als FDM-Polymere (`PETG ≈ 1255`, `PLA ≈ 1555`, `PA-CF ≈ 2613 m/s`). Eine fein vernetzte Stahlschraube oder Messinghülse drückt `Δt` massiv herunter → kleine Metallteile als **Rigid Bodies** modellieren (oder gezieltes Mass Scaling).

## 2. Reale Strukturdämpfung `ζ` (keine pauschalen `5–10 %`!)

Pauschale `ζ = 5–10 %` für steife Thermoplaste bei Raumtemperatur sind **gefährlich unkonservativ** (`TYPICAL_STARTING_VALUE`, `η = tan δ ≈ 2ζ`):

| Werkstoff / Zustand | Typische Messung `ζ` (`RT 20–25 °C`) | Konservativer FEM-Ansatz `ζ` | Hinweis |
| :--- | :---: | :---: | :--- |
| **Stahl / Alu** (Referenz) | `0,05–0,2 %` (Material) / `~1–2 %` (verschraubt) | `0,5–1,0 %` | Reibung in Fügestellen dominiert |
| **FDM `PLA`** | `0,8–2,1 %` | `1,5 %` – `2,0 %` (verschraubt) | Steigt nahe `T_g` (`55–60 °C`) stark an |
| **FDM `ABS`** | `0,7–2,5 %` (`40 %` > `100 %` Infill) | `1,5–2,0 %` | Höheres Infill senkt `ζ` |
| **FDM `PETG`** | `1,0–2,2 %` | `1,5–2,0 %` | Moderate viskoelastische Dämpfung |
| **FDM `ASA`** | Begrenzte EMA-Daten (Analogie `ABS`) | `1,5–2,0 %` | Ingenieur-Annahme (`UNVERIFIED`) |
| **FDM `PA-CF` (Kurzfaser)** | `~0,9–2,0 %` | `1,0–1,5 %` (trocken) – `2,0 %` (kond.) | Feuchte erhöht Dämpfung bei `PA6` |

## 3. Remote Point Mass

- Schwere Anbauteile (Motoren, Sensoren, PCBs) als **Remote Point Mass** im realen Schwerpunkt inkl. Trägheitsmomenten (`I_xx, I_yy, I_zz`) abbilden.
- Über **verteilende/deformierbare Kopplung** (`RBE3`-artig) statt starrer Spinne (`RBE2`) anbinden, um den Flansch nicht künstlich zu versteifen.
