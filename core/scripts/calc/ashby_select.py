#!/usr/bin/env python3
"""Ashby material-index ranker using core/data/materials_din_en.json."""
from __future__ import annotations

import argparse
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]


def rank_materials(index_name: str, edm_only: bool = False) -> dict:
    db = json.loads((ROOT / "core" / "data" / "materials_din_en.json").read_text(encoding="utf-8"))
    scored = []
    for name, m in db["items"].items():
        if edm_only and not m.get("edm_conductive", False):
            continue
        rho = m["density_kg_m3"]
        E = m["E_GPa"]
        rp = m["Rp02_MPa"]
        k = m["k_W_mK"]
        a = m["alpha_1e6_per_K"]
        if index_name == "stiff_beam":
            val = math.sqrt(E) / (rho / 1000.0)
        elif index_name == "stiff_plate":
            val = (E ** (1.0 / 3.0)) / (rho / 1000.0)
        elif index_name == "strong_tie":
            val = rp / (rho / 1000.0)
        elif index_name == "thermal_distortion":
            val = k / a
        else:
            return {"status": "ERROR", "message": f"Unknown index '{index_name}'"}
        scored.append({"material": name, "standard": m["standard"], "index": round(val, 3), "family": m["family"]})
    scored.sort(key=lambda x: x["index"], reverse=True)
    return {"status": "OK", "source_status": db["_meta"]["source_status"], "index_name": index_name, "ranking": scored}


def main() -> int:
    p = argparse.ArgumentParser(description="Rank DIN EN materials by Ashby performance index.")
    p.add_argument("--index", choices=["stiff_beam", "stiff_plate", "strong_tie", "thermal_distortion"], required=True)
    p.add_argument("--edm-only", action="store_true")
    args = p.parse_args()
    res = rank_materials(args.index, edm_only=args.edm_only)
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "OK" else 2


if __name__ == "__main__":
    raise SystemExit(main())
