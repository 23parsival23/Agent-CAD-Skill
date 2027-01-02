<p align="left">
  <img src="./assets/logo.svg" alt="Agent CAD Skill Logo" width="88" height="88" />
</p>

# Agent CAD Skill (Deutsche Übersicht)

> **Hinweis:** Die **englische Fassung** unter [`skills/`](./skills/) und [`core/`](./core/) ist die führende **Single Source of Truth (SSOT)** für Releases und Agent-Adapter.  
> Die **deutsche Spiegelung** liegt unter [`locales/de/`](./locales/de/) und wird über `core/scripts/release/check_i18n.py` auf Gleichstand geprüft.

`agent-cad-skill` ist eine agent-unabhängige, **tokensparsame** CAD- und Maschinenbau-Skill-Suite auf Basis des offenen [`SKILL.md`-Standards (agentskills.io)](https://agentskills.io/home).

## Leitprinzipien

1. **Minimaler Tokenverbrauch:** Flache Suite aus 10 gleichberechtigten Skills (nur 1 Ebene tief). Jede `SKILL.md` bleibt ≤ 200 Zeilen; Startup-Overhead insgesamt ~988 Tokens. Der Agent öffnet immer nur die einzelne `references/`-Datei, die gerade relevant ist.
2. **Tools rechnen, das Modell orchestriert:** Norm- und Preset-Tabellen liegen unter `core/data/` bzw. `core/presets/` und werden per CLI abgefragt — niemals komplett in den Kontext geladen.
3. **Konfigurierbare Autonomie & Tiefe:**
   - `autonomy_profile`: `autonomous` | `balanced` *(Default)* | `strict`
   - `depth_profile`: `standard` *(Default)* | `extended` *(FEM/CFD, ISO 21920/2553, CTQ/SPC, Familienteile, Korrosions-/Medienklassen, CE/FMEA/EN 10204)*
4. **Verbindliche Endprüfung (*Measure-then-Claim*):** Nach jeder Konstruktion läuft zwingend eine Abschlussprüfung (Geometrie-/Mesh-Check, Soll/Ist-Abgleich, Multi-View + Schnittansichten, `verification-report.md`).
5. **Reine Ingenieursbegriffe (kein PDM/PLM):** Bauteile heißen `bracket`/`Halter`, `angle`/`Winkel`, `plate`/`Platte`, `housing`/`Gehäuse` usw. PDM/PLM bleibt ein eigener Begleit-Skill.
6. **Ehrliche Datenstatus-Kennzeichnung:** Kein Raten von Normmaßen — Tabellenwerte sind getaggt (`CALCULATED`, `TYPICAL_STARTING_VALUE`, `REFERENCE_TEMPLATE`, `UNVERIFIED_PLACEHOLDER`).

## Die 10 Skills (Deutsche Spiegelung unter `locales/de/`)

- `cad-engineering` — **Build-Orchestrator** (VDI 2221/2206 Gates 0–4, Autonomie, Endprüfung, Release-Paket; ohne Audit-Skill im Bau-Ablauf)
- `cad-materials-mechanics` — Werkstoffe (DIN EN), FKM, Knicken, VDI 2230, Maschinenelemente (Antrieb, Dichtungen, Federn, Linearachsen)
- `cad-parametric-rms` — Gebhard-RMS, TNP-Vermeidung, SolidCraft MCP, Motoren/Aktoren, Kabelschlepp/Schläuche, Sensorik/Verkleidung/Gestelle
- `cad-drawing-gps` — ISO-GPS 2026 (ISO 2768:2026, ISO 22081, DIN 2769, ISO 14405-1:2026, ISO 21920), Passungen, Toleranzketten
- `cad-simulation-fem` — Defeaturing, Gmsh/CalculiX-Workflow, Konvergenz & Singularitäten, Polymer-/3D-Druck-FEM, Dynamik/Dämpfung & Post-Processing
- `cad-cfd-thermal` — VDI-Wärmeatlas 1D, ISO 13732-1, Manifolds, Kühlung, OpenFOAM/foamlib
- `cad-dfx-manufacturing` — Sehr ausführliche DFM-Module (bestimmte/unbestimmte Schneide, EDM, Polymer- & Metall-AM, Blech, Guss, Spritzguss, Schweißen/Fügen, Oberfläche/Wärmebehandlung, Prozessketten, Holz/ECAD) + DfA/Service/ESPR/Kosten
- `cad-engineering-audit` — **Unabhängiger Audit-Orchestrator** auf derselben Ebene wie `cad-engineering`: 6-Stufen-Read-Only-Audit über alle Fach-Skills inkl. `cad-product-design` (`/cad-engineering-audit`)
- `cad-engineering-bom` — Ausführliche technische Stückliste (BOM), Make-or-Buy-, Kostentreiber- & Quellenrisiko-Analyse ohne erfundene Preise (`/cad-engineering-bom`)
- `cad-product-design` — Produktdesign-Review & Optimierung (17 Design-Presets, Proportionen, Bauteilverschmelzung, CMF, VDI 2424/3400, ISO 3864, A/B/C-Optionen inkl. optionaler `CONCEPT_ONLY`-Bilder/Skizzen, `/cad-product-design`)

## Installation als Antigravity-Plug-in (1 Karte für alle Remote-VMs)

Direkt aus dem GitHub-Repo (CLI, nutzt `plugin.json` im Repo-Root; bei neuen Releases erneut ausführen):

```bash
agy plugin install https://github.com/23parsival23/Agent-CAD-Skill
```

Oder als selbstständiges Plug-in-ZIP für den Upload in der UI:

```bash
python3 scripts/build_release.py --version v0.4.4 --target antigravity-plugin --out-dir dist
```

Anschließend `dist/agent-cad-skill-antigravity-plugin-v0.4.4.zip` in Antigravity unter **Plug-ins → Installiert → + Erstellen** hochladen. Das Bundle enthält `plugin.json`, `assets/`, alle 10 CAD-Skills **sowie `core/`** (Rechner, Presets, Normdaten, Contracts) als **eine einzige an-/abschaltbare Karte `agent-cad-skill`**, die automatisch über **Antigravity Remote** synchronisiert wird.

## Validierung

```bash
python3 core/scripts/release/validate_skill.py
python3 core/scripts/release/check_i18n.py
python3 -m unittest discover -s tests -v
python3 scripts/sync_adapters.py --check
```

## Lizenz & Haftung

Doppellizenz **`MIT OR Apache-2.0`**. Der Skill unterstützt den Konstruktionsprozess innerhalb der genannten Normengrenzen und ersetzt **nicht** die verantwortliche Ingenieurfreigabe sicherheitskritischer Bauteile.
