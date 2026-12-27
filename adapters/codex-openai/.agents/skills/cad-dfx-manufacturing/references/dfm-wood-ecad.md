# 2.5D Wood / Sheet Goods & ECAD ↔ MCAD Integration

## 2.5D Wood / Panel CNC Routing

- **Real material thickness:** Never assume nominal plywood/MDF equals exact CAD thickness (e.g., nominal `18 mm` birch ply measures `~17.6–18.4 mm`). Parameterize `sheet_t` and design forgiving slot clearances/tolerances!
- **Internal corners (dogbones / T-bones):** Add **dogbone or T-bone reliefs** (`R ≥ r_bit`) to every mating pocket/tenon corner so square panels seat flush.
- **Grain & edge banding:** Respect grain orientation for bending/aesthetics and deduct edge-banding thickness where tight.
- **Tabbing & hold-down:** Flag tiny parts that lose vacuum hold-down on router beds.

## ECAD ↔ MCAD Integration (e.g., KiCad PCB Enclosures)

- **Import exact PCB STEP** (board outline, tall components, connectors, mounting holes) — never guess connector positions!
- **Keep-out zones:** Reserve clearance around tall capacitors, heatsinks, RF antennas *(keep metal away!)*, LEDs/light pipes, and test pads.
- **Standoffs & mounting:** Match `M2`/`M2.5`/`M3` holes with PCB copper keep-out rings; avoid crushing board edge with sharp ribs.
- **Connector apertures:** Add outer plug-housing recess clearance (not just the PCB receptacle cutout — molded USB/RJ45 overmolds are much wider!).
- **Thermals & ESD:** Provide vents/heat pads aligned with hot ICs and keep adequate creepage/clearance from live mains traces.
