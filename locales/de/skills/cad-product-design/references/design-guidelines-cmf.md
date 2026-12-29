# Produktdesign-Richtlinien, Handbücher & CMF-Referenz

## 1. Grundlegende Handbücher & Manifeste

| Quelle | Fokus | Konkreter CAD-Nutzen |
| :--- | :--- | :--- |
| **Dieter Rams / Braun / Vitsœ** — *10 Prinzipien für gutes Design* | Zeitloses Industriedesign | Innovativ, brauchbar, ästhetisch, verständlich, unaufdringlich, ehrlich, langlebig, konsequent bis ins Detail, umweltfreundlich, *so wenig Design wie möglich*. |
| **Apple** — *Accessory Design Guidelines for Apple Devices* (`developer.apple.com/accessories/Accessory-Design-Guidelines.pdf`, öffentliches PDF) | Präzisions-Hardware & Zubehör | Enge, bewusste Spalt- und Versatzmaße, saubere Materialübergänge, definierte Beschichtungen. *(Hinweis: Ein internes Apple-Styling-Handbuch ist nicht öffentlich; referenziert wird nur das offizielle PDF.)* |
| **Teenage Engineering** — *Constraints as Aesthetic* | Ehrliche Technik | Sichtbare Normschrauben, rohe Materialien, starke funktionale Akzente (z. B. Signalorange auf Schwarz), Monospace-Beschriftung. |
| **VDI 2424 (2023)** — *Industriedesign* | Brücke Konstruktion ↔ ID | Verbindet VDI 2221 mit Produktsemantik (klare Unterscheidung von Tragstruktur, Griff, Bedienelement und Servicezugang). |

## 2. Form, Proportionen & Bauteilverschmelzung

- **Proportionalität:** Gesamt-Silhouette, Teilverhältnisse und Wand-/Rippenstärken müssen in sich und zur Gesamtbaugruppe harmonisch wirken.
- **Radien- & Fasen-Hierarchie:** Maximal 3 abgestimmte Kantenfamilien (Primärradius, Sekundärradius, Kantenbruch/Fase) statt zufällig gemischter Radien.
- **Fließende Übergänge:** Formen über Radien, Fasen, Schrägen oder Lofts sauber ineinander verlaufen lassen statt harter 90°-Stufen.
- **Fugen, Spalte & Versatz (*Gap & Flush*):** Trennlinien gezielt als Schattenfugen auslegen (typ. `0,5–1,5 mm` bei Präzisionsgehäusen, `TYPICAL_STARTING_VALUE`), damit Montagetoleranzen optisch nicht auffallen.
- **Bauteile verschmelzen (Part Consolidation):** Vor dem Beibehalten mehrteiliger Halter, Winkel oder Deckel immer prüfen, ob eine Zusammenfassung sinnvoll und fertigbar ist:
  - **3D-Druck (FDM, SLS, MJF, SLA, LPBF):** Nahezu freie Formgestaltung für integrierte, organische Ein-Teil-Geometrien (Abfluss-/Pulveröffnungen und Stützstrukturen in `cad-dfx-manufacturing` prüfen).
  - **Zerspanung (CNC):** Nur verschmelzen, solange Werkzeugzugänglichkeit, Aufspannungen und Spanabtrag wirtschaftlich bleiben.
  - **Blech:** Halter als Laschen/Flansche integrieren, sofern die Abwicklung kollisionsfrei schachtelt.
  - **Spritzguss / Druckguss:** Rippen, Dome und Schnapphaken integrieren, dabei konstante Wandstärken, Entformungsschrägen und Hinterschnitte beachten.
- **Leiter „Minimale Mittel, maximale Wirkung“:**
  1. Radien/Fasen vereinheitlichen & Schraubenbilder ausrichten.
  2. Proportionen glätten & optischen Ballast entfernen.
  3. Gezielte Schattenfugen oder Kantenbrüche ergänzen.
  4. Redundante Einzelteile verschmelzen.
  5. Finish/CMF verfeinern (erst zuletzt teure neue Werkzeuge vorschlagen).

## 3. CMF (Color, Material, Finish) & Oberflächen-Normen

- **Farbspezifikation:** Immer physische Systeme (`RAL`, `NCS`, `Pantone`) + Glanzgrad (matt / seidenmatt / glänzend) angeben statt vager Begriffe wie „dunkelgrau“.
- **Werkzeug-/Strukturnormen (Spritzguss):**
  - **VDI 3400** (EDM-Mattstruktur, DE/EU-Standard, `VDI 12` fein bis `VDI 45` grob; Faustformel: `+6` VDI-Stufen ≈ doppelter `Ra`).
  - **Typische Mindest-Entformungsschräge (`TYPICAL_STARTING_VALUE`):** `VDI 12–18`: ≥ `0,5°` | `VDI 21–27`: ≥ `1,0°` | `VDI 30–36`: ≥ `1,5°` | `VDI 39–45`: ≥ `2,0–3,0°`.
  - **Mold-Tech (`MT-xxxxx`)** und **SPI (`A-1` bis `D-3`)** als internationale Äquivalente.
- **Verbindliche Sicherheitsfarben (`ISO 3864-1 / -4`, `ISO 7010`):**
  - **Rot (`RAL 3001`):** Stopp / Verbot / Brandschutz (Kontrast Weiß).
  - **Gelb (`RAL 1003`):** Warnung (Kontrast Schwarz).
  - **Blau (`RAL 5005`):** Gebot (Kontrast Weiß).
  - **Grün (`RAL 6032`):** Sicherer Zustand / Rettung / OK (Kontrast Weiß).
  - *Regel:* Markenfarben dürfen Sicherheitsfarben nie imitieren oder überlagern.
- **Haptik, Reinigung & Nachhaltigkeit:** Fingerabdrücke (kein Hochglanz an Greifflächen), Blendfreiheit an Bedienpulten, Schmutzfallen vermeiden, Monomaterial-Recycling und unlackierte Oberflächen bevorzugen.
