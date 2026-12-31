# FEM Post-Processing, Plot Selection & Concise Verification Report

## 1. Von Mises (`σ_v`) vs. Principal Stresses (`σ_1`, `σ_3`)

| Criterion | Von Mises (`σ_v`) | Principal Stresses (`σ_1`, `σ_3`) |
| :--- | :--- | :--- |
| **Best for** | **Ductile metals** (steel, Al, Ti) | **Brittle materials** (cast iron, ceramics, **most polymers**), welds, fatigue, cracks |
| **Sign (tension vs. compression)** | Lost (always `≥ 0`, blind to hydrostatic pressure) | Preserved (`+` tension, `−` compression) |
| **Allowable comparison** | Yield strength (`R_e` / `R_p0.2`) | `R_m` (tension) for `σ_1`; compressive strength for `σ_3` |

## 2. Plot Selection by Evaluation Goal & Failure Mode

| Goal / Failure Mode | Best Visualization | Limit / Reference |
| :--- | :--- | :--- |
| Critical stress zones (quick overview) | **Contour / fringe plot**, **isosurfaces** (above threshold) | Allowable stress / SF |
| Stiffness, clearance & collision | **Deformation plot** (both **scaled** AND **1:1**) | Max functional deflection (`mm`) |
| Load path & tension/compression | **Vector / arrow plot** (principal stress directions) | — |
| Interior thickness / notch stresses | **Section / clipping plot**, **XY path plot** | Local stress / gradient |
| Static yielding | **Safety-factor plot**, isosurfaces | `R_e` / `R_p0.2` |
| Ductile rupture | Plastic strain (`ε_pl` / `PEEQ`) + force–displacement curve | Elongation at break (`A`) |
| Brittle fracture / delamination | **`σ_1`** or **`σ_z`** with capped legend | `R_m` or Z-layer strength |
| Buckling / crippling | Scaled buckling mode + load factor | Critical load factor (`< 1.0`) |
| Vibration / time response | **Animation** (eigenmodes) + **XY frequency/time curves** | Resonance margin / `1σ–3σ` |
| Mesh quality audit | **Mesh plot** near fillets & holes | Jacobian / aspect ratio |

## 3. Four Golden Rules for Professional FEM Plots

1. **Never use auto-scale** for pass/fail plots — cap the upper legend explicitly at the allowable limit and highlight exceedances in a distinct warning color (e.g., magenta or black).
2. **Identical scale & camera** whenever comparing Design Variant A vs. Variant B.
3. **Clear legends** showing exact units (`MPa`, `mm`, `%`) and peak values.
4. **Light / white background** for legible reports and slide exports.

## 4. Concise 7-Section FEM Verification Report (2–3 Pages / 6–7 Slides)

1. **Title & Executive Summary:** Part, material, AM/process, load case (incl. temperature), and explicit verdict (*"PASS under condition X"* or `UNVERIFIED_PRELIMINARY`).
2. **Boundary Conditions & Assumptions *(Mandatory Image)*:** 3D setup showing forces (`N`), supports, **Z-print-direction arrow**, `E_c` / infill / temperature notes.
3. **Mesh Quality & Singularities:** Close-up at radii/holes + transparent triage of any numerical singularities.
4. **Deformation Check:** Total deflection (`mm`, creep case for sustained loads), actual vs. allowable (`1:1` + scaled).
5. **Strength & Interlayer Check:** `σ_z` / `σ_1` / Tsai-Wu with capped legend (plus `ε_1` where ductile).
6. **Bolted-Joint Detail Check:** Compressive `σ_3` under washer ring + hardware mitigation note (limiter, `DIN 9021`, `DIN 2093`, local `100%` infill).
7. **Summary & Manufacturing Spec Table:** `Criterion | Actual | Limit | Status` + binding print orientation, perimeters, infill, and fastener specs.
