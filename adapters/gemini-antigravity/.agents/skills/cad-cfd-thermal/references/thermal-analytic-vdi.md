# 1D Thermal Sizing (`VDI Heat Atlas`) & Touch Safety

## Core Workflow

1. Evaluate **real temperature/pressure fluid properties** (e.g., via `CoolProp` — never room-temperature air/water at 100 °C!).
2. Include **all three heat-transfer paths:** conduction ($Q = \lambda A \Delta T / L$), convection (free: Churchill-Chu; forced: Gnielinski/Dittus-Boelter — verify `Re`/`Ra`/`Pr` validity!), and **thermal radiation** ($Q = \varepsilon \sigma A (T_s^4 - T_\infty^4)$ — often **> 50%** of free convection on painted/anodized metal!).
3. Compute fin efficiency $\eta_f$ before crediting full fin area.
4. Check **thermal expansion** ($\Delta L = \alpha L \Delta T$) on bearing seats, long rails, and multi-material joints.

## Touch-Temperature Safety (`DIN EN ISO 13732-1`)

- Uncoated/painted metal can cause burn injury starting around **51 °C** (1 min contact).
- Typical industrial brief-accidental-contact target: **≤ 60–65 °C** on accessible housing surfaces.
- Above limit: add insulation/guards, increase cooling surface, **and** mark warning sign `W017` (`ASR A1.3`).
