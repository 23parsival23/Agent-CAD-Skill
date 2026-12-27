# ISO-GPS Core Rules (2026 Edition)

## Fundamental Principles

- **Independence Principle (`DIN EN ISO 8015`):** Default on ISO drawings. Two-point local size (`LP`) applies independently of form; size tolerance does **not** automatically bound form error.
- **Envelope Requirement (`Ⓔ`):** Add explicitly where mating clearance/assembly requires form to stay within the MMC boundary (e.g., `Ø90 H7 Ⓔ`).
- **Material Modifiers (`ISO 2692`):** Use `Ⓜ` (MMR) or `Ⓛ` (LMR) only when bonus tolerance preserves assembly function (e.g., clearance-hole position).

## Size vs. Non-Size Features (`DIN EN ISO 14405-1:2026-05` / `-2` / `-3`)

- **Size features (`14405-1:2026-05`):** Cylinders, spheres, two parallel opposite faces (widths, bores, shafts). Tolerance with `±` or `ISO 286` (support stacked specs and modifiers like `GG`, `GN`, `LP`, `Ⓔ`).
- **Non-size features (`14405-2`):** Center distances, step lengths, offsets, wall positions. **Never** use ambiguous `±` tolerances — specify **Theoretically Exact Dimensions (TED)** in boxes plus `ISO 1101` geometric tolerances (position, profile).
- **Angular sizes (`14405-3`):** Separate angular size from orientation.

## 3-2-1 Datum System (`DIN EN ISO 5459:2024`)

- **Primary datum `A`:** Largest/functionally controlling planar surface (3 contact points; constrains 1 translation + 2 rotations).
- **Secondary datum `B`:** Locating plane/axis/dowel hole (2 points; constrains 1 translation + 1 rotation).
- **Tertiary datum `C`:** Anti-rotation plane/slot/second dowel hole (1 point; constrains final DOF).
- Datums must be **functional, machinable, and inspectable** — never pick a cosmetic or parting-line face.

## Fits (`ISO 286-1`) & Measurement Uncertainty (`ISO 14253-1`)

- Prefer **Hole Basis** (`H`) unless standard shafts dictate **Shaft Basis** (`h`).
- Typical starting fits: loose clearance `H11/c11`, running `H7/f6–g6`, sliding `H7/h6`, transition/locating `H7/k6–m6`, interference press `H7/p6–s6` (verify thermally for dissimilar metals!).
- Account for measurement uncertainty (`ISO 14253-1`) when specifying tolerances tighter than `IT6`.
