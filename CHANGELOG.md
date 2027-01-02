# Changelog

All notable releases of **Agent CAD Skill** (`EN SSOT` + synchronized `locales/de/` mirror).

## [v0.4.4] — 2027-01-02
- **SolidCraft Headless-by-Default / Live-on-Request (0 extra startup tokens):** Updated `adapters/gemini-antigravity/mcp_config.example.json` (`solidcraft` headless default + `solidcraft-live` bridged on request), `core/contracts/backends/solidcraft.yaml`, and `solidcraft-patterns.md` (EN + DE + 5/5 adapters) with safe `.sc` save/reload rules before switching modes.

## [v0.4.3] — 2027-01-02
- **Dual top-level peer orchestrators (0 extra startup tokens):** Separated `cad-engineering` (Build Orchestrator, routes to 8 specialist skills only) and `cad-engineering-audit` (Independent Audit Orchestrator at the same level, read-only audit across all specialist skills incl. `cad-product-design` and polymer-AM FEM).
- **Docs & Flowchart synced:** Updated `README.md` Mermaid diagram & Skill Suite table, `README.de.md`, `cad-engineering/SKILL.md`, and `cad-engineering-audit/SKILL.md` (EN + DE + 5/5 adapters).

## [v0.4.2] — 2027-01-02
- **Per-skill version & date headers:** Added `*Suite: v0.4.2 · Last updated: YYYY-MM-DD*` directly below `#` in all 10 `SKILL.md` files (EN SSOT + DE mirror + 5/5 adapters, 0 extra startup tokens) using real last-modified git dates.
- **Changelog:** Added `CHANGELOG.md` at repo root summarizing `v0.1.0`–`v0.4.2`.

## [v0.4.1] — 2027-01-02
- **`cad-simulation-fem` (0 extra startup tokens):** Added three flat on-demand references (EN + DE + 5/5 adapters):
  - `fem-polymer-additive.md` (anisotropy `σ_z` / `σ_1` / Tsai-Wu / `ε_1`, infill rules, creep modulus `E_c`, fatigue/self-heating, 4-step polymer bolted-joint FEM setup, compression limiters, `DIN 9021`, `DIN 2093` vs `DIN 127`, Loctite/ESC warning on `ABS`/`ASA`/`PC`).
  - `fem-dynamics-vibration.md` (Modal/Pre-Stressed, FRF, Random PSD, Implicit/Explicit, CFL timestep trap, conservative polymer damping `ζ`, Remote Point Mass).
  - `fem-postprocessing-report.md` (von Mises vs principal stresses, plot matrix, 4 golden plot rules, 7-section report).
- **`cad-dfx-manufacturing`:** Added concise anti-creep bolt hardware and anaerobic threadlocker ESC cross-link to `dfm-additive-polymer.md` (EN + DE).
- **Manifests:** Bumped version to `0.4.1` for Antigravity update detection.

## [v0.4.0] — 2026-12-29
- **`cad-product-design`:** Added 10th flat skill (EN + DE) covering product-design reviews, cohesive proportions, blended transitions, process-aware part consolidation (including AM freedom), minimum-effort/maximum-impact prioritization, `ISO 3864`/`ISO 7010` safety color priority, `CONCEPT_ONLY` visual separation, and 4-step Human-in-the-Loop A/B/C workflow.
- **17 design-language presets** under `core/presets/design-languages/` (queryable via `lookup_preset.py --category design-languages --name <id>`).
- **Branding & public launch:** Added `assets/logo.svg`, `assets/logo.png`, `assets/social-preview.png`, 3-sentence coding-agent description across all manifests, polished READMEs, and switched repo visibility to `PUBLIC`.

## [v0.3.0] — 2026-12-27
- Added **`cad-engineering-audit`** (6-pass read-only audit across all peer skills) and **`cad-engineering-bom`** (`build_bom.py` pure-stdlib roll-up without invented prices).

## [v0.2.0] — 2026-12-27
- Added `buckling_check.py`, `din743_shaft.py`, `weld_throat_calc.py`, worked fixture `examples/03-bearing-housing-lb40ht/`, 56 trigger evals, CAD CI workflow, `docker/Dockerfile.sim`, and native single-card Antigravity `plugin.json` bundle.

## [v0.1.0] — 2026-12-27
- Initial public-grade foundation: 7 flat skills (EN SSOT + DE mirror), 29 presets, 8 `source_status`-tagged datasets, core stdlib calculators/oracles, 4 hooks, and 5 agent adapters.
