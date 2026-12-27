# Strength Verification (`FKM 7th ed.`, `pyLife`) & Stability

## Hypothesis Selection

- **Ductile metals:** von Mises (`σ_v`); conservative check with Tresca.
- **Brittle castings / ceramics:** Principal normal stress hypothesis.
- **Composite laminates:** `VDI 2014` failure criteria (never isotropic von Mises!).

## FKM Guideline Linear (7th ed. 2020, VDMA)

State the applied edition explicitly in every report.
- **Validity bounds:** Steel `−40..500 °C`, cast iron `−25..500 °C`, aluminum `−25..200 °C`, non-corrosive medium, cyclic fatigue `≥ 10^4` cycles.
- **Static check:** Nominal (`Ch. 1`) or local stress (`Ch. 3`), size factor `K_d`, temperature factor `K_T`, plastic notch factor `n_pl`, safety factor `j_ges` (include casting factor `j_G` when NDT is omitted). Pass: `a_BK,s ≤ 1.0`.
- **Fatigue check:** Cyclic load (`Ch. 2`/`Ch. 4`), notch sensitivity `K_WK` (Siebel & Stieler), roughness `K_R`, surface-layer `K_V`, mean-stress sensitivity `M_σ`, Miner cumulative damage for variable spectra. Pass: `a_BK,D ≤ 1.0`.
- **Escalation to `FKM Nonlinear (2nd ed. 2025)`:** If linear `a_BK > 1.0` or low-cycle fatigue (`10..10^4` cycles), escalate to `pylife_fatigue.py` (Bosch `pyLife`: Rainflow, Ramberg-Osgood, local strain).

## Stability / Buckling (Excluded from FKM!)

FKM **excludes** stability failure. Always run separate checks for:
- Slender struts / rods / cylinders under compression: **Euler** ($\lambda > \lambda_0$) / **Tetmajer** or `EN 1993` buckling curves.
- Thin webs / gussets / sheet plates: **plate buckling** checks.
- Long rotating lead/ball screws: critical bending speed + buckling!
