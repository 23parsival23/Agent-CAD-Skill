#!/usr/bin/env python3
"""DIN 743 preliminary shaft static & fatigue screening (pure Python stdlib).

Evaluates combined bending + torsion on solid or hollow circular shafts using
simplified notch (beta_K) and size (K_2) factors. Verify final safety-critical
shafts against full DIN 743-1/-2:2012 & DIN 743-3:2024-07 tables.
"""
from __future__ import annotations

import argparse
import json
import math


def calc_shaft(
    d_outer_mm: float,
    d_inner_mm: float = 0.0,
    M_b_a_Nm: float = 0.0,
    M_t_m_Nm: float = 0.0,
    M_t_a_Nm: float = 0.0,
    sigma_bW_MPa: float = 350.0,
    tau_tW_MPa: float = 210.0,
    sigma_S_MPa: float = 550.0,
    beta_K_b: float = 1.6,
    beta_K_t: float = 1.4,
    K_2: float = 0.90,
    K_F: float = 0.95,
    S_D_min: float = 1.2,
    S_S_min: float = 1.2,
) -> dict:
    if d_outer_mm <= 0 or d_inner_mm < 0 or d_inner_mm >= d_outer_mm:
        return {"status": "ERROR", "message": "Require d_outer_mm > d_inner_mm >= 0."}
    ratio = d_inner_mm / d_outer_mm
    Wb_mm3 = (math.pi / 32.0) * (d_outer_mm ** 3) * (1.0 - ratio ** 4)
    Wt_mm3 = 2.0 * Wb_mm3

    sigma_ba = (M_b_a_Nm * 1000.0) / Wb_mm3
    tau_tm = (M_t_m_Nm * 1000.0) / Wt_mm3
    tau_ta = (M_t_a_Nm * 1000.0) / Wt_mm3

    # Effective component endurance limits (simplified DIN 743 screening)
    K_b = beta_K_b / (K_2 * K_F)
    K_t = beta_K_t / (K_2 * K_F)
    sigma_bWK = sigma_bW_MPa / max(K_b, 1.0)
    tau_tWK = tau_tW_MPa / max(K_t, 1.0)

    # Combined fatigue safety factor (alternating bending + torsion, steady torque via von Mises equiv)
    ratio_b = sigma_ba / sigma_bWK if sigma_bWK > 0 else math.inf
    ratio_t = tau_ta / tau_tWK if tau_tWK > 0 else math.inf
    denom_d = math.sqrt(ratio_b ** 2 + ratio_t ** 2)
    S_D = (1.0 / denom_d) if denom_d > 0 else math.inf

    # Static yield safety factor (von Mises peak)
    sigma_eq_max = math.sqrt(sigma_ba ** 2 + 3.0 * ((tau_tm + tau_ta) ** 2))
    S_S = (sigma_S_MPa / sigma_eq_max) if sigma_eq_max > 0 else math.inf

    fails = []
    if S_D < S_D_min:
        fails.append("FATIGUE_SAFETY_LOW")
    if S_S < S_S_min:
        fails.append("STATIC_YIELD_SAFETY_LOW")

    return {
        "status": "PASS" if not fails else "FAIL",
        "source_status": "CALCULATED",
        "standard": "DIN 743 (preliminary screening; confirm DIN 743-3:2024-07 factors)",
        "Wb_mm3": round(Wb_mm3, 1),
        "Wt_mm3": round(Wt_mm3, 1),
        "sigma_ba_MPa": round(sigma_ba, 2),
        "tau_tm_MPa": round(tau_tm, 2),
        "tau_ta_MPa": round(tau_ta, 2),
        "sigma_eq_max_MPa": round(sigma_eq_max, 2),
        "S_D_fatigue": round(S_D, 2) if math.isfinite(S_D) else None,
        "S_S_static": round(S_S, 2) if math.isfinite(S_S) else None,
        "failures": fails,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="DIN 743 preliminary shaft screening calculator.")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--d", type=float, dest="d_outer_mm", help="Outer shaft diameter in mm")
    ap.add_argument("--di", type=float, default=0.0, dest="d_inner_mm", help="Inner bore diameter in mm")
    ap.add_argument("--Mb", type=float, default=0.0, dest="M_b_a_Nm", help="Alternating bending moment in Nm")
    ap.add_argument("--Mt-m", type=float, default=0.0, dest="M_t_m_Nm", help="Mean torque in Nm")
    ap.add_argument("--Mt-a", type=float, default=0.0, dest="M_t_a_Nm", help="Alternating torque in Nm")
    ap.add_argument("--sigma-bW", type=float, default=350.0, dest="sigma_bW_MPa")
    ap.add_argument("--tau-tW", type=float, default=210.0, dest="tau_tW_MPa")
    ap.add_argument("--sigma-S", type=float, default=550.0, dest="sigma_S_MPa")
    args = ap.parse_args()

    if args.probe:
        print(json.dumps({"status": "READY", "script": "din743_shaft.py", "dependencies": "stdlib_only"}, indent=2))
        return 0
    if args.d_outer_mm is None:
        print(json.dumps({"status": "ERROR", "message": "Provide --d (or --probe)."}))
        return 2
    res = calc_shaft(
        d_outer_mm=args.d_outer_mm, d_inner_mm=args.d_inner_mm,
        M_b_a_Nm=args.M_b_a_Nm, M_t_m_Nm=args.M_t_m_Nm, M_t_a_Nm=args.M_t_a_Nm,
        sigma_bW_MPa=args.sigma_bW_MPa, tau_tW_MPa=args.tau_tW_MPa, sigma_S_MPa=args.sigma_S_MPa,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
