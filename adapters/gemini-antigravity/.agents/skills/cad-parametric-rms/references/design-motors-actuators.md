# Motors, Gearmotors & Actuators

> **Anti-hallucination rule:** Never guess IEC/NEMA flange patterns, pilot diameters, shaft keyways, or cylinder mounting dimensions — import vendor STEP or read verified datasheets. Mark missing values `UNVERIFIED`.

## Electric Motors & Gearmotors (Servo, Stepper, IEC B3/B5/B14, Linear/Torque)

- **Mounting interface:** Check pilot register fit, flange flatness/runout, bolt pattern & thread engagement, and frame clearance for bolting tools.
- **Coupling & shaft:** Account for allowable radial/angular/axial misalignment, torsional stiffness (servo accuracy!), and shaft-end clearance.
- **Connectors & cables:** Orient motor/encoder connector outlets away from walls/moving axes; reserve straight cable exit + **minimum bend radius** + plug-unplug hand clearance!
- **Cooling & environment:** Keep fan intake/exhaust unobstructed (typically ≥ 1× fan spacing or vendor spec). Check mounting orientation for gearbox oil-level plugs and motor condensate drains.
- **Service:** Ensure brake/encoder/manual-release access without removing the whole machine frame.

## Pneumatic, Hydraulic & Electric Cylinders

- Check **buckling** at full extension under compressive load.
- Use clevis/spherical bearings or floating couplings to eliminate **side loads** causing rod-seal wear.
- Reserve clearance for **magnetic reed/Hall switches**, end-position dampers, fittings/throttle valves, and full hose sweep across stroke.
