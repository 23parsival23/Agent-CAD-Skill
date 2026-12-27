# Bolted Joints (`VDI 2230` Parts 1–3)

Apply `VDI 2230 Part 1:2015-11` for high-strength single bolted joints (extend with `Part 2:2014-12` for multi-bolt load distribution and `Part 3 Draft 2024-07` for assembly/friction guidance).

## 14-Step Chain (`R0`–`R13`)

- **R0:** Preliminary sizing (thread size `M`, class `8.8`/`10.9`/`12.9`).
- **R1:** Tightening factor `α_A` (torque wrench ≈ `1.6`, angle-controlled ≈ `1.2`, impact ≈ `2.5–4.0` — verify!).
- **R2:** Minimum clamp force `F_K,erf` against joint opening, slipping, and leakage.
- **R3:** Bolt compliance `δ_S`, clamped-part compliance `δ_P` (deformation cone), load factor `Φ_n`.
- **R4:** Embedding loss `F_Z` (depends on surface count & roughness!).
- **R5–R6:** Minimum/maximum assembly preload `F_M,min`, `F_M,max`.
- **R7:** Assembly yield check (90% `R_p0.2` under combined tension + torsion).
- **R8–R9:** Operating load & fatigue alternating stress `σ_a ≤ σ_ASV`.
- **R10:** **Surface pressure `p_max ≤ p_G` under head/nut!** *(Common failure in aluminum/cast-iron flanges — add hardened washers `ISO 7090` / `ISO 7089` when exceeded!)*
- **R11:** Minimum thread engagement `m_eff` (prevent thread stripping in softer internal threads like aluminum!).
- **R12:** Slip safety under transverse load `F_Q`.
- **R13:** Tightening torque `M_A` (specify thread/head friction `μ_G`, `μ_K` and lubrication state on drawing!).

## Common CAD Pitfalls

- Ensure wrench/socket clearance envelope (Allen/Torx/hex socket + swing arc) in `Detail` stage.
- Avoid excessive clamp-length-to-diameter ratio `< 3` when fatigue loading dominates.
- Never omit thread engagement margins in blind holes (drill depth > tap depth > bolt engagement + tip).
