# Springs, Retaining Rings, Snap Fits & Flexures

## Helical & Disc Springs (`DIN EN 13906` / `FKM Springs`)

- Check **solid height**, preload, working stroke, spring rate `c`, relaxation/fatigue, and **buckling risk** (guide long compression springs internally on a mandrel or externally in a sleeve).
- Specify end condition: closed & ground for square axial seating.
- Disc springs (`DIN 2093`): verify stacking orientation (series vs. parallel), guide-rod clearance, and lubrication.

## Retaining Rings (`DIN 471` Shaft / `DIN 472` Bore)

- Pull groove diameter `d_2`, width `m`, and max corner radius strictly from standard tables — never guess!
- Check remaining wall/shoulder thickness between groove and adjacent chamfer/end face under axial load.
- **Assembly clearance:** Provide plier access space to open/compress the ring during assembly and service.

## Snap Fits & Living Hinges (Injection Molding / Polymer AM)

- Verify maximum bending strain stays below material allowable strain (higher for `PP`/`PA` than `ABS`/`PLA`).
- Taper beam root or add generous fillet radius to reduce stress concentration.
- **3D-printing rule:** Orient snap hooks and living hinges **in the XY plane** — never load fragile snap arms across Z layer bonds!

## Compliant Mechanisms / Flexures

- Manufacture via **wire EDM**, precision milling, or LPBF. Avoid sharp inner corners; verify fatigue stress concentration and over-travel hard stops so users cannot yield the flexure.
