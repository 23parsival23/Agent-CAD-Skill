# Release Review Package — Pump Bearing Housing (`LB-40-HT`)

- **Object:** Pump bearing housing
- **Verdict:** `PASS_WITH_ASSUMPTIONS`
- **Material:** `EN-GJS-400-15` (`DIN EN 1563`) — switched from aluminum due to thermal fit loss!

## 1. Key Decisions (Design ADRs)
1. **Material switch (`Al` → `EN-GJS-400-15`):** Avoids `+67.5 µm` differential expansion exceeding `Ø90 H7` (`35 µm`).
2. **Bearing upgrade (`6208` → `6308`):** Raises `L10h` from `13,682.2 h` to `27,761.1 h` (target `≥ 25,000 h`).
3. **Cooling fins + warning `W017`:** Drops touch temperature from `97.2 °C` to `54.2 °C` under `1.0 m/s` fan flow.
4. **Hardened washer (`ISO 7090`, `dw=18 mm`):** Reduces `VDI 2230 R10` bearing pressure from `564.0 MPa` to `260.1 MPa` (`≤ 420 MPa`).

## 2. Process Chain & DFM
`Sand cast (ISO 8062-3:2023 DCTG 10 / GCTG 6 / RMAG F) → Shot blast → CNC datum pads & bores → Paint exterior (mask seats)`
- DFM status: **GREEN** (uniform 12–14 mm walls, 2° external draft, 3 mm machining stock on functional faces).

## 3. Evidence Files
- `design-brief.yaml`, `parameters.json`, `stackup-input.json`, `calc-report.json`, `drawing-spec.md`, `gps-audit.json`, `verification-report.md`, `export-manifest.json`.
