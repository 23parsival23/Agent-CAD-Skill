# DFM: Additive Fertigung — Polymer (FDM, SLA, SLS, MJF, PolyJet)

> Alle Werte: `TYPICAL_STARTING_VALUE` — gegen Preset in `core/presets/manufacturing/` prüfen.

## 1. Allgemeine Regeln
- **Anisotropie:** Lastpfade in der **XY-Ebene** führen (Z-Layerbindung ist schwächer, besonders bei FDM!).
- **Gewinde:** Kleine Gewinde (`< M6`) nicht dauerhaft drucken — **Messing-Wärmeeinsätze**, Einlegemuttern oder Nachschneiden.
- **Schraubverbindungen & Kriechen:** Hohe Vorspannkraft nie dauerhaft allein auf Kunststoff — **Metall-Stützhülsen** (*Compression Limiter*), `DIN 9021`, `DIN 2093` (`DIN 127` ist wirkungslos!) und lokaler `100 %`-Infill-Modifier. Keine Standard-Anaerob-Schraubensicherung (z. B. Loctite) auf **`ABS`/`ASA`/`PC`** (Spannungsrisskorrosion → besser `DIN 985`).
- **Spiel:** Größer als CNC starten (`0,2–0,5 mm` verfahrensabhängig).

## 2. FDM / FFF
- Wandstärken als Vielfaches der Düse (`0,4 mm` → min. `1,2 mm`, strukturell `≥ 2,0–3,2 mm`).
- Überhänge **`≤ 45°`** aus der Senkrechten; horizontale Bohrungen als **Tropfen-/Spitzdach-Kontur** oder nachreiben.
- Elefantenfuß-Fase (`0,4–0,6 mm`); bei ABS/ASA/PC Verzug beachten. `3MF` bevorzugt (`lay_on_print_faces: true`). Optional CLI-Slicer-Dry-Run!

## 3. SLA / MSLA / DLP
- Wände `~0,8 mm` (gestützt) / `≥ 1,0–1,5 mm` (frei).
- **Aushöhlen & Drainage:** Dicke Teile aushöhlen (`2–3 mm` Wand) mit **`≥ 2` Entlüftungs-/Ablauflöchern (`Ø3–5 mm`)** gegen Saugglockeneffekt und eingeschlossenes Harz! UV-Alterung & Kriechen beachten.

## 4. SLS & MJF (z. B. PA12 / TPU)
- Stützfrei; Wände **`≥ 0,8–1,0 mm`**, bewegliche Spalte **`≥ 0,5–0,7 mm`**.
- **Entpulverung (kritisch!):** Geschlossene Hohlräume brauchen **`≥ Ø4–6 mm`** Entpulverungsöffnungen (ideal ≥ 2). Dampfglätten beeinflusst Kanten & enge Spalte.

## 5. PolyJet
- Multi-Material/Shore-Härte und hohe Detailtreue; Support-Zugänglichkeit in Sackkanälen und geringere Langzeit-Temperaturbeständigkeit beachten.
