# 2D Drawing Checklist & Layout (`DIN ISO 128`, `ISO 7200`)

## Required Sheet Elements

- **Projection method:** First-angle projection (**Method E**, ISO symbol in title block) for European/German drawings.
- **Title block (`ISO 7200`):** Plain engineering part name (`bracket`, `plate`, `housing` — no PDM/PLM schema imposed here), material + exact DIN EN designation + condition, general tolerance callout (`ISO 2768:2026` + `ISO 22081`/`DIN 2769`), surface-default callout (`ISO 21920`), edge specification (`ISO 13715`), mass, scale, units (`mm`), revision letter/date, author/reviewer fields.
- **Views & Sections (`DIN ISO 128`):** Minimum views that fully define geometry without hidden-line clutter. Use full/half/offset sections for internal bores, O-ring grooves, undercut reliefs, and thin walls. Add detail views for reliefs (`DIN 509`/`76`) and retaining-ring grooves.

## Dimensioning & Inspection Hygiene

1. **Function first, manufacturing second, inspection third.** Never over-dimension a chain (leave closing gap or mark reference dimension `(X)`).
2. **One unambiguous place:** Do not duplicate the same dimension across views.
3. **Edge breakouts (`ISO 13715`):** State sharp/burr-free requirements explicitly (e.g., `+0.2/-0.2` or process-appropriate chamfer).
4. **Post-processing order:** Specify whether tolerances/threads apply **before or after** heat treatment, grinding, anodizing, plating, or powder coating.
5. **Extended (`depth_profile: extended`):** Add `CTQ`/`SPC` balloons, `ISO 2553` weld symbols, and `EN 10204 3.1` material-certificate notes.
6. **Automated check:** Run `audit_drawing_gps.py` on exported SVG/DXF/Markdown specs to catch legacy `ISO 1302` or undated `ISO 2768` strings.
