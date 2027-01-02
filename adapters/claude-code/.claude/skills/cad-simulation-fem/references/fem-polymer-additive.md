# FEM for 3D-Printed & Polymer Parts (Anisotropy, Creep, Fatigue & Bolts)

> All numeric ratios, creep factors, and strain limits are `TYPICAL_STARTING_VALUE` — verify against filament/resin datasheets, print orientation, temperature, and prototype coupon tests.

## 1. Failure Criteria & Post-Processing by AM Process

Never rely on von Mises stress (`σ_v`) alone for 3D-printed polymers: it hides **layer anisotropy** and **tension/compression asymmetry**.

| Process / Material Class | Recommended Result Plot | Dominant Failure Mode |
| :--- | :--- | :--- |
| **FDM — brittle (`PLA`, CF-blends)** | Normal stress **`σ_z`** + **`σ_1`** (or **Tsai-Wu** index `> 1.0`) | Interlayer delamination, brittle fracture |
| **FDM — ductile (`PETG`, `ABS`, `ASA`, `PA`)** | Normal stress **`σ_z`** + max principal strain **`ε_1`** (or **Tsai-Wu**) | Delamination, yielding / crazing |
| **SLA / DLP (standard / tough resin)** | **`σ_1`** capped at tensile strength (nearly isotropic) | Brittle fracture |
| **SLS / MJF (`PA12`, `PA11`)** | **`σ_1`** or **`ε_1`** (largely isotropic) | Tensile cracking |
| **TPU / elastomers** | **`ε_1`** + **1:1 deformation plot** | Functional loss from excessive deflection |

### Practical FDM Rules
1. **Align local Z-axis** strictly perpendicular to the planned print layers.
2. **Infill assumption:** Standard solid FEM models `100%` dense material. For partial infill (e.g., `25%` + 3 perimeters), either use a shell/core representation or raise safety factor (`S ≥ 2.5–3.0`).
3. **Pragmatic isotropic fallback:** When no orthotropic material card is available, plot **`σ_1`** and cap the legend maximum conservatively at **Z-interlayer tensile strength** (often only `40–60%` of datasheet XY tensile strength).

## 2. Creep & Sustained Load (Secant / Creep Modulus Method)

Linear-static FEM has no time axis. Model long-term deflection and creep using a reduced **creep modulus (`E_c`)** copy of the material card and compare against derated allowable stress or strain (`~23 °C`, solid, `TYPICAL_STARTING_VALUE`):

| Polymer | Creep Risk | `E_c` (% of Datasheet `E`) | Allowable Sustained Tension (% of Short-Term `R_m`) | Recommended Strain Limit `ε_allow` |
| :--- | :--- | :---: | :---: | :---: |
| **`PLA`** | **Very high (critical)** | `20–35%` | max `15–20%` (often `< 8 MPa`) | `≤ 0.5%` |
| **`PETG`** | Medium | `40–55%` | `25–35%` | `≤ 0.8–1.0%` |
| **`ABS` / `ASA`** | Low–medium | `50–65%` | `30–40%` | `≤ 1.0–1.5%` |

- **Temperature warning:** Elevated temperature sharply reduces `E_c` (`PLA` loses nearly all sustained-load capacity above `~40–45 °C`).
- **Z-direction sustained load:** Halve the allowable sustained stress again if load pulls across print layers (`σ_z`).

## 3. Cyclic Fatigue & Self-Heating

- Evaluate **XY** (`σ_1` / `σ_v` vs. XY S–N curve) and **Z** (`σ_z` vs. derated Z S–N curve) **separately**.
- For variable load spectra, use **Palmgren-Miner** linear damage with a conservative FDM limit of **`D = 0.3–0.5`** (instead of `1.0`) due to print scatter.
- **Hysteretic self-heating:** If dominant excitation frequency **`> 10 Hz`** at cyclic strain amplitude **`> 0.15–0.20%`**, raise assumed operating temperature by `+10–15 K` or verify by prototype thermography.

## 4. Polymer Bolted-Joint FEM Setup (4 Steps)

1. **Split washer face:** Split an annular ring matching the exact washer OD on the clamp face.
2. **Compression-only rear support:** Assign **compression-only** (or frictionless) support to the mounting back face so the bracket lifts realistically on the tension side instead of gluing flat.
3. **Clamp / bolt loading:** Apply `Fixed Support` **only** to the washer ring (fast screening) or use a **Bolt Connector / `*PRE-TENSION SECTION`** with realistic preload.
4. **Bore interior:** Leave free when friction carries shear; use a cylindrical/pin support (axially free) only for fitted/shear-loaded pins.
- **Local checks:** Inspect compressive **`σ_3`** under the washer ring.
- **Heat-set inserts:** Never mesh fine screw threads; model a simplified brass cylinder (bonded contact) or distribute force over the cylindrical insert sleeve.

## 5. Anti-Creep & Anti-Loosening Hardware Measures

- **Metal compression limiters / bushings (gold standard):** Length matched to flange thickness creates a **metal-to-metal** clamp path so the polymer is located without being crushed.
- **Load-spreading washers (`DIN 9021`):** Greatly reduce bearing stress under the fastener head.
- **Disc springs (`DIN 2093`):** Retain preload as polymer relaxes. *(Split lock washers `DIN 127` are ineffective.)*
- **Form-fit shear features:** Pins, lips, or shoulders carry shear loads so bolts only need light clamping force.
- **Slicer modifier:** Local `100%` infill (or `5–6` perimeters) around the full washer footprint.
- **Chemical ESC warning:** Many anaerobic threadlockers (e.g., standard Loctite grades) chemically attack **`ABS`, `ASA`, and `PC`** and trigger environmental stress cracking. Use mechanical locking (`DIN 985`) or explicitly plastic-compatible grades!
