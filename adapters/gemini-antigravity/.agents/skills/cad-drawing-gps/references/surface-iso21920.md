# Surface Texture per `DIN EN ISO 21920`

`DIN EN ISO 21920-1/-2/-3` replaces the withdrawn standards **`ISO 1302`**, **`ISO 4287`**, **`ISO 4288`**, and **`ISO 13565`**.

## Mandatory Rules

- **Do NOT use:** obsolete N-classes (`N6`, `N7`), legacy `λ_c` notation, or `ISO 1302` citations on new drawings.
- **Use explicit parameters:** `Ra`, `Rz`, or `Rzx` (profile height/deviation) with evaluation length `l_e` and nesting indices `N_ic` / `N_is` when deviating from defaults.
- **Default acceptance rule:** **`T_max`** applies by default (no 16% rule unless explicitly specified).
- **Material-removal graphics:** Clearly distinguish *any process allowed*, *material removal required* (machining/grinding), and *material removal prohibited* (as-cast / as-printed / coated).
- **Lay direction:** Specify for sealing surfaces (e.g., rotary shaft seals require lead-free circumferential finish, no helical turning spiral!).

## Typical Starting Roughness Ranges (`TYPICAL_STARTING_VALUE`)

| Surface Function | Typical `Ra` (µm) | Typical Process |
| :--- | :--- | :--- |
| Non-critical / as-cast / LPBF as-built | 6.3–25 | Casting, LPBF, sand blast |
| Standard milled / turned faces | 1.6–3.2 | CNC milling/turning |
| Gasket / flange / sliding static seats | 0.8–1.6 | Finish milling/turning |
| Precision bearing seats / bores | 0.4–0.8 | Fine turning, reaming, grinding |
| Rotary shaft seal counterface (`DIN 3760`) | 0.2–0.5 *(lead-free!)* | Plunge grinding + ≥ 45 HRC |
| Hydraulic sliding / honing / lapping | 0.05–0.4 | Honing, lapping, superfinishing |

*Confirm exact `ISO 21920` callout syntax and acceptance rules before releasing `extended` drawings.*
