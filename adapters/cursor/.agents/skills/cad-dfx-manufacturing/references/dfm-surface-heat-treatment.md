# DFM: Surface & Heat Treatment (Post-Processing)

> **Golden rule:** Always state on the drawing whether tolerances, fits, and threads apply **BEFORE** or **AFTER** heat treatment / coating!

## Heat Treatments

- **Stress relief (`Spannungsarmglühen`):** Critical after welding, heavy roughing, or LPBF (keep on build plate during stress relief!).
- **Quenching & tempering / case hardening / induction / nitriding:** Specify **hardness value + scale** (`HRC`/`HV`), **case depth (`Eht`/`Nht`)**, and expect distortion (add **grinding allowance `0.2–0.5 mm/side`**!). Keep sharp section jumps minimal to avoid quench cracks.
- **Hydrogen embrittlement:** Mandatory bake-out note for high-strength steels (`≥ 10.9` / `> 32 HRC`) after acid pickling or electroplating!

## Coatings & Surface Treatments (Allowance & Masking!)

| Treatment | Typical Build-Up (`TYPICAL_STARTING_VALUE`) | Design / Masking Action |
| :--- | :--- | :--- |
| **Clear / color anodizing (Type II)** | `~5–25 µm` (~50% penetrates, ~50% builds!) | Mask tight bores/threads (`< H7`) if critical |
| **Hard anodizing (Type III)** | `~25–60 µm` (~50% build-up/side!) | **Must pre-machine undersize/oversize** or mask seats |
| **Zinc plating / electroless Ni** | `~5–25 µm/side` | Watch hydrogen embrittlement; oversize internal threads |
| **Powder coating / e-coat** | `~60–120 µm/side` (powder), `15–30 µm` (e-coat) | **Always mask** datum pads, bearing seats, ground pins, threads, earth points! |
| **Black oxide / passivation** | `< 1–2 µm` (negligible build-up) | Verify drain holes so trapped liquid never bleeds out |

- **Rack / drain / vent holes:** Blind cavities and welded tubes need vent/drain holes for hot-dip galvanizing, e-coat, or anodizing baths!
- *Extended (`depth_profile: extended`):* Specify corrosion category (`DIN EN ISO 12944-2` C1–C5/CX), salt-spray target (`ISO 9227`), food/medical compliance, and `EN 10204 3.1` certs.
