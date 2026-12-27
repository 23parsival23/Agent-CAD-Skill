#!/usr/bin/env python3
"""Fillet weld throat screening calculator with ISO 5817:2023 quality-class notes (pure stdlib)."""
from __future__ import annotations

import argparse
import json
import math

# Typical design shear resistance baseline (EN 1993-1-8 / S235/S355 simplified screening)
ALLOWABLE_SHEAR_MPA = {
    "S235": 195.0,
    "S355": 215.0,
    "1.4301": 160.0,
    "EN AW-6082": 95.0,
}


def calc_fillet_weld(
    force_N: float,
    throat_a_mm: float,
    length_mm: float,
    weld_count: int = 1,
    material: str = "S355",
    iso5817_class: str = "C",
    safety_factor: float = 1.5,
) -> dict:
    if min(throat_a_mm, length_mm, weld_count, safety_factor) <= 0 or force_N < 0:
        return {"status": "ERROR", "message": "throat_a, length, weld_count, safety_factor must be > 0."}
    if material not in ALLOWABLE_SHEAR_MPA:
        return {"status": "ERROR", "message": f"Supported materials: {sorted(ALLOWABLE_SHEAR_MPA)}"}
    if iso5817_class.upper() not in ("B", "C", "D"):
        return {"status": "ERROR", "message": "iso5817_class must be B, C, or D."}

    area_mm2 = throat_a_mm * length_mm * weld_count
    stress_MPa = force_N / area_mm2
    allow_MPa = ALLOWABLE_SHEAR_MPA[material] / safety_factor
    util = stress_MPa / allow_MPa if allow_MPa > 0 else math.inf

    std_note = "ISO 10042" if material.startswith("EN AW") else "DIN EN ISO 5817:2023-07"
    return {
        "status": "PASS" if util <= 1.0 else "FAIL",
        "source_status": "TYPICAL_STARTING_VALUE",
        "standard": f"{std_note} Group {iso5817_class.upper()} (screening)",
        "material": material,
        "throat_a_mm": throat_a_mm,
        "total_length_mm": length_mm * weld_count,
        "weld_area_mm2": round(area_mm2, 1),
        "nominal_stress_MPa": round(stress_MPa, 2),
        "allowable_screening_MPa": round(allow_MPa, 2),
        "utilization": round(util, 3),
        "note": "Screening only (ignores eccentricity/bending & fatigue). Confirm regulated structures per EN 1993-1-8 / FKM Chapter 5.",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Fillet weld throat screening calculator.")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--F", type=float, dest="force_N")
    ap.add_argument("--a", type=float, dest="throat_a_mm", help="Weld throat thickness a in mm")
    ap.add_argument("--L", type=float, dest="length_mm", help="Effective weld length per seam in mm")
    ap.add_argument("--n", type=int, default=1, dest="weld_count")
    ap.add_argument("--material", default="S355")
    ap.add_argument("--class", dest="iso5817_class", default="C")
    ap.add_argument("--SF", type=float, default=1.5, dest="safety_factor")
    args = ap.parse_args()

    if args.probe:
        print(json.dumps({"status": "READY", "script": "weld_throat_calc.py", "dependencies": "stdlib_only"}, indent=2))
        return 0
    if args.force_N is None or args.throat_a_mm is None or args.length_mm is None:
        print(json.dumps({"status": "ERROR", "message": "Provide --F, --a, and --L (or --probe)."}))
        return 2
    res = calc_fillet_weld(
        force_N=args.force_N, throat_a_mm=args.throat_a_mm, length_mm=args.length_mm,
        weld_count=args.weld_count, material=args.material,
        iso5817_class=args.iso5817_class, safety_factor=args.safety_factor,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
