# Topological Naming Problem (TNP) Prevention & Hygiene

Even with modern TNP heuristics (e.g., FreeCAD 1.0/1.1), referencing volatile solid face/edge IDs (`Face12`, `Edge7`) causes rebuild failures when dimensions change.

## Rules

1. **Datum Planes Over Solid Faces:** Place sketches on origin planes or offset parametric datum planes anchored to named parameters — never directly on arbitrary pocket/extrude faces.
2. **Fully Constrained Sketches (`DOF = 0`):** Close loops cleanly, no duplicate overlapping segments, no self-intersections.
3. **2D Radii Over Late 3D Fillets:** Put constant profile corner radii inside the 2D sketch where practical; isolate true 3D fillets in `Quarantine`.
4. **Named Parameters First:** Use descriptive lowercase `snake_case` names with units (`wall_t`, `bore_d`, `bolt_pitch_x`, `axis_h`). Never reference raw spreadsheet cell coordinates.
5. **Surgical Edits:** Change parameters or edit specific timeline steps instead of deleting and recreating whole parts.
6. **Rebuild Stress Test:** After finishing a part, vary 1–3 key driving parameters by `±10%` and confirm clean rebuild (then restore nominal values).
