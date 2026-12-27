# Mandatory Verification & Visual Review (*Measure-then-Claim*)

Every CAD task ends with this checklist. Empirical studies show single-shot CAD agents report false success unless measurements precede claims.

## 1. Numeric Geometry Verification (Before Any Visual Claim)

- **Preferred:** `verify_brep_ocp.py <part.step>` — verify valid closed solid, body count, volume, surface area, center of mass, inertia tensor, bounding box, minimum clearance.
- **Fallback (mesh / no OCP):** `check_mesh.py <part.stl>` — verify manifold/watertightness, triangle count, bounding box (`mm` sanity!), signed volume, consistent normals.
- **Backend Measure:** Compare backend `measure` values against target dimensions in `design-brief.yaml` / `parameters.json`.
- **Unit Sanity:** Confirm expected order of magnitude (`mm` vs `m` = 1000×; `mm` vs `inch` = 25.4×).

## 2. Parametric Rebuild Stress Test

- Where CLI automation is available (`SolidCraft --headless` or `build123d`), run `audit_param_rebuild.py` varying 1–3 driving parameters by **±10%**. Fail if features break or volume changes unexpectedly.

## 3. Multi-View & Section Visual Inspection

Generate and inspect at minimum:
- **Isometric** (overall form, orientation, obvious floating/missing features)
- **Orthogonal views:** Front, Top, Right (silhouette, hole alignment, symmetry)
- **Section cut(s):** Through every critical bore, bearing seat, O-ring groove, wall-thickness transition, internal channel, or threaded boss
- **Assembly extreme states:** Check interference at min/mid/max stroke for moving parts, drag chains, doors, and linkages.

## 4. Deliverables & Release Review Package

Write `verification-report.md` and `release-review-package.md` so the human engineer can approve in **2–5 minutes**:
- Executive summary & `PASS` / `PASS_WITH_ASSUMPTIONS` / `FAIL` verdict
- Brief-vs-measured table (target, measured, delta, status)
- Process chain & DFM traffic light (`GREEN` / `AMBER` / `RED`)
- Open `ASSUMPTION` and `UNVERIFIED` items (highlighted at the top!)
- Links to renders/sections and SHA-256 export manifest (`export_manifest.py`)
