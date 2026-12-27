# DFM: Zerspanung mit geometrisch bestimmter Schneide

> Umfasst **Fräsen** (2.5D, 3-Achs, 3+2, 5-Achs), **Drehen**, **Bohren/Reiben/Senken**, **Gewinden** und **Räumen/Stoßen**. Alle Richtwerte sind `TYPICAL_STARTING_VALUE` — vor Serienfreigabe mit der Fertigung abstimmen.

## 1. Fräsen
- **Innenecken:** Vertikaler Radius **`R ≥ 1,1 × r_Werkzeug`** (vermeidet Rattern/Volleingriff). Keine Nullradien (erzwingt Erodieren/Räumen!).
- **Taschentiefe (`L/D`):** Standard **`≤ 3–4× D`** (Sonderwerkzeuge bis `6× D` deutlich teurer).
- **Wandstärken:** Alu **`≥ 0,8–1,0 mm`**, Stahl **`≥ 1,0–1,5 mm`**; Rippenhöhe **`≤ 4–5×`** Wandstärke.
- **Aufspannungen:** Auf **1–3 orthogonale Aufspannungen** bündeln; 5-Achs nur bei echtem Zeit-/Zugänglichkeitsvorteil; Werkzeughalter-Kollisionsraum prüfen.

## 2. Drehen
- **Auskragung (`L/D`):** Frei ausspannend **`≤ 3–4× D`**; ab `L/D > 4` Zentrierbohrung **`DIN 332`** / Reitstock oder Lünette.
- **Freistiche:** **`DIN 509`** an Lagerschultern, **`DIN 76`** für Gewindeauslauf.
- **Innenausdrehen:** Bohrstange **`≤ 4× D`** (gedämpft bis `6–8× D`).
- **Spannen:** Starre Spannflächen; dünne Ringe nicht unzulässig im 3-Backen-Futter verformen.
- **Dichtring-Laufflächen:** Keine Drehspirale — Einstechschleifen vorschreiben (`dfm-machining-undefined.md`).

## 3. Bohren, Reiben & Senken
- Standarddurchmesser; Spiralbohrer **`≤ 5× D`** (Tiefloch `≤ 10× D`, Verlauf beachten!).
- Ein-/Austrittsflächen **senkrecht** zur Bohrungsachse (Plane/Ansenkung auf Gussdomen).
- Randabstand **`≥ 1,5–2× D`**; Sacklochgrund 118°/140°; Reibaufmaß `~0,15–0,3 mm`, keine Querbohrungs-Unterbrechung.

## 4. Gewinden & Räumen
- Einschraubtiefe: Stahl **`1,0–1,5× D`**, Alu/Guss **`1,5–2,0× D`**. Sackloch +3–5 Steigungen Freiraum. Bei häufiger Montage in Alu Einsätze (`Helicoil`/`ENSAT`).
- `DIN 6885`-Nuten: Räumauslauf oder Freistich in Sackloch-Naben.

## 5. Bezugssystem, Toleranzen & Kanten
- Enge Toleranzen (`< 0,05 mm`) möglichst in **einer Aufspannung**. Standard **`IT8–IT10` / `Ra 1,6–3,2 µm`**; Schlichten/Reiben **`IT6–IT7` / `Ra 0,4–1,6 µm`**. Kantenbruch nach `ISO 13715` (`0,2–0,5 × 45°` typ.).
