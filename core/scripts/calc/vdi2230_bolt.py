#!/usr/bin/env python3
"""VDI 2230 Part 1:2015-11 single bolted joint calculator (R0-R13 core chain, pure stdlib).

Covers: tightening factor alpha_A (R1), minimum clamp force F_K,erf (R2), compliance &
load factor phi_n (R3), embedding loss F_Z (R4), assembly preload F_M,min/max (R5-R6),
combined tension-torsion yield utilization at assembly (R7), bearing surface pressure
p_max vs p_G (R10), minimum thread engagement estimate (R11), slip safety (R12), and
tightening torque M_A (R13).
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]


def calc_vdi2230(
    thread: str,
    prop_class: str,
    clamp_len_mm: float,
    FA_N: float = 0.0,
    FQ_N: float = 0.0,
    alpha_A: float = 1.6,
    mu_G: float = 0.12,
    mu_K: float = 0.12,
    mu_T: float = 0.15,
    SG_min: float = 1.2,
    p_G_MPa: float = 420.0,
    dw_mm: float | None = None,
    dh_mm: float | None = None,
    f_Z_um: float = 8.0,
    E_bolt_MPa: float = 210_000.0,
    E_plate_MPa: float = 169_000.0,
    n_load_factor: float = 0.5,
    k_tau: float = 0.5,
) -> dict:
    db = json.loads((ROOT / "core" / "data" / "fasteners_iso_metric.json").read_text(encoding="utf-8"))
    if thread not in db["items"]:
        return {"status": "ERROR", "message": f"Unknown thread '{thread}'. Available: {sorted(db['items'])}"}
    if prop_class not in db["property_classes_iso898_1"]:
        return {"status": "ERROR", "message": f"Unknown class '{prop_class}'. Available: {sorted(db['property_classes_iso898_1'])}"}

    t = db["items"][thread]
    pc = db["property_classes_iso898_1"][prop_class]
    d = float(t["d_mm"])
    P = float(t["pitch_mm"])
    d2 = d - 0.64952 * P
    d3 = d - 1.22687 * P
    As = math.pi / 4.0 * ((d2 + d3) / 2.0) ** 2
    Rp02 = float(pc["Rp02_min_MPa"])

    dh = float(dh_mm) if dh_mm is not None else float(t["clearance_medium_mm"])
    dw = float(dw_mm) if dw_mm is not None else float(t["iso4762_head_d_mm"]) * 0.914

    # R1 & R2: Minimum clamp force against opening and transverse slip
    FK_slip = (FQ_N * SG_min) / mu_T if (FQ_N > 0 and mu_T > 0) else 0.0
    FK_erf = max(FK_slip, 0.2 * FA_N)

    # R3: Simplified elastic compliance (bolt shank/thread + clamped-part deformation cone)
    l_k = float(clamp_len_mm)
    delta_S = (l_k + 0.5 * d) / (E_bolt_MPa * As)
    DA_eff = dw + 0.5 * l_k
    A_p_eq = math.pi / 4.0 * max(1.0, (DA_eff ** 2 - dh ** 2))
    delta_P = l_k / (E_plate_MPa * A_p_eq)
    phi_k = delta_P / (delta_S + delta_P)
    phi_n = n_load_factor * phi_k

    # R4: Embedding loss F_Z = f_Z / (delta_S + delta_P)
    F_Z = (f_Z_um * 1e-3) / (delta_S + delta_P)

    # R5-R6: Required min/max assembly preload
    FM_min = FK_erf + (1.0 - phi_n) * FA_N + F_Z
    FM_max = alpha_A * FM_min

    # R7: Allowable 90% yield assembly preload (combined tension + torsion)
    torsion_term = 3.0 * (d2 / d3 * (0.159 * P / d2 + 0.577 * mu_G)) ** 2 if d3 > 0 else 0.0
    FM_zul = 0.9 * Rp02 * As / math.sqrt(1.0 + 3.0 * ((k_tau * (d2 / d3) * (P / (math.pi * d2) + 1.155 * mu_G)) ** 2) if k_tau else (1.0 + torsion_term))
    yield_util = FM_max / FM_zul if FM_zul > 0 else math.inf

    # R10: Bearing surface pressure under head / washer
    Ap_bearing = math.pi / 4.0 * max(1e-6, dw ** 2 - dh ** 2)
    p_max_MPa = (FM_max + (1.0 - phi_n) * FA_N) / Ap_bearing
    p_90_MPa = (FM_zul + (1.0 - phi_n) * FA_N) / Ap_bearing

    # R11: Simple engagement rule-of-thumb (verify exact strip strength for soft threads!)
    m_eff_rec_mm = round(d * (1.2 if E_plate_MPa >= 190_000 else 1.8), 1)

    # R12: Slip safety at FM_min
    S_G_actual = ((FM_min - (1.0 - phi_n) * FA_N) * mu_T / FQ_N) if FQ_N > 0 else math.inf

    # R13: Tightening torque M_A (using FM_min * (1+alpha_A)/(2*alpha_A) nominal center or FM_max conservative)
    D_Km = 0.5 * (dw + dh)
    M_A_Nm = FM_min * (0.159 * P + 0.577 * d2 * mu_G + 0.5 * D_Km * mu_K) / 1000.0

    fails = []
    if yield_util > 1.0:
        fails.append("R7_YIELD_EXCEEDED")
    if p_max_MPa > p_G_MPa:
        fails.append("R10_SURFACE_PRESSURE_EXCEEDED")
    if FQ_N > 0 and S_G_actual < SG_min:
        fails.append("R12_SLIP_SAFETY_LOW")

    return {
        "status": "PASS" if not fails else "FAIL",
        "source_status": "CALCULATED",
        "standard": "VDI 2230 Part 1:2015-11 (simplified cone compliance)",
        "thread": thread,
        "property_class": prop_class,
        "As_mm2": round(As, 2),
        "dw_mm": round(dw, 2),
        "dh_mm": round(dh, 2),
        "Ap_bearing_mm2": round(Ap_bearing, 2),
        "FK_erf_N": round(FK_erf, 1),
        "phi_n": round(phi_n, 4),
        "F_Z_N": round(F_Z, 1),
        "FM_min_N": round(FM_min, 1),
        "FM_max_N": round(FM_max, 1),
        "FM_zul_90pct_N": round(FM_zul, 1),
        "R7_yield_utilization": round(yield_util, 3),
        "R10_p_max_MPa": round(p_max_MPa, 1),
        "R10_p_90pct_MPa": round(p_90_MPa, 1),
        "R10_p_G_limit_MPa": p_G_MPa,
        "R11_min_engagement_rec_mm": m_eff_rec_mm,
        "R12_slip_safety": round(S_G_actual, 2) if math.isfinite(S_G_actual) else None,
        "R13_tightening_torque_Nm": round(M_A_Nm, 1),
        "failures": fails,
        "note": "Verify exact flange compliance, R8/R9 dynamic fatigue, and licensed p_G limits for safety-critical joints.",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="VDI 2230 Part 1 bolted joint calculator (R0-R13 core).")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--thread", default="M10")
    ap.add_argument("--class", dest="prop_class", default="10.9")
    ap.add_argument("--clamp-len", type=float, dest="clamp_len_mm")
    ap.add_argument("--FA", type=float, default=0.0, dest="FA_N")
    ap.add_argument("--FQ", type=float, default=0.0, dest="FQ_N")
    ap.add_argument("--alpha-A", type=float, default=1.6, dest="alpha_A")
    ap.add_argument("--mu-G", type=float, default=0.12, dest="mu_G")
    ap.add_argument("--mu-K", type=float, default=0.12, dest="mu_K")
    ap.add_argument("--mu-T", type=float, default=0.15, dest="mu_T")
    ap.add_argument("--pG", type=float, default=420.0, dest="p_G_MPa", help="Permissible surface pressure p_G in MPa")
    ap.add_argument("--dw", type=float, dest="dw_mm", help="Effective head/washer bearing outer diameter in mm")
    ap.add_argument("--dh", type=float, dest="dh_mm", help="Through-hole diameter in mm")
    ap.add_argument("--fZ-um", type=float, default=8.0, dest="f_Z_um", help="Embedding amount in um")
    ap.add_argument("--E-plate", type=float, default=169_000.0, dest="E_plate_MPa")
    args = ap.parse_args()

    if args.probe:
        print(json.dumps({"status": "READY", "script": "vdi2230_bolt.py", "dependencies": "stdlib_only"}, indent=2))
        return 0
    if args.clamp_len_mm is None:
        print(json.dumps({"status": "ERROR", "message": "Provide --clamp-len (or --probe)."}))
        return 2
    res = calc_vdi2230(
        thread=args.thread, prop_class=args.prop_class, clamp_len_mm=args.clamp_len_mm,
        FA_N=args.FA_N, FQ_N=args.FQ_N, alpha_A=args.alpha_A,
        mu_G=args.mu_G, mu_K=args.mu_K, mu_T=args.mu_T, p_G_MPa=args.p_G_MPa,
        dw_mm=args.dw_mm, dh_mm=args.dh_mm, f_Z_um=args.f_Z_um, E_plate_MPa=args.E_plate_MPa,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
