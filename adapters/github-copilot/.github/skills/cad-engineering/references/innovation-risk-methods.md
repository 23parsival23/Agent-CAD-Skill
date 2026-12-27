# Innovation, Evaluation & Risk Methods

Load only during Gate 1 (concept phase) or when resolving an engineering contradiction.

## Requirements List (Lasten-/Pflichtenheft)

- Label every requirement strictly as **Demand (`F`)** (fixed or range value + verification method) or **Wish (`W`)** (weighted preference).
- Quantify loads, speeds, temperature range, media, envelope, service life, batch size, and target process.

## Function Structure & Morphological Matrix

1. Abstract away from preconceived part shapes ("bracket", "housing"). Express flows of **material, energy, and signal**.
2. List 2–3 physical working principles per sub-function and combine viable solutions (exclude incompatible pairs explicitly).

## Contradiction Resolution (TRIZ VDI 4521 / Bionics VDI 6220)

- When goals conflict (e.g., high stiffness vs. low mass, tight sealing vs. low friction), separate conflicting demands in **space, time, condition, or system level**.
- Apply lightweight bio-inspired structures (ribs, hollow sections, organic load paths) only if manufacturable in the chosen process (e.g., casting, LPBF, polymer AM).

## Technical-Economic Evaluation (VDI 2225)

- Score **technical value (`x`)** and **economic value (`y`)** separately (normalized `0–1`, `> 0.7` target; avoid high imbalance).
- Document why the winning concept beats runner-up alternatives in a 3-bullet Design ADR inside `release-review-package.md`.

## Short DFMEA (AIAG-VDA 7-Step, 2019)

1. Planning & scope → 2. Structure → 3. Function → 4. Failure chain (**Cause → Failure Mode → Effect**) → 5. Risk (`S`, `O`, `D` → **Action Priority `AP`: High / Medium / Low**; never legacy RPN!) → 6. Optimization → 7. Documentation.
- **Hard stop:** Any unmitigated item with **Severity `S = 9–10`** and **`AP = High`** blocks release until mitigated or formally signed off.
- *Extended mode (`depth_profile: extended`):* expand to full `dfmea-aiag-vda.yaml` + CE/Machinery Regulation safety checklist.
