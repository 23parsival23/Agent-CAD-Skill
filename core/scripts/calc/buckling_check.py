#!/usr/bin/env python3
"""Euler / Tetmajer column buckling stability check (pure Python stdlib).

Complements FKM 7th ed., which explicitly excludes stability/buckling failure.
Supports end conditions: pinned-pinned (1.0), fixed-free (2.0),
fixed-pinned (0.7), fixed-fixed (0.5).
"""
from __future__ import annotations

import argparse
import json
import math

END_FACTORS = {
    "pinned-pinned": 1.0,
    "fixed-free": 2.0,
    "fixed-pinned": 0.7,
    "fixed-fixed": 0.5,
}

# Classic Tetmajer steel constants (S235-like baseline): sigma_K = a - b * lambda (MPa)
TETMAJER_STEEL = {
    "S235": (310.0, 1.14, 105.0),
    "S355": (335.0, 0.62, 89.0),
}


def check_buckling(
    force_N: float,
    length_mm: float,
    area_mm2: float,
    I_min_mm4: float,
    E_MPa: float = 210_000.0,
    Rp02_MPa: float = 235.0,
    end_condition: str = "pinned-pinned",
    safety_factor: float = 3.0,
    material_tetmajer: str = "S235",
) -> dict:
    if min(length_mm, area_mm2, I_min_mm4, E_MPa, Rp02_MPa, safety_factor) <= 0 or force_N < 0:
        return {"status": "ERROR", "message": "Geometry, E, Rp02, safety_factor must be > 0; force_N >= 0."}
    if end_condition not in END_FACTORS:
        return {"status": "ERROR", "message": f"end_condition must be one of {sorted(END_FACTORS)}"}

    K = END_FACTORS[end_condition]
    L_k = K * length_mm
    i_rad = math.sqrt(I_min_mm4 / area_mm2)
    slenderness = L_k / i_rad
    sigma_comp = force_N / area_mm2

    # Transition slenderness (Euler boundary)
    lambda_euler = math.pi * math.sqrt(E_MPa / (0.8 * Rp02_MPa))
    if slenderness >= lambda_euler:
        regime = "euler_elastic"
        sigma_crit = (math.pi ** 2) * E_MPa / (slenderness ** 2)
    else:
        regime = "tetmajer_inelastic"
        if material_tetmajer in TETMAJER_STEEL:
            a, b, _ = TETMAJER_STEEL[material_tetmajer]
            sigma_crit = min(Rp02_MPa, max(0.0, a - b * slenderness))
        else:
            # Conservative linear fallback capped at Rp0.2
            sigma_crit = Rp02_MPa * max(0.1, 1.0 - 0.2 * (slenderness / lambda_euler))

    F_crit_N = sigma_crit * area_mm2
    actual_sf = (F_crit_N / force_N) if force_N > 0 else math.inf
    util = (force_N * safety_factor) / F_crit_N if F_crit_N > 0 else math.inf

    return {
        "status": "PASS" if actual_sf >= safety_factor else "FAIL",
        "source_status": "CALCULATED",
        "method": f"Euler/Tetmajer ({regime})",
        "end_condition": end_condition,
        "K_factor": K,
        "L_eff_mm": round(L_k, 1),
        "radius_of_gyration_mm": round(i_rad, 3),
        "slenderness_lambda": round(slenderness, 1),
        "lambda_euler_limit": round(lambda_euler, 1),
        "sigma_comp_MPa": round(sigma_comp, 2),
        "sigma_crit_MPa": round(sigma_crit, 2),
        "F_crit_N": round(F_crit_N, 1),
        "required_safety_factor": safety_factor,
        "actual_safety_factor": round(actual_sf, 2) if math.isfinite(actual_sf) else None,
        "utilization": round(util, 3),
        "note": "FKM excludes buckling. For steel frames in regulated construction, verify against EN 1993-1-1 buckling curves.",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Euler/Tetmajer column buckling check (pure stdlib).")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--F", type=float, dest="force_N", help="Compressive axial force in N")
    ap.add_argument("--L", type=float, dest="length_mm", help="Unsupported column length in mm")
    ap.add_argument("--A", type=float, dest="area_mm2", help="Cross-section area in mm^2")
    ap.add_argument("--Imin", type=float, dest="I_min_mm4", help="Minimum second moment of area in mm^4")
    ap.add_argument("--E", type=float, default=210_000.0, dest="E_MPa")
    ap.add_argument("--Rp02", type=float, default=235.0, dest="Rp02_MPa")
    ap.add_argument("--end", choices=sorted(END_FACTORS), default="pinned-pinned")
    ap.add_argument("--SF", type=float, default=3.0, dest="safety_factor")
    ap.add_argument("--tetmajer", default="S235")
    args = ap.parse_args()

    if args.probe:
        print(json.dumps({"status": "READY", "script": "buckling_check.py", "dependencies": "stdlib_only"}, indent=2))
        return 0
    if args.force_N is None or args.length_mm is None or args.area_mm2 is None or args.I_min_mm4 is None:
        print(json.dumps({"status": "ERROR", "message": "Provide --F, --L, --A, and --Imin (or --probe)."}))
        return 2
    res = check_buckling(
        force_N=args.force_N, length_mm=args.length_mm, area_mm2=args.area_mm2,
        I_min_mm4=args.I_min_mm4, E_MPa=args.E_MPa, Rp02_MPa=args.Rp02_MPa,
        end_condition=args.end, safety_factor=args.safety_factor,
        material_tetmajer=args.tetmajer,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
