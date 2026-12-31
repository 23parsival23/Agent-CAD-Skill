# Dynamic FEM: Modal, Vibration, Shock & Polymer Damping

> Thermoplastic stiffness is roughly `20–100×` lower than structural metals, placing early bracket natural frequencies squarely inside motor, fan, engine, and road excitation bands (`10–500 Hz`). All damping values below are `TYPICAL_STARTING_VALUE`.

## 1. Dynamic Analysis Decision Matrix

| Method | Typical Use Case | Key Standards / Profiles | Critical Setup / Limits |
| :--- | :--- | :--- | :--- |
| **Modal (standard & pre-stressed)** | **Mandatory baseline:** natural frequencies, mode shapes, resonance margin vs. motors/fans | Base for linear dynamics | Include **pre-stressed modal** after nonlinear bolt preload statics; verify `> 80–90%` effective mass participation |
| **Harmonic (FRF)** | Sinusoidal unbalance: motors, pumps, fans, sine sweeps | `DIN EN 60068-2-6`, `ISO 16750-3` Test I/II | Linear MSUP; damping **`ζ`** dominates peak amplification (`Q ≈ 1/(2ζ)`); no nonlinear contact chatter |
| **Random Vibration (PSD)** | Broadband stochastic excitation: vehicle chassis, transport, aerospace | `DIN EN 60068-2-64`, `ISO 16750-3` Test I/IV | Strictly linear base excitation; delivers `1σ` RMS & `3σ` peaks + spectral fatigue (Dirlik/Steinberg) |
| **Transient Implicit** | Defined shock pulses (`6–18 ms`) without hard impact contact | `DIN EN 60068-2-27` (half-sine), `ISO 16750-3` | Unconditionally stable; Full handles nonlinear contacts + Rayleigh damping; SRS is fast linear alternative |
| **Transient Explicit** | Short hard impacts (`< 5 ms`), drop tests, fracture/delamination | `ISO 16750-3` drop, `IEC 60068-2-31` | Conditionally stable (**CFL criterion**); full contact & failure nonlinearity |

### CFL Timestep Trap with Metal Inserts (Explicit Dynamics)
Wave speed in steel (`c ≈ 5172 m/s`) is `~3–4×` faster than typical FDM polymers (`PETG ≈ 1255 m/s`, `PLA ≈ 1555 m/s`, `PA-CF ≈ 2613 m/s`). A finely meshed steel screw, washer, or brass insert collapses the global stable explicit timestep `Δt`. Model tiny metal inserts/washers as **rigid bodies** (or apply controlled selective mass scaling) so they do not multiply solve time needlessly.

## 2. Realistic Structural Damping `ζ` (Avoid Non-Conservative `5–10%` Assumptions!)

Blanket `ζ = 5–10%` assumptions for rigid engineering thermoplastics at room temperature are **dangerously non-conservative**. Use measured/conservative ranges (`TYPICAL_STARTING_VALUE`, loss factor `η = tan δ ≈ 2ζ`):

| Material / Condition | Typical Measured `ζ` (`RT 20–25 °C`) | Recommended Conservative FEM `ζ` | Notes |
| :--- | :---: | :---: | :--- |
| **Steel / Aluminum** (reference) | `0.05–0.2%` (material) / `~1–2%` (bolted) | `0.5–1.0%` | Micro-slip friction in joints dominates |
| **FDM `PLA`** | `0.8–2.1%` | `1.5%` (bare) – `2.0%` (bolted) | Rises steeply near `T_g` (`55–60 °C`) as stiffness collapses |
| **FDM `ABS`** | `0.7–2.5%` (`100%` infill: lower; `40%`: higher) | `1.5–2.0%` | Higher infill lowers damping |
| **FDM `PETG`** | `1.0–2.2%` | `1.5–2.0%` | Moderate viscoelastic damping |
| **FDM `ASA`** | Limited EMA data (analog to `ABS`) | `1.5–2.0%` | Engineering assumption (`UNVERIFIED`) |
| **FDM `PA-CF` (short fiber)** | `~0.9–2.0%` | `1.0–1.5%` (dry) – `2.0%` (cond.) | Moisture increases damping in `PA6` |

- **Infill effect:** Lower infill density generally increases damping (`40%` vs `100%`) at the expense of stiffness and strength. Do **not** print under-extruded/cold layers to "gain damping" — that destroys interlayer bond strength.

## 3. Remote Point Mass Best Practices

- Represent attached heavy components (motors, sensors, PCBs, connectors) as **Remote Point Masses** located at their true **center of gravity (CoG)** with realistic mass moments of inertia (`I_xx, I_yy, I_zz`).
- Connect to the mounting holes/pad with a **distributing/deformable coupling** (RBE3-like) rather than a rigid spider (RBE2-like) so the bracket flange is not artificially stiffened!
