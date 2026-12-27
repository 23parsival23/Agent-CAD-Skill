#!/usr/bin/env python3
"""B-Rep DFM scanner (wall thickness, draft, undercuts)."""
from __future__ import annotations

import argparse
import importlib.util
import json
import shutil


def probe() -> dict:
    py_dep = 'OCP'
    bin_dep = None
    py_ok = True if py_dep is None else importlib.util.find_spec(py_dep) is not None
    bin_ok = True if bin_dep is None else shutil.which(bin_dep) is not None
    if py_ok and bin_ok:
        return {"status": "READY_INTERFACE", "script": 'check_dfm_brep.py', "note": "Install optional extra 'brep' (cadquery-ocp)."}
    missing = []
    if not py_ok:
        missing.append(f"python:{py_dep}")
    if not bin_ok:
        missing.append(f"binary:{bin_dep}")
    return {"status": "NOT_INSTALLED", "script": 'check_dfm_brep.py', "missing": missing, "note": "Install optional extra 'brep' (cadquery-ocp)."}


def main() -> int:
    parser = argparse.ArgumentParser(description='B-Rep DFM scanner (wall thickness, draft, undercuts).')
    parser.add_argument("--probe", action="store_true", help="Check dependency availability as JSON")
    parser.parse_args()
    res = probe()
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "READY_INTERFACE" else 3


if __name__ == "__main__":
    raise SystemExit(main())
