# DFM: Additive Fertigung — Metall (LPBF, EBM, DED/WAAM, Binder Jetting)

> Alle Werte: `TYPICAL_STARTING_VALUE` — zwingend mit dem AM-Dienstleister abstimmen.

## 1. Prozesskette statt „einfach drucken“
Typische Abfolge: *Druck → Entpulvern → Spannungsarmglühen (auf Bauplatte!) → Abtrennen → Support entfernen → optional HIP/Auslagern → CNC-Nacharbeit (Bezüge/Sitze/Gewinde) → Schleifen/Honen/ZfP*.
- **Unzugängliche Supports** sind ein Konstruktionsfehler!

## 2. LPBF / SLM / DMLS
- **Überhänge:** Sicher ab **`≥ 45°`** zur Horizontalen (Down-Skin deutlich rauer!). Horizontale Bohrungen `> 6–8 mm` als **Tropfen/Raute** oder nachreiben.
- **Wände & Spalte:** **`≥ 0,8–1,2 mm`** (strukturell/nacharbeitbar **`≥ 1,5 mm`**); Spalte **`≥ 0,3–0,5 mm`**.
- **Pulverentfernung (kritisch!):** Hohlräume und konformale Kanäle brauchen **`≥ Ø3–6 mm`** Auslassbohrungen (ideal ≥ 2 zum Durchblasen).
- **Verzug & Bauplatte:** Querschnittssprünge minimieren; Abtrennaufmaß **`+2–5 mm`** einplanen; as-built Rauheit **`Ra 6–15 µm`** (Ermüdungsrisiko!).

## 3. Hybridfertigung & spanende Nacharbeit
- Aufmaß auf Funktionsflächen: **`+0,8–2,0 mm`** (`+1,5–3,0 mm` bei großen verzugkritischen Teilen).
- **Tast-/Bezugsflächen und Spannlaschen** mitkonstruieren; Gewinde (`< M8` generell) nach dem Druck schneiden!

## 4. Wärmebehandlung & HIP
- Spannungsarmglühen **auf der Bauplatte**, Auslagern (`AlSi10Mg`, `17-4PH`, `Inconel 718`), **HIP** gegen Restporosität bei ermüdungs-/druckkritischen Teilen (`extended`: CT/Röntgen/PT).

## 5. EBM, DED/WAAM & Metall-Binder-Jetting
- **EBM:** Vakuum-Heißbett (spannungsarm, `Ra ~20–35 µm`, dickere Mindestwände, schwer entfernbarer Sinterkuchen in engen Kanälen).
- **DED/LMD/WAAM:** Große Bauteile/Reparatur, hohes Aufmaß (`+2–6 mm/Seite`), dicke Wände (`≥ 3–8 mm`).
- **Binder Jetting:** Sinterschwund **`~15–22%`**, Sinterstützen gegen Durchhang, Masseanhäufungen vermeiden.
