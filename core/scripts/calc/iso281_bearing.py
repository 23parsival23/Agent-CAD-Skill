#!/usr/bin/env python3
"""ISO 281 rolling-bearing life (L10, L10h) and ISO 76 static safety (S0) calculator.

Pure Python stdlib. Supports deep-groove ball bearings (p = 3) with ISO 281
relative-axial-load (f0 * Fa / C0) interpolation for e and Y, or direct roller/custom
parameters (p = 10/3 for roller bearings).
"""
from __future__ import annotations

import argparse
import json
import math

# ISO 281 deep-groove ball bearing factors (normal clearance CN): (f0*Fa/C0, e, Y)
_DGBB_TABLE = [
    (0.172, 0.19, 2.30),
    (0.345, 0.22, 1.99),
    (0.689, 0.26, 1.71),
    (1.03,  0.28, 1.55),
    (1.38,  0.30, 1.45),
    (2.07,  0.34, 1.31),
    (3.45,  0.38, 1.15),
    (5.17,  0.42, 1.04),
    (6.89,  0.44, 1.00),
]


def _interp_ey(f0_fa_c0: float) -> tuple[float, float]:
    if f0_fa_c0 <= _DGBB_TABLE[0][0]:
        return _DGBB_TABLE[0][1], _DGBB_TABLE[0][2]
    if f0_fa_c0 >= _DGBB_TABLE[-1][0]:
        return _DGBB_TABLE[-1][1], _DGBB_TABLE[-1][2]
    for (x0, e0, y0), (x1, e1, y1) in zip(_DGBB_TABLE, _DGBB_TABLE[1:]):
        if x0 <= f0_fa_c0 <= x1:
            t = (f0_fa_c0 - x0) / (x1 - x0)
            return e0 + t * (e1 - e0), y0 + t * (y1 - y0)
    return _DGBB_TABLE[-1][1], _DGBB_TABLE[-1][2]


def calc_bearing_life(
    C_kN: float,
    C0_kN: float,
    Fr_N: float,
    Fa_N: float,
    rpm: float,
    f0: float = 14.0,
    bearing_type: str = "ball",
    K_A: float = 1.0,
    target_L10h: float | None = None,
    e_override: float | None = None,
    Y_override: float | None = None,
    X_dyn: float = 0.56,
) -> dict:
    if min(C_kN, C0_kN, rpm) <= 0 or Fr_N < 0 or Fa_N < 0:
        return {"status": "ERROR", "message": "C_kN, C0_kN, and rpm must be > 0; loads must be >= 0."}
    C_N = C_kN * 1000.0
    C0_N = C0_kN * 1000.0
    p = 3.0 if bearing_type == "ball" else (10.0 / 3.0)

    if bearing_type == "ball":
        rel = (f0 * Fa_N) / C0_N if C0_N > 0 else 0.0
        e_val, y_val = _interp_ey(rel)
    else:
        rel = None
        e_val = e_override if e_override is not None else 0.22
        y_val = Y_override if Y_override is not None else 1.5

    if e_override is not None:
        e_val = e_override
    if Y_override is not None:
        y_val = Y_override

    fa_fr = (Fa_N / Fr_N) if Fr_N > 0 else math.inf
    if fa_fr <= e_val:
        P_N = Fr_N
        regime = "pure_radial_or_low_axial"
    else:
        P_N = X_dyn * Fr_N + y_val * Fa_N
        regime = "combined_radial_axial"

    if P_N <= 0:
        return {"status": "ERROR", "message": "Equivalent dynamic load P must be > 0."}

    L10_mrev = (C_N / P_N) ** p
    L10h = (1_000_000.0 * L10_mrev) / (60.0 * rpm)

    # ISO 76 static equivalent load P0 for deep-groove ball bearings
    Fr_stat = Fr_N * K_A
    Fa_stat = Fa_N * K_A
    P0_N = max(Fr_stat, 0.6 * Fr_stat + 0.5 * Fa_stat) if bearing_type == "ball" else max(Fr_stat, 0.5 * Fr_stat + 0.22 * y_val * Fa_stat)
    S0 = C0_N / P0_N if P0_N > 0 else math.inf

    status = "PASS" if (target_L10h is None or L10h >= target_L10h) else "FAIL"
    return {
        "status": status,
        "source_status": "CALCULATED",
        "standard": "ISO 281 / ISO 76",
        "bearing_type": bearing_type,
        "p_exponent": round(p, 4),
        "f0_Fa_over_C0": round(rel, 4) if rel is not None else None,
        "e": round(e_val, 4),
        "Y": round(y_val, 4),
        "Fa_over_Fr": round(fa_fr, 4) if math.isfinite(fa_fr) else None,
        "load_regime": regime,
        "P_N": round(P_N, 1),
        "L10_mrev": round(L10_mrev, 2),
        "L10h": round(L10h, 1),
        "target_L10h": target_L10h,
        "S0_static_safety": round(S0, 2),
        "note": "Basic rating life L10h assumes clean, adequately lubricated CN bearing. Verify C/C0/f0 from catalog.",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="ISO 281 bearing life (L10h) & ISO 76 static safety (S0).")
    ap.add_argument("--probe", action="store_true", help="Report availability status as JSON")
    ap.add_argument("--C", type=float, dest="C_kN", help="Dynamic load rating C in kN")
    ap.add_argument("--C0", type=float, dest="C0_kN", help="Static load rating C0 in kN")
    ap.add_argument("--Fr", type=float, dest="Fr_N", help="Radial load Fr in N")
    ap.add_argument("--Fa", type=float, dest="Fa_N", default=0.0, help="Axial load Fa in N")
    ap.add_argument("--rpm", type=float, help="Speed in min^-1")
    ap.add_argument("--f0", type=float, default=14.0, help="ISO 281 factor f0 (ball bearings)")
    ap.add_argument("--type", choices=["ball", "roller"], default="ball", dest="bearing_type")
    ap.add_argument("--KA", type=float, default=1.0, dest="K_A", help="Static operating factor K_A")
    ap.add_argument("--target-L10h", type=float, dest="target_L10h")
    args = ap.parse_args()

    if args.probe:
        print(json.dumps({"status": "READY", "script": "iso281_bearing.py", "dependencies": "stdlib_only"}, indent=2))
        return 0
    if args.C_kN is None or args.C0_kN is None or args.Fr_N is None or args.rpm is None:
        print(json.dumps({"status": "ERROR", "message": "Provide --C, --C0, --Fr, and --rpm (or --probe)."}))
        return 2
    res = calc_bearing_life(
        C_kN=args.C_kN, C0_kN=args.C0_kN, Fr_N=args.Fr_N, Fa_N=args.Fa_N,
        rpm=args.rpm, f0=args.f0, bearing_type=args.bearing_type, K_A=args.K_A,
        target_L10h=args.target_L10h,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
