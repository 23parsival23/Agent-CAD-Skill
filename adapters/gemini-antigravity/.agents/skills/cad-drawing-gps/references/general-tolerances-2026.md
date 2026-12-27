# General Tolerances & 2026 Migration (`ISO 2768:2026`, `ISO 22081`, `DIN 2769`)

## Critical Migration Rules

Never write an **undated** `ISO 2768-mK` on a new drawing:
1. **`ISO 2768-2:1989` (form/position)** was withdrawn in 2021 and replaced by **`ISO 22081:2021` (`DIN EN ISO 22081:2022-10`)**. `ISO 22081` contains **no tolerance tables** — it requires an explicit general surface-profile tolerance relative to a complete datum system `[A|B|C]`.
2. **`DIN 2769`** supplies national tabular classes (`A`–`K`) usable together with `ISO 22081` in Germany.
3. **`ISO 2768-1:1989` (linear/angular sizes)** was withdrawn at ISO level on **9 November 2026** and replaced by **`ISO 2768:2026`** (no part suffix). It covers **linear sizes 0.5–4000 mm and angular sizes only** — excludes step/offset distances and drops Table 2 (broken edges; specify edges per `ISO 13715`!).
4. *Transitional note:* Confirm customer/DIN Media transition status (`DIN ISO 2768-1`) before release.

## Approved Title-Block Notation

- **Modern default (preferred):**
  `ISO 8015 | ISO 2768:2026-m | ISO 22081: ⌓ 0.4 [A|B|C] | ISO 13715`
  *(or pair `ISO 22081` with an explicit `DIN 2769` class).*
- **Legacy compatibility (only when explicitly requested):**
  `ISO 2768-mK (1989)` — **must carry `(1989)`!**

## Process-Specific General Tolerances

- **Castings (`DIN EN ISO 8062-3:2023-05`):** Specify linear casting grade `DCTG`, geometric grade `GCTG`, and machining allowance grade `RMAG A–K` separately (wall thicknesses typically 1 grade coarser). Example: `ISO 8062-3:2023 - DCTG 10 - GCTG 6 - RMAG F`.
- **Plastic molded parts (`DIN ISO 20457:2018` / `DIN 16742`):** Specify tolerance group `TG` based on polymer shrinkage and precision class (avoid blanket metal tolerances on plastics!).
- **Welded structures (`DIN EN ISO 13920`):** Specify length/angle class (`A`–`D`) and straightness/flatness/twist class (`E`–`H`), e.g., `ISO 13920-BF`.
