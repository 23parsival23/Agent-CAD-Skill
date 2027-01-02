<p align="left">
  <img src="./assets/logo.svg" alt="Agent CAD Skill logo" width="88" height="88" />
</p>

# Agent CAD Skill

![Version](https://img.shields.io/badge/release-v0.4.4-blue)
![License](https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-green)
![Standard](https://img.shields.io/badge/standard-agentskills.io-informational)
![Startup Tokens](https://img.shields.io/badge/startup%20cost-~988%20tokens-brightgreen)
![Tests](https://img.shields.io/badge/tests-16%2F16%20passing-success)
![i18n](https://img.shields.io/badge/SSOT-EN%20%2B%20DE%20mirror-lightgrey)

**English is the authoritative Single Source of Truth (SSOT) for releases and coding-agent adapters.**  
A synchronized German mirror lives under [`locales/de/`](./locales/de/) — see [`README.de.md`](./README.de.md).

`agent-cad-skill` is an agent-agnostic, **token-efficient** CAD and mechanical engineering skill suite built on the open [`SKILL.md` (agentskills.io)](https://agentskills.io/home) standard. It combines German mechanical engineering discipline (**VDI 2221:2019**, **VDI/VDE 2206:2021**, **FKM 7th ed.**, **VDI 2230**, **ISO 281**, **ISO-GPS 2026**) with deterministic Python calculators, geometry/drawing verification oracles, configurable autonomy, and adapters for major coding agents — without flooding the model context window.

---

## How It Works & Saves Tokens (Progressive Disclosure)

Instead of loading a monolithic CAD policy or dumping entire norm tables into the prompt, the suite uses **strict 1-level progressive disclosure**. The agent descends only into the exact skill, reference file, or CLI query required by the active task — and **always** runs the final *Measure-then-Claim* verification gate before reporting completion.

```mermaid
flowchart TD
    U["User Task (e.g., bracket, shaft, LPBF manifold, drawing audit)"]

    subgraph L0["Layer 0: Startup — Always Loaded (~988 tokens total)"]
        M["10 Flat Skill Headers: name + description only"]
    end

    subgraph ORCH["Layer 1A: Top-Level Peer Orchestrators (Separate!)"]
        S1["cad-engineering (Build Orchestrator)"]
        S8["cad-engineering-audit (Independent Audit Orchestrator)"]
    end

    subgraph L1["Layer 1B: Specialist Peer Skills (39–60 lines each)"]
        S2["cad-materials-mechanics"]
        S3["cad-parametric-rms"]
        S4["cad-drawing-gps"]
        S5["cad-simulation-fem"]
        S6["cad-cfd-thermal"]
        S7["cad-dfx-manufacturing"]
        S9["cad-engineering-bom"]
        S10["cad-product-design"]
    end

    subgraph L2["Layer 2: On-Demand Deep Dive (Zero Unrelated Context)"]
        R["Single references/*.md (1 level flat — NO multi-hop chains)"]
        C["CLI Scripts: core/scripts/calc & release (compact JSON only)"]
        D["Single-key Lookup: lookup_preset.py / lookup_standard.py"]
    end

    subgraph L3["Layer 3: CAD Execution (work/ Directory Only)"]
        CAD["MCP / API Backend (SolidCraft, FreeCAD, Fusion 360, Onshape, build123d)"]
    end

    subgraph G4["Mandatory Gate 4: Measure-then-Claim (Always Runs)"]
        V["Geometry / STEP / Mesh / GPS Verification + Multi-View & Section Check"]
        H{"Stop Hook & Engineer Sign-Off"}
        REL["verification-report.md + release-review-package.md (work/ -> release/)"]
    end

    U --> M
    M -->|"Build / design task"| S1
    M -->|"Independent audit task"| S8
    M -->|"Narrow single-domain task"| L1
    S1 -->|"Routes only when needed"| S2 & S3 & S4 & S5 & S6 & S7 & S9 & S10
    S8 -.->|"Read-only audit across all skills"| S2 & S3 & S4 & S5 & S6 & S7 & S9 & S10
    L1 -->|"Need domain rule?"| R
    L1 -->|"Need calculation?"| C
    L1 -->|"Need 1 norm/preset value?"| D
    R & C & D -->|"Locked parameters.json"| CAD
    CAD --> V
    V -->|"FAIL -> targeted repair loop"| CAD
    V -->|"PASS"| H
    H -->|"Approved"| REL
```

### Measured Token Footprint (Verified by `validate_skill.py`)

| Layer | What Enters Context | Typical Cost |
| :--- | :--- | :--- |
| **Layer 0 — Startup** | `name` + `description` of all 10 skills | **~988 tokens total** |
| **Layer 1 — Single `SKILL.md`** | 39–60 lines of workflow + lookup table | **~400–650 tokens** |
| **Layer 2 — Single `references/*.md`** | Only the active process or machine element | **~300–900 tokens** |
| **Layer 2 — CLI Query / Script** | Compact JSON (`PASS`/`FAIL` + key numbers) | **~80–250 tokens** |
| **Never Loaded** | Full norm JSONs, unrelated DFM docs, unfiltered MCP catalogs, full topology dumps | **0 tokens** |

---

## Core Design Principles

1. **Tools Compute, Models Orchestrate:** Large standards tables live in `core/data/*.json` and editable YAML presets in `core/presets/`. Agents query a single key via CLI rather than reading entire files.
2. **Configurable Autonomy & Depth (`cad-profile.yaml`):**
   - `autonomy_profile`: `autonomous` | `balanced` *(default)* | `strict`
   - `depth_profile`: `standard` *(default)* | `extended` *(FEM/CFD, ISO 21920/2553, CTQ/SPC, part families, corrosion/media classes, CE/FMEA/EN 10204)*
   - Goal: let the agent work autonomously inside `work/` so the human engineer mainly reviews and signs off the final `release/` package.
3. **Mandatory End-of-Design Verification (*Measure-then-Claim*):** No task completes without checking geometry/mesh/STEP, comparing brief vs. measured dimensions, inspecting multi-view + section renders, and writing `verification-report.md`. Enforced deterministically via hooks where supported (Claude Code, Google Antigravity).
4. **Engineering Object Naming Only (No PDM/PLM):** Parts use plain engineering descriptions (`bracket`, `angle`, `plate`, `housing`, `flange`, `shaft`, `spacer`). PDM/PLM part numbering and ECN/ECO belong in a separate companion skill.
5. **Anti-Hallucination & Honest Source Status:** Every dataset carries explicit `source_status` tags (`CALCULATED`, `TYPICAL_STARTING_VALUE`, `REFERENCE_TEMPLATE`, `UNVERIFIED_PLACEHOLDER`). Missing catalog dimensions must be flagged `UNVERIFIED`. Optional solver wrappers report `NOT_INSTALLED` instead of fabricating output.

---

## End-to-End Gate Workflow (`VDI 2221:2019` / `VDI/VDE 2206:2021`)

| Gate | Focus | Key Artifacts | Circuit Breaker |
| :--- | :--- | :--- | :--- |
| **0 — Clarify** | Requirements, environment, backend discovery | `design-brief.yaml`, `CAD_STATE.md` | Missing critical load/interface data (`balanced`/`strict`) |
| **1 — Concept** | Demands (`F`) vs. wishes (`W`), VDI 2225, short DFMEA | Concept comparison, DFMEA | Unmitigated AP **High** at Severity `S = 9–10` |
| **2 — Sizing** | Materials, FKM, VDI 2230, ISO 281, thermal | `calc_report.json`, `parameters.json` | Utilization `> 1.0`, `p_G` exceeded, thermal fit loss |
| **3 — CAD & DFM** | Check-first loop, 6-group RMS, TNP hygiene, DFM | RMS model, `STEP`/`3MF`, DFM traffic light | Invalid solid, fillet-as-parent, `RED` DFM issue |
| **4 — Verify & Release** | *Measure-then-Claim*, GPS audit, sign-off package | `verification-report.md`, `release-review-package.md`, SHA-256 manifest | Any open `FAIL` or missing verification report |

---

## Skill Suite (`skills/`)

| Skill | Lines | Startup Est. | Responsibility |
| :--- | :---: | :---: | :--- |
| [`cad-engineering`](./skills/cad-engineering/SKILL.md) | 66 | ~112 tok | **Build Orchestrator:** VDI 2221/2206 Gates 0–4, autonomy, `CAD_STATE.md`, final verification, release package (excludes audit orchestrator) |
| [`cad-materials-mechanics`](./skills/cad-materials-mechanics/SKILL.md) | 45 | ~90 tok | DIN EN materials, FKM, buckling, VDI 2230 bolts, power transmission, seals/IP, springs/flexures, linear axes |
| [`cad-parametric-rms`](./skills/cad-parametric-rms/SKILL.md) | 45 | ~94 tok | 6-group RMS, TNP prevention, SolidCraft MCP, motors/actuators, drag chains/hoses, sensors/guards/frames |
| [`cad-drawing-gps`](./skills/cad-drawing-gps/SKILL.md) | 42 | ~80 tok | ISO-GPS 2026 (`ISO 2768:2026`, `ISO 22081`, `DIN 2769`, `ISO 14405-1:2026`, `ISO 21920`), fits, stack-ups |
| [`cad-simulation-fem`](./skills/cad-simulation-fem/SKILL.md) | 45 | ~95 tok | Defeaturing, Gmsh/CalculiX, convergence/singularities, polymer/AM FEM, dynamics/damping & post-processing (`context: fork`-ready) |
| [`cad-cfd-thermal`](./skills/cad-cfd-thermal/SKILL.md) | 39 | ~87 tok | VDI Heat Atlas 1D sizing, ISO 13732-1 touch temp, manifolds, cooling, OpenFOAM/foamlib (`context: fork`-ready) |
| [`cad-dfx-manufacturing`](./skills/cad-dfx-manufacturing/SKILL.md) | 50 | ~102 tok | Detailed DFM (defined/undefined cutting, EDM, polymer & metal AM, sheet metal, casting, molding, welding, surface/heat treat, process chains, wood/ECAD) + DfA/ESPR/cost |
| [`cad-engineering-audit`](./skills/cad-engineering-audit/SKILL.md) | 56 | ~110 tok | **Independent Audit Orchestrator** (peer level to `cad-engineering`): 6-pass read-only audit across all specialist skills incl. `cad-product-design` (`/cad-engineering-audit`) |
| [`cad-engineering-bom`](./skills/cad-engineering-bom/SKILL.md) | 41 | ~89 tok | Detailed engineering BOM, make-vs-buy, cost-driver & sourcing risk analysis without invented prices (`/cad-engineering-bom`) |
| [`cad-product-design`](./skills/cad-product-design/SKILL.md) | 53 | ~129 tok | Industrial/product design review, 17 style presets, CMF (VDI 3400, ISO 3864), part consolidation & A/B/C options (`/cad-product-design`) |

---

## Deterministic Scripts & Oracles (`core/scripts/`)

| Category | Pure-Stdlib & Ready Today (CI-Verified) | Optional Heavy Wrappers (`NOT_INSTALLED` if Absent) |
| :--- | :--- | :--- |
| **Calculations** | `iso281_bearing.py`, `vdi2230_bolt.py`, `fkm_linear.py`, `buckling_check.py`, `din743_shaft.py`, `weld_throat_calc.py`, `thermo_fluids.py`, `iso286_fits.py`, `tolerance_stackup.py`, `ashby_select.py`, `lookup_standard.py` | `CoolProp` / `fluids` / `ht` extensions (optional `docker/Dockerfile.sim`) |
| **Verification** | `check_mesh.py` (ASCII/Binary STL), `inspect_step_tree.py` (kernel-free STEP scanner), `audit_drawing_gps.py` (ISO-GPS 2026 linter) | `verify_brep_ocp.py`, `check_dfm_brep.py` (`cadquery-ocp`), `audit_param_rebuild.py` (SolidCraft/build123d) |
| **Simulation** | — | `gmsh_mesh.py`, `run_calculix.py`, `check_fem_plausibility.py`, `openfoam_case.py` |
| **Release & QA** | `validate_skill.py`, `check_i18n.py`, `lookup_preset.py`, `build_bom.py`, `export_manifest.py`, `evals/run_evals.py`, `scripts/sync_adapters.py`, `scripts/build_release.py` | `dpp_manifest.py` (extended ESPR/AAS metadata) |

See [`TEST_MATRIX.md`](./TEST_MATRIX.md) for the exact verification status, [`SECURITY.md`](./SECURITY.md) for MCP sandboxing and CVE guardrails, [`examples/03-bearing-housing-lb40ht/`](./examples/03-bearing-housing-lb40ht/) for a worked end-to-end calculation fixture, and [`docker/README.md`](./docker/README.md) for the optional heavy solver container.

---

## Companion Repository

- **[`Agent-PDM-PLM-Skill`](https://github.com/23parsival23/Agent-PDM-PLM-Skill)** — Dedicated skill for part numbering, revision rules, lifecycle states (`In Work → Released → Obsolete`), and ECN/ECO change control (intentionally separated from CAD modeling).

---

## CAD Backend & Format Coverage

- **Primary MCP reference:** **SolidCraft** (`.sc`, core tools + `--param-check strict` + `--allow-path` + atomic `batch` rollback + trap checklist)
- **Secondary backends:** **FreeCAD** (`.FCStd`), **Autodesk Fusion 360** *(build ≥ `2703.1.20` gate)*, **PTC Onshape**, **build123d / CadQuery** (`OCP`)
- **Format & loss matrix ([`cad-systems-formats.md`](./core/contracts/cad-systems-formats.md)):** Also covers **Siemens NX** (`.prt`, `.jt`), **SolidWorks** (`.sldprt`/`.sldasm`/`.slddrw`), **PTC Creo**, **CATIA / 3DEXPERIENCE**, **Inventor**, `STEP AP242`, `Parasolid`, `ACIS`, `IGES`, `3MF`, `STL`, `DXF`, `glTF`, `PDF`/`SVG`, and `URDF`/`OpenUSD`.

---

## Install (Major Coding Agents)

- **`npx skills` (universal):** `npx skills add 23parsival23/Agent-CAD-Skill`
- **Claude Code:** Copy `adapters/claude-code/.claude/skills/` to `~/.claude/skills/` (or project `.claude/skills/`), or register via `.claude-plugin/marketplace.json`. Optional hooks: `adapters/claude-code/.claude/settings.example.json`.
- **OpenAI Codex / Cursor / GitHub Copilot:** Copy `adapters/<agent>/` skill folders into `.agents/skills/` (or `.github/skills/` for Copilot).
- **Google Antigravity / Gemini CLI:**
  - *Direct from GitHub (CLI):*
    ```bash
    agy plugin install https://github.com/23parsival23/Agent-CAD-Skill
    ```
    *(Clones the current snapshot using root [`plugin.json`](./plugin.json); re-run after new releases to update.)*
  - *Recommended for Remote VMs — single toggleable plugin card:*
    ```bash
    python3 scripts/build_release.py --version v0.2.0 --target antigravity-plugin --out-dir dist
    ```
    Upload `dist/agent-cad-skill-antigravity-plugin-v0.2.0.zip` in Antigravity under **Plugins → Installed → + Create**. It bundles `plugin.json`, all 7 CAD skills, and `core/` (scripts, presets, norm data, contracts) as one toggleable `agent-cad-skill` card. *(Alternatively, place the unpacked folder under `~/.gemini/config/plugins/agent-cad-skill/` for machine-local use.)*
  - *Individual skills (flat 1-level):* Copy `adapters/gemini-antigravity/.agents/skills/*` into `~/.gemini/config/skills/` or project `.agents/skills/`.
  - *Optional MCP & hooks:* See `adapters/gemini-antigravity/mcp_config.example.json` & `hooks.example.json`.

---

## Repository Layout

```text
Agent-CAD-Skill/
├── skills/               # Authoritative English SSOT (7 flat skills, 1-level references/)
├── core/
│   ├── contracts/        # 9-class MCP contract, backend YAMLs, CAD format loss matrix
│   ├── data/             # source_status-tagged JSON norm datasets
│   ├── presets/          # 29 editable YAML presets (autonomy, manufacturing, cost template)
│   ├── scripts/          # calc/, verify/, sim/, release/ Python CLI tools
│   └── templates/        # design-brief.yaml, CAD_STATE.md, release-review-package.md
├── hooks/                # PreToolUse, PostToolUse, Stop, SessionStart(compact) gate scripts
├── adapters/             # Synced wrappers: Claude Code, Codex, Cursor, Copilot, Antigravity
├── evals/                # Trigger evaluation queries (trigger_evals.json)
├── examples/             # Planned end-to-end reference part walkthroughs
├── tests/                # Pure-stdlib unittest suite (12/12 passing)
├── locales/de/           # Synchronized German mirror (README.de.md + locales/de/skills/)
└── scripts/              # sync_adapters.py & build_release.py
```

---

## Quick Start & Validation

```bash
python3 core/scripts/release/validate_skill.py
python3 core/scripts/release/check_i18n.py
python3 -m unittest discover -s tests -v
python3 scripts/sync_adapters.py --check
python3 scripts/build_release.py --version v0.1.0 --out-dir dist
```

---

## Roadmap

- **Live Backend Verification:** Automated headless CI regression suite against SolidCraft CLI & FreeCAD/build123d (`audit_param_rebuild.py`, `±10%` rebuild stress tests).
- **Real Reference Fixtures (`examples/`):** Populate worked STEP/report walkthroughs for the FDM IP54 enclosure, CNC bracket, cast bearing housing (`LB-40-HT`), and LPBF hydraulic manifold.
- **Expanded Deterministic Calculators:** `din743_shaft.py`, `buckling_check.py`, `weld_throat_calc.py`, full `CoolProp` fluid lookup, and `pyLife` / `CalculiX` / `Gmsh` container pipelines.
- **Trigger & Silent-Failure Evals:** Automated benchmark runner measuring routing accuracy and silent-failure rates across major coding agents.
- **Companion Skill (Separate Repo):** Dedicated PDM/PLM, part-numbering, and ECN/ECO governance skill.

## License

Dual-licensed under **`MIT OR Apache-2.0`** (compatible with SolidCraft and Bosch pyLife). See [`LICENSE-MIT`](./LICENSE-MIT) and [`LICENSE-APACHE`](./LICENSE-APACHE).

## Liability Notice

This skill suite assists engineering workflows within the stated validity bounds of its underlying standards and scripts. It **never replaces** certified engineering sign-off, statutory conformity assessment, or physical testing of safety-critical products.
