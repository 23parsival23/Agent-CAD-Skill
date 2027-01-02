---
name: cad-engineering-bom
description: >-
  Builds detailed engineering Bills of Materials (BOM) with make-or-buy
  classification, batch-size and cost-driver analysis, sourcing/lead-time risk
  assessment, and optional cost roll-up from user-supplied rates (never
  invents prices). Use when the user runs /cad-engineering-bom or asks for a
  BOM, cost breakdown, or sourcing analysis.
---

# CAD Engineering BOM, Cost & Sourcing (`/cad-engineering-bom`)

*Suite: v0.4.4 · Last updated: 2026-12-27*

Token rule: **run `build_bom.py` for roll-ups and open `bom-cost-sourcing.md` only when drafting sourcing/risk analysis.** Use plain engineering object names only (no PDM/PLM part numbering schemas here).

## Core Rules

1. **Zero Invented Prices:** Never fabricate currency prices or supplier quotes. Compute numeric cost totals **only** when the user supplies unit prices or editable shop rates (`core/presets/costs/rates.example.yaml`). Otherwise use qualitative cost bands (`LOW` | `MEDIUM` | `HIGH` | `UNVERIFIED`).
2. **Separate Make vs. Buy Clearly:** Split **custom / in-house parts** (machined, sheet metal, cast, printed, welded), **catalog / bought-in parts** (motors, rails, bearings, seals, valves), and **standard fasteners** (`DIN`/`ISO`).
3. **Sourcing & Risk Analysis:** Flag single-source/proprietary items, long-lead items, MOQ constraints, tight-tolerance cost cliffs, and `UNVERIFIED` specs/dimensions.
4. **Mass & Completeness Roll-Up:** Sum quantities and masses; cross-check against `inspect_step_tree.py` assembly occurrence counts when a STEP assembly exists!

## Workflow

1. Gather parts from `inspect_step_tree.py`, assembly inspection, `parameters.json`, or `design-brief.yaml`.
2. Classify each line item: `make` / `buy` / `standard`, process chain, material, mass, quantity, sourcing tier (`standard_catalog` | `multi_source_jobshop` | `specialized_single_source`), lead-time class, and cost band / optional user unit cost.
3. Run `python3 core/scripts/release/build_bom.py --input <bom.json> --out-dir <dir>` to emit `BOM.json`, `BOM.csv`, and `BOM.md` deterministically.
4. Add a concise executive summary highlighting **Top 3 cost drivers**, **Top sourcing risks**, **Make-vs-Buy switches**, and **Consolidation opportunities** (e.g., fewer bolt sizes/setups).

## On-Demand Lookup

| Trigger | Read |
| :--- | :--- |
| Cost-driver rubric, make-or-buy criteria, sourcing risk matrix, BOM JSON schema | [bom-cost-sourcing.md](./references/bom-cost-sourcing.md) |

## Scripts

- `python3 core/scripts/release/build_bom.py --input <bom.json> [--out-dir <dir>]` — deterministic mass, make/buy, sourcing-risk & optional user-price roll-up (`BOM.json`, `BOM.csv`, `BOM.md`).

## Validity Bounds

Qualitative cost bands and sourcing risks are engineering guidance, not binding procurement quotes. Confirm prices, MOQs, lead times, and REACH/RoHS compliance directly with suppliers before ordering.
