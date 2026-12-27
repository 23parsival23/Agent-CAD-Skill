# Reference Walkthroughs (`examples/`)

Use these directories as future end-to-end regression fixtures (keep geometry/CAD binaries out of Git or track via Git LFS when added):

1. `01-enclosure-fdm-ip54/` — Polymer AM housing with O-ring groove (`ISO 3601`), heat-set inserts, and ECAD PCB STEP clearance.
2. `02-bracket-cnc-vdi2230/` — CNC aluminum bracket with bolted flange (`VDI 2230`) and `±10%` RMS rebuild check.
3. `03-bearing-housing-lb40ht/` — Cast `EN-GJS-400-15` bearing housing (thermal fit mismatch vs. aluminum, `ISO 281`, `ISO 13732-1` fins, `VDI 2230` R10 washer fix, axial stack-up, `ISO 2768:2026` + `ISO 22081` + `ISO 21920`).
4. `04-lpbf-manifold-hybrid/` — Metal-AM (`LPBF`) hydraulic manifold with powder-escape ports, conformal flow channels, build-plate stress relief, and CNC-finished datum pads.
