#!/usr/bin/env python3
"""FKM Guideline (7th ed. 2020) linear static & fatigue screening calculator (pure stdlib).

Checks material temperature validity bounds, static utilization a_BK,s, and cyclic
fatigue utilization a_BK,D. Escalates to FKM Nonlinear (pylife_fatigue.py) when
a_BK > 1.0 or cycles < 1e4.
"""
from __future__ import annotations

import argparse
import json

TEMP_LIMITS_C = {
    "steel": (-40.0, 500.0),
    "cast_iron": (-25.0, 500.0),
    "aluminum": (-25.0, 200.0),
}


def calc_fkm_linear(
    material_family: str,
    Rp02_MPa: float,
    Rm_MPa: float,
    sigma_max_static_MPa: float,
    sigma_a_MPa: float = 0.0,
    sigma_m_MPa: float = 0.0,
    temp_C: float = 20.0,
    cycles: float = 1e7,
    K_t: float = 1.0,
    n_pl: float = 1.0,
    j_s: float = 1.5,
    j_D: float = 1.5,
    j_G: float = 1.0,
    f_W_sigma: float = 0.40,
    M_sigma: float = 0.30,
    K_R: float = 1.0,
    K_V: float = 1.0,
    K_T: float = 1.0,
) -> dict:
    if material_family not in TEMP_LIMITS_C:
        return {"status": "ERROR", "message": f"Supported families: {sorted(TEMP_LIMITS_C)}"}
    tmin, tmax = TEMP_LIMITS_C[material_family]
    if not (tmin <= temp_C <= tmax):
        return {
            "status": "OUT_OF_VALIDITY",
            "standard": "FKM 7th ed. (2020)",
            "message": f"Temperature {temp_C} C outside FKM bound [{tmin}, {tmax}] C for {material_family}.",
        }

    # Static check (Chapter 1/3 local/nominal screening)
    sigma_local_stat = sigma_max_static_MPa * K_t
    j_s_ges = j_s * j_G
    sigma_SK = (Rp02_MPa * K_T * n_pl) / j_s_ges
    a_BK_s = sigma_local_stat / sigma_SK if sigma_SK > 0 else float("inf")

    # Fatigue check (Chapter 2/4 high-cycle screening, >= 1e4 cycles)
    escalate_nonlinear = cycles < 1e4
    j_D_ges = j_D * j_G
    sigma_W = f_W_sigma * Rm_MPa * K_T
    K_WK = (1.0 / (1.0 / max(K_R, 1e-6) + 1.0 / max(K_V, 1e-6) - 1.0)) if (K_R > 0 and K_V > 0) else 1.0
    sigma_AK_base = sigma_W / max(K_WK, 1.0)
    # Goodman-style mean stress correction using FKM mean-stress sensitivity M_sigma
    sigma_AK = max(0.0, sigma_AK_base - M_sigma * sigma_m_MPa)
    sigma_D_zul = sigma_AK / j_D_ges
    sigma_a_local = sigma_a_MPa * K_t
    a_BK_D = (sigma_a_local / sigma_D_zul) if (sigma_a_MPa > 0 and sigma_D_zul > 0) else (0.0 if sigma_a_MPa == 0 else float("inf"))

    if a_BK_s > 1.0 or a_BK_D > 1.0:
        status = "FAIL"
        escalate_nonlinear = True
    elif cycles < 1e4:
        status = "OUT_OF_VALIDITY"
    else:
        status = "PASS"

    return {
        "status": status,
        "source_status": "CALCULATED",
        "standard": "FKM Guideline Linear (7th ed. 2020) — screening calculation",
        "material_family": material_family,
        "static": {
            "sigma_local_MPa": round(sigma_local_stat, 2),
            "sigma_SK_allow_MPa": round(sigma_SK, 2),
            "j_ges": round(j_s_ges, 3),
            "a_BK_s": round(a_BK_s, 3),
        },
        "fatigue": {
            "cycles": cycles,
            "sigma_a_local_MPa": round(sigma_a_local, 2),
            "sigma_D_allow_MPa": round(sigma_D_zul, 2),
            "j_D_ges": round(j_D_ges, 3),
            "a_BK_D": round(a_BK_D, 3),
        },
        "escalate_to_fkm_nonlinear": escalate_nonlinear,
        "note": "FKM excludes buckling/stability — run buckling check separately. Confirm official material factors from licensed FKM 7th ed.",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="FKM 7th ed. linear static & fatigue screening calculator.")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--family", choices=sorted(TEMP_LIMITS_C), default="steel")
    ap.add_argument("--Rp02", type=float)
    ap.add_argument("--Rm", type=float)
    ap.add_argument("--sigma-stat", type=float, default=0.0)
    ap.add_argument("--sigma-a", type=float, default=0.0)
    ap.add_argument("--sigma-m", type=float, default=0.0)
    ap.add_argument("--temp", type=float, default=20.0)
    ap.add_argument("--cycles", type=float, default=1e7)
    ap.add_argument("--Kt", type=float, default=1.0)
    ap.add_argument("--n-pl", type=float, default=1.0)
    ap.add_argument("--j-s", type=float, default=1.5)
    ap.add_argument("--j-D", type=float, default=1.5)
    ap.add_argument("--j-G", type=float, default=1.0)
    ap.add_argument("--M-sigma", type=float, default=0.30)
    ap.add_argument("--f-W", type=float, default=0.40)
    args = ap.parse_args()

    if args.probe:
        print(json.dumps({"status": "READY", "script": "fkm_linear.py", "dependencies": "stdlib_only"}, indent=2))
        return 0
    if args.Rp02 is None or args.Rm is None:
        print(json.dumps({"status": "ERROR", "message": "Provide --Rp02 and --Rm (or --probe)."}))
        return 2
    res = calc_fkm_linear(
        material_family=args.family, Rp02_MPa=args.Rp02, Rm_MPa=args.Rm,
        sigma_max_static_MPa=args.sigma_stat, sigma_a_MPa=args.sigma_a, sigma_m_MPa=args.sigma_m,
        temp_C=args.temp, cycles=args.cycles, K_t=args.Kt, n_pl=args.n_pl,
        j_s=args.j_s, j_D=args.j_D, j_G=args.j_G, f_W_sigma=args.f_W, M_sigma=args.M_sigma,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
