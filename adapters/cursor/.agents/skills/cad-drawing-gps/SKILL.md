---
name: cad-drawing-gps
description: >-
  Specifies ISO-GPS (2026 edition: ISO 2768:2026, ISO 22081, DIN 2769,
  ISO 14405-1:2026, ISO 5459:2024, ISO 21920), ISO 286 fits, tolerance stack-ups
  (worst-case, RSS, Monte Carlo), and 2D/3D drawing reviews. Use for tolerancing,
  fits, surface texture callouts, datum systems, or technical drawing checks.
---

# Technical Drawings, Tolerancing & ISO-GPS (2026)

*Suite: v0.4.2 · Last updated: 2026-12-27*

Token rule: **open ONLY the single reference needed for the active callout or tolerance problem.** Never load full tolerance JSON files into context — run the Python calculators.

## Workflow

1. **Choose Tolerance System Explicitly (No Undated Legacy Callouts!):**
   - Modern default: `ISO 8015` + `ISO 2768:2026-m` (linear/angular sizes only) + `DIN EN ISO 22081` with explicit surface profile & datum system `[A|B|C]` (or `DIN 2769` class A–K).
   - Legacy compatibility only: strictly dated `ISO 2768-mK (1989)`.
2. **Establish 3-2-1 Datum System (`DIN EN ISO 5459:2024`):** Functional, machinable, inspectable primary/secondary/tertiary datums.
3. **Separate Size vs. Non-Size Features (`ISO 14405-1:2026-05` / `-2`):** Sizes use `±`/ISO 286 (add envelope `Ⓔ` where pairing requires it). Positions, center distances, and steps use TED + geometric tolerance (`ISO 1101`).
4. **Surface Texture (`DIN EN ISO 21920`):** Never emit obsolete `ISO 1302` N-classes or `λ_c` notation. Use `Ra`/`Rz`/`Rzx`, `l_e`, `N_ic`/`N_is`, `T_max` default.
5. **Run Tolerance Stack-Up:** Execute `tolerance_stackup.py` (worst-case, RSS, Monte Carlo + variance share) before tightening any manufacturing tolerance.
6. **Extended Mode (`depth_profile: extended`):** Add full `ISO 21920` surface callouts, `ISO 2553` weld symbols, and `CTQ`/`SPC` inspection tags.

## On-Demand Lookup (Open ONE File Only When Needed)

| Trigger | Read |
| :--- | :--- |
| ISO 8015, ISO 1101, ISO 5459:2024 datums, ISO 14405-1:2026/-2/-3, ISO 2692 (MMR/LMR), ISO 14253-1 | [iso-gps-core-2026.md](./references/iso-gps-core-2026.md) |
| Migration `ISO 2768-1/-2` → `ISO 2768:2026` + `ISO 22081` + `DIN 2769`; casting (`ISO 8062-3`), plastic (`ISO 20457`), weld (`ISO 13920`) | [general-tolerances-2026.md](./references/general-tolerances-2026.md) |
| Surface texture `DIN EN ISO 21920-1/-2/-3` (replaces ISO 1302/4287/4288) | [surface-iso21920.md](./references/surface-iso21920.md) |
| 2D views (DIN ISO 128 Method E), sections, ISO 7200 title block, dimensioning checklist | [drawing-standards-hoischen.md](./references/drawing-standards-hoischen.md) |

## Scripts (Emit Compact JSON)

- `python3 core/scripts/calc/tolerance_stackup.py --input <chain.json>` — worst-case, RSS 3σ, Monte Carlo + variance contribution.
- `python3 core/scripts/calc/iso286_fits.py --nominal <mm> --it <grade> --hole <sym> --shaft <sym>` — IT-grade math & verified fit lookup.
- `python3 core/scripts/verify/audit_drawing_gps.py <file.svg|dxf|md>` — detects undated `ISO 2768` and legacy `ISO 1302` strings.

## Validity Bounds

Note that DIN Media transitional alignment between `DIN ISO 2768-1` and `ISO 2768:2026` should always be confirmed against the customer's drawing standard. Flag unverified custom fit entries as `UNVERIFIED`.
