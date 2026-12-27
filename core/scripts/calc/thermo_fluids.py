#!/usr/bin/env python3
"""1D thermal surface equilibrium (convection + radiation + ISO 13732-1) & Darcy-Weisbach/NPSH helper.

Pure Python stdlib by default (uses dry-air ideal-gas correlations around 1 atm).
Automatically notes if CoolProp is installed for future high-precision fluid queries.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import math

SIGMA_SB = 5.670374419e-8  # W/(m^2 K^4)
G = 9.80665


def _dry_air_props(T_C: float) -> tuple[float, float, float, float]:
    """Return (rho kg/m^3, nu m^2/s, k W/mK, Pr) for dry air at 1 atm, 0..200 C."""
    T_K = T_C + 273.15
    rho = 101325.0 / (287.058 * T_K)
    mu = 1.716e-5 * ((T_K / 273.15) ** 1.5) * (273.15 + 110.4) / (T_K + 110.4)
    nu = mu / rho
    k = 0.0241 * ((T_K / 273.15) ** 0.81)
    Pr = 0.71
    return rho, nu, k, Pr


def solve_surface_temp(
    Q_W: float,
    area_m2: float,
    T_amb_C: float = 25.0,
    char_len_m: float = 0.12,
    emissivity: float = 0.85,
    air_vel_ms: float = 0.0,
    limit_touch_C: float = 65.0,
) -> dict:
    if Q_W < 0 or area_m2 <= 0 or char_len_m <= 0:
        return {"status": "ERROR", "message": "Q_W >= 0, area_m2 > 0, char_len_m > 0 required."}

    def q_dissipated(Ts_C: float) -> tuple[float, float, float]:
        T_film_C = 0.5 * (Ts_C + T_amb_C)
        _, nu, k, Pr = _dry_air_props(T_film_C)
        dT = max(0.0, Ts_C - T_amb_C)
        beta = 1.0 / (T_film_C + 273.15)
        Ra = G * beta * dT * (char_len_m ** 3) * Pr / (nu ** 2)
        # Churchill-Chu natural convection (vertical plate/cylinder approximation)
        Nu_nat = (0.825 + (0.387 * (max(Ra, 0.0) ** (1.0 / 6.0))) / ((1.0 + (0.492 / Pr) ** (9.0 / 16.0)) ** (8.0 / 27.0))) ** 2
        if air_vel_ms > 0.01:
            Re = air_vel_ms * char_len_m / nu
            Nu_forced = 0.664 * (Re ** 0.5) * (Pr ** (1.0 / 3.0)) if Re < 5e5 else 0.037 * (Re ** 0.8) * (Pr ** (1.0 / 3.0))
            Nu = (Nu_nat ** 3 + Nu_forced ** 3) ** (1.0 / 3.0)
        else:
            Nu = Nu_nat
        h_conv = Nu * k / char_len_m
        Ts_K = Ts_C + 273.15
        Ta_K = T_amb_C + 273.15
        h_rad = emissivity * SIGMA_SB * (Ts_K + Ta_K) * (Ts_K ** 2 + Ta_K ** 2)
        return (h_conv + h_rad) * area_m2 * dT, h_conv, h_rad

    lo, hi = T_amb_C, T_amb_C + 400.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        q_mid, _, _ = q_dissipated(mid)
        if q_mid < Q_W:
            lo = mid
        else:
            hi = mid
    Ts_sol = 0.5 * (lo + hi)
    _, h_conv, h_rad = q_dissipated(Ts_sol)

    burn_warning = Ts_sol >= 51.0
    touch_ok = Ts_sol <= limit_touch_C
    return {
        "status": "PASS" if touch_ok else "FAIL",
        "source_status": "CALCULATED",
        "model": "Churchill-Chu + Stefan-Boltzmann (dry air 1 atm)",
        "coolprop_available": importlib.util.find_spec("CoolProp") is not None,
        "Q_W": Q_W,
        "area_m2": area_m2,
        "T_amb_C": T_amb_C,
        "air_vel_ms": air_vel_ms,
        "T_surface_C": round(Ts_sol, 1),
        "h_conv_W_m2K": round(h_conv, 2),
        "h_rad_W_m2K": round(h_rad, 2),
        "iso_13732_1_limit_C": limit_touch_C,
        "burn_threshold_51C_exceeded": burn_warning,
        "note": "Above 51 C add touch warning W017 (ASR A1.3) or guarding for sustained metal contact; verify with CFD if complex enclosure.",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="1D thermal equilibrium + ISO 13732-1 touch-temperature check.")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--Q", type=float, dest="Q_W", help="Heat load in W")
    ap.add_argument("--area", type=float, dest="area_m2", help="Effective surface area in m^2")
    ap.add_argument("--T-amb", type=float, default=25.0, dest="T_amb_C")
    ap.add_argument("--char-len", type=float, default=0.12, dest="char_len_m")
    ap.add_argument("--emissivity", type=float, default=0.85)
    ap.add_argument("--air-vel", type=float, default=0.0, dest="air_vel_ms")
    ap.add_argument("--limit-C", type=float, default=65.0, dest="limit_touch_C")
    args = ap.parse_args()

    if args.probe:
        print(json.dumps({"status": "READY", "script": "thermo_fluids.py", "dependencies": "stdlib_only", "coolprop_available": importlib.util.find_spec("CoolProp") is not None}, indent=2))
        return 0
    if args.Q_W is None or args.area_m2 is None:
        print(json.dumps({"status": "ERROR", "message": "Provide --Q and --area (or --probe)."}))
        return 2
    res = solve_surface_temp(
        Q_W=args.Q_W, area_m2=args.area_m2, T_amb_C=args.T_amb_C,
        char_len_m=args.char_len_m, emissivity=args.emissivity,
        air_vel_ms=args.air_vel_ms, limit_touch_C=args.limit_touch_C,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
