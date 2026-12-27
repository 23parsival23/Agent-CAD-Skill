# Agent CAD Skill

**English is the authoritative Single Source of Truth (SSOT) for releases and agent adapters.**  
A German mirror lives under [`locales/de/`](./locales/de/) — see [`README.de.md`](./README.de.md).

`agent-cad-skill` is an agent-agnostic, token-efficient CAD and mechanical engineering skill suite built on the open [`SKILL.md` (agentskills.io)](https://agentskills.io/home) standard. It pairs German mechanical engineering methodology (VDI 2221:2019, VDI/VDE 2206:2021, FKM 7th ed., VDI 2230, ISO-GPS 2026) with deterministic Python verification scripts, configurable autonomy, and adapters for major coding agents.

## Design Principles

1. **Minimal Token Footprint (1-Level Progressive Disclosure):** Seven flat peer skills under `skills/`. Every `SKILL.md` stays ≤ 200 lines (~700–770 tokens total startup metadata). Agents only open the single reference file needed for the current feature or process.
2. **Tools Compute, Models Orchestrate:** Large norm tables live in `core/data/*.json` and are queried via CLI scripts — never dumped verbatim into context. Scripts emit compact JSON (`PASS` / `FAIL` + key numbers).
3. **Configurable Autonomy & Depth:**
   - `autonomy_profile`: `autonomous` | `balanced` *(default)* | `strict`
   - `depth_profile`: `standard` *(default)* | `extended` *(FEM/CFD, ISO 21920/2553, CTQ/SPC, part families, corrosion/media classes, CE/FMEA/EN 10204)*
4. **Mandatory End-of-Design Verification (*Measure-then-Claim*):** No task completes without a final check (geometry/mesh oracle, brief-vs-measured table, multi-view + section inspection, and `verification-report.md`). Enforced via hooks where supported (Claude Code, Google Antigravity) and a mandatory final gate elsewhere.
5. **Engineering Object Naming Only (No PDM/PLM):** Parts use plain engineering descriptions (`bracket`, `angle`, `plate`, `housing`, `flange`, `shaft`, `spacer`). PDM/PLM part numbering and ECN/ECO belong in a separate companion skill.
6. **Anti-Hallucination & Honest Source Status:** Standards data carries explicit `source_status` tags (`CALCULATED`, `TYPICAL_STARTING_VALUE`, `REFERENCE_TEMPLATE`, `UNVERIFIED_PLACEHOLDER`). Missing dimensions must be flagged `UNVERIFIED`.

## Skill Suite (`skills/`)

| Skill | Responsibility |
| :--- | :--- |
| [`cad-engineering`](./skills/cad-engineering/SKILL.md) | Orchestrator: VDI 2221/2206 Gates 0–4, autonomy, `CAD_STATE.md`, mandatory final verification, release package |
| [`cad-materials-mechanics`](./skills/cad-materials-mechanics/SKILL.md) | DIN EN materials, FKM, buckling, VDI 2230 bolts, machine elements, seals, power transmission, springs, linear axes |
| [`cad-parametric-rms`](./skills/cad-parametric-rms/SKILL.md) | Resilient Modeling Strategy (RMS), TNP prevention, SolidCraft MCP, motors/actuators, drag chains/hoses, guards/frames |
| [`cad-drawing-gps`](./skills/cad-drawing-gps/SKILL.md) | ISO-GPS (2026: ISO 2768:2026, ISO 22081, DIN 2769, ISO 14405-1:2026, ISO 21920), fits, tolerance stack-ups |
| [`cad-simulation-fem`](./skills/cad-simulation-fem/SKILL.md) | Defeaturing, Gmsh/CalculiX workflow, convergence & singularity checks, hand-calc reconciliation (`context: fork`-ready) |
| [`cad-cfd-thermal`](./skills/cad-cfd-thermal/SKILL.md) | VDI Heat Atlas 1D sizing, ISO 13732-1 touch temp, manifolds, cooling, OpenFOAM/foamlib (`context: fork`-ready) |
| [`cad-dfx-manufacturing`](./skills/cad-dfx-manufacturing/SKILL.md) | Detailed DFM (defined/undefined cutting, EDM, polymer & metal AM, sheet metal, casting, molding, welding, surface/heat-treat, process chains, wood/ECAD) + DfA/service/ESPR/cost |

## Repository Layout

- `skills/` — Authoritative English SSOT (7 flat skills, 1-level `references/`)
- `core/contracts/` — 9-class CAD MCP capability contract, backend mappings (SolidCraft, FreeCAD, Fusion 360, Onshape, build123d), and full CAD system/format loss matrix (incl. Siemens NX, SolidWorks, PTC Creo, CATIA, Inventor)
- `core/data/` — Versioned JSON norm/preset lookup datasets (`source_status` tagged)
- `core/presets/` — Editable YAML presets (autonomy, depth, manufacturing, materials, optional cost rates)
- `core/scripts/` — Stdlib-first Python CLI tools (calc, verify, sim interfaces, release, validation)
- `core/templates/` — Engineering artifact templates (`design-brief.yaml`, `CAD_STATE.md`, `release-review-package.md`, etc.)
- `hooks/` — Optional deterministic lifecycle hooks (`PreToolUse`, `PostToolUse`, `Stop`, `SessionStart/compact`)
- `adapters/` — Thin agent-specific wrappers (Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Google Antigravity)
- `evals/` — Trigger evaluation queries (`trigger_evals.json`) and benchmark stubs
- `examples/` — Reference part walkthroughs
- `locales/de/` — German mirror (checked for drift via `core/scripts/release/check_i18n.py`)
- `scripts/sync_adapters.py` — Deterministic adapter exporter from English SSOT

## Install (Major Coding Agents)

- **`npx skills` (universal):** `npx skills add 23parsival23/Agent-CAD-Skill`
- **Claude Code:** Copy `adapters/claude-code/.claude/skills/` to `~/.claude/skills/` (or project `.claude/skills/`), or add via `.claude-plugin/marketplace.json`. Optional hooks: `adapters/claude-code/.claude/settings.example.json`.
- **OpenAI Codex / Cursor / GitHub Copilot:** Copy `adapters/<agent>/` skill folders into `.agents/skills/` (or `.github/skills/` for Copilot).
- **Google Antigravity / Gemini CLI:** Copy `adapters/gemini-antigravity/.agents/skills/` to `~/.gemini/config/skills/` (1 level flat) or project `.agents/skills/`. See `adapters/gemini-antigravity/mcp_config.example.json` & `hooks.example.json`.

## Quick Start & Validation

```bash
python3 core/scripts/release/validate_skill.py
python3 core/scripts/release/check_i18n.py
python3 -m unittest discover -s tests -v
python3 scripts/sync_adapters.py --check
```

Optional heavy solvers/oracles (OpenCascade/OCP, Gmsh, CalculiX, OpenFOAM, CoolProp, Bosch pyLife) are declared in `pyproject.toml`; wrapper scripts cleanly report `NOT_INSTALLED` instead of fabricating results when absent.

## License

Dual-licensed under **`MIT OR Apache-2.0`** (compatible with SolidCraft and Bosch pyLife). See [`LICENSE-MIT`](./LICENSE-MIT) and [`LICENSE-APACHE`](./LICENSE-APACHE).

## Liability Notice

This skill suite assists engineering workflows within the stated validity bounds of its underlying standards and scripts. It **never replaces** certified engineering sign-off, statutory conformity assessment, or physical testing of safety-critical products.
