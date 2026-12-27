#!/usr/bin/env python3
"""ISO 286-1 IT tolerance width (IT5-IT18, 1..500 mm) and thermal expansion fit check."""
from __future__ import annotations

import argparse
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]


def calc_it_width_um(nominal_mm: float, it_grade: str) -> dict:
    cfg = json.loads((ROOT / "core" / "data" / "iso286_it_grades.json").read_text(encoding="utf-8"))
    grade = it_grade.upper()
    if grade not in cfg["it_multipliers"]:
        return {"status": "ERROR", "message": f"Supported grades: {sorted(cfg['it_multipliers'])}"}
    step = None
    for lo, hi in cfg["range_steps_mm"]:
        if (nominal_mm == 1 and lo == 1) or (lo < nominal_mm <= hi):
            step = (lo, hi)
            break
    if step is None:
        return {"status": "OUT_OF_RANGE", "message": "Formula scope is 1..500 mm (verify >500 mm against licensed ISO 286-1)"}
    d_geo = math.sqrt(step[0] * step[1])
    i_um = 0.45 * (d_geo ** (1.0 / 3.0)) + 0.001 * d_geo
    raw_um = cfg["it_multipliers"][grade] * i_um
    return {
        "status": "OK",
        "source_status": "CALCULATED",
        "nominal_mm": nominal_mm,
        "range_step_mm": list(step),
        "it_grade": grade,
        "i_um": round(i_um, 4),
        "tolerance_width_um_formula": round(raw_um, 2),
        "note": "Confirm final rounded table value against licensed ISO 286-1 if contractually critical.",
    }


def main() -> int:
    p = argparse.ArgumentParser(description="ISO 286-1 IT grade calculator + thermal ΔD check.")
    p.add_argument("--nominal", type=float, required=True, help="Nominal diameter/size in mm")
    p.add_argument("--it", required=True, help="IT grade (IT5..IT18)")
    p.add_argument("--alpha-housing", type=float, help="Optional housing CTE in 1e-6/K")
    p.add_argument("--alpha-shaft", type=float, help="Optional shaft/bearing CTE in 1e-6/K")
    p.add_argument("--delta-t", type=float, help="Optional temperature delta in K")
    args = p.parse_args()

    res = calc_it_width_um(args.nominal, args.it)
    if args.alpha_housing is not None and args.alpha_shaft is not None and args.delta_t is not None:
        dd_um = args.nominal * (args.alpha_housing - args.alpha_shaft) * args.delta_t * 1e-3
        res["thermal_delta_clearance_um"] = round(dd_um, 2)
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "OK" else 1


if __name__ == "__main__":
    raise SystemExit(main())
