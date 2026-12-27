# Hybrid Process Chains, Allowances & Datum Continuity

Most precision industrial parts undergo **multiple sequential manufacturing stages**. Track every stage explicitly in `CAD_STATE.md` and `release-review-package.md`.

## Typical High-Value Chains

- **Metal-AM Precision Part:** `LPBF → De-powder → Stress relief (on plate) → Cut-off → Support removal → Optional HIP/aging → CNC rough/finish datums & seats → Grinding/honing/threads → NDT`
- **Hardened Precision Shaft:** `Turn (leave grinding stock + DIN 332 centers + DIN 509 reliefs) → Heat treat (case/quench) → Center-lap → Cylindrical grind (+ plunge-grind seal seat) → Balance/inspect`
- **Precision Mold/Flexure Insert:** `Rough mill → Harden → Surface grind datums → Wire/die-sinking EDM (with skim cuts) → Recast removal / polish`
- **Cast Housing:** `Sand/die cast (DCTG/GCTG/RMAG) → Shot blast → Rough/finish CNC datums & bores → Leak test → Mask & coat`
- **Welded Precision Frame:** `Laser cut/bend → Tack & weld (ISO 5817/13920) → Stress relief → Shot blast → Machine rail/motor datum pads → Coat (masked pads!)`

## Rules Across Stages

1. **Preserve datums:** Never machine away primary datum pads or `DIN 332` center holes needed for downstream grinding/CMM inspection.
2. **Explicit stage stock:** Document raw stock allowance (`+0.8–2.0 mm` post-LPBF, `+1.5–4.0 mm` casting `RMAG`, `+0.2–0.5 mm` post-heat-treat grinding, coating build-up offsets).
3. **Final-state clarity:** Mark unambiguously which dimensions are **as-built**, **pre-coat**, **post-heat-treat**, and **final inspected**.
