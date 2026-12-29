# Design-Scorecard, A/B/C-Vorlage & 17 Design-Presets

## 1. Produktdesign-Scorecard (Skala 1–5)

| Kategorie | 1 (Schwach) | 3 (Akzeptabel) | 5 (Exzellent) |
| :--- | :--- | :--- | :--- |
| **Proportion & Silhouette** | Unruhig, kopflastig | Funktional, neutral | Harmonisch, ausgewogen in allen Ansichten |
| **Formfluss & Radien-Hierarchie** | Wild gemischte Radien, harte Stufen | Überwiegend konsistent | Abgestimmte 2–3 Radienfamilien, weiche Übergänge |
| **Fugen, Spalte & Versatz** | Zufällige Spalte zeigen Toleranzen | Standard-Trennfugen | Bewusste Schattenfugen / präziser Versatz |
| **Bauteilverschmelzung & Ökonomie** | Unnötige Halter/Schrauben | Sinnvolle Trennung | Optimal zusammengefasst fürs Verfahren (inkl. AM-Freiheit) |
| **Semantik & Bedienerführung** | Griffe/Taster unklar | Grundlegende Klarheit | Selbsterklärende Bedienung & Servicepunkte (`VDI 2424`) |
| **CMF, Haptik & Reinigung** | Hochglanz-Griffe, Schmutzkanten | Solides Standard-Finish | Griffig, blendarm, langlebig, leicht zu reinigen |
| **Preset- / Marken-Konsistenz** | Stilbrüche | Passt weitgehend | Stimmig im gewählten Archetyp |

## 2. Ergebnis-Vorlage (`product-design-review.md`)

1. **Kontext & Preset:** Gewähltes Preset, Fertigungsverfahren, Einsatzumgebung.
2. **Stärken erhalten:** 2–4 konkrete positive Eigenschaften des Ist-Stands.
3. **Aktuelle Scorecard:** Tabelle 1–5 mit kurzer Begründung je Zeile.
4. **Optionen (A / B / C):**
   - **Option A (Minimal-Eingriff / Geringe Kosten):** Schnelle Hebel (Radien, Ausrichtung, Fugen, Basis-Finish).
   - **Option B (Ausgewogen / Premium):** Proportionen, weiche Übergänge, gezielte Verschmelzung, CMF-Feinschliff.
   - **Option C (Signature-Redesign):** Konsequente Umsetzung des Archetyps, weitreichende Verschmelzung (z. B. AM oder Spritzguss).
   - Je Option: **Form-/CMF-Änderungen** (in Worten), **Verschmelzung/Übergänge**, **Konfliktcheck (`DFM`/`Mechanik`/`BOM`)** sowie optional **`CONCEPT_ONLY`-Bild** und/oder **bemaßte Skizze / SVG**.
5. **Einfache Auswahlbox für den Bediener:**
   ```text
   Auswahl: [ A | B | C ]
   Preset-Wechsel (optional): [ beibehalten | <preset-id> ]
   Teile verschmelzen: [ ja | nein | nur günstig ]
   Optionale Visualisierung: [ keine | Konzeptbild (CONCEPT_ONLY) | Skizze/SVG ]
   ```

## 3. Alle 17 Design-Presets (`core/presets/design-languages/`)

Immer nur **ein** Preset per CLI laden:
`python3 core/scripts/release/lookup_preset.py --category design-languages --name <preset-id>`

### Klassiker & Kern-Industrie (4)
- `rams-minimal` — Dieter Rams / Braun / Vitsœ: ruhig, zeitlos, ehrlich, minimal.
- `apple-precision` — Apple Accessory Design Guidelines: monolithische Präzision, feinste Spalte, perlgestrahltes Alu.
- `te-industrial-honest` — Teenage Engineering: sichtbare Schrauben, rohe Ehrlichkeit, funktionale Signalfarbe.
- `german-machine-tool` — Festo / Trumpf / Sondermaschinenbau: neutrales Gestell, klare Bedien- & Servicezonen.

### Industrie, Labor & Spezialtechnik (5)
- `medtech-hygienic` — Siemens Healthineers / Dräger: fugenarm, desinfizierbar, weiche Innenradien, gebrochenes Weiß/Hellgrau.
- `swiss-precision-instrument` — Leica / Mettler Toledo / Rohde & Schwarz: Rändelungen, gravierte Skalen, reflexionsarm dunkel.
- `rugged-field-ready` — Hilti / Fluke / Pelican: Elastomerecken, Verrippungen, abgedichtete Kappen, Signalfarben.
- `friendly-cobot` — Franka Robotics / KUKA LBR iiwa: organische Rundungen, keine Quetschstellen, sanfte Lichtsignale.
- `aerospace-lightweight` — Drohnen / Leichtbau: Topologieoptimierung, sichtbare Fräsrippen oder Carbon.

### Fertigung & Kreislaufwirtschaft (2)
- `circular-modular` — Fairphone / Framework: unlackierte Monomaterialien, Standardschrauben, Materialcodes, Tauschmodule.
- `sheet-metal-utilitarian` — Kleinserie ohne Spritzguss: gekantete Bleche, Biegeradien, Freistiche, Einpressmuttern.

### Consumer, Wohnraum & Materialität (3)
- `soft-domestic` — Sonos / Bang & Olufsen / Muji: Textil, warme matte Kunststoffe, Holz, versteckte LEDs.
- `craft-heritage` — La Marzocco / Rimowa: massives Messing, gebürsteter Edelstahl, Leder, bewusste Patina.
- `transparent-exposed` — Nothing / Clear-Tech: transluzente/klare Gehäuse, aufgeräumtes PCB-Layout & Kabelführung.

### Expressiv & Dynamisch (3)
- `faceted-stealth` — Moderne Powertools / Drohnen / E-Mobility: scharfe Fasen, polygonale Flächen, dunkle matte Oberflächen.
- `retro-instrument-80s` — Cassette Futurism: abgeschrägte Bedienpulte, Warmgrau/Beige, Kippschalter, eingelassene Displays.
- `automotive-sculptural` — E-Mobility / High-End-Kleingeräte: gespannte Flächen, präzise Lichtkanten, bündige Übergänge.
