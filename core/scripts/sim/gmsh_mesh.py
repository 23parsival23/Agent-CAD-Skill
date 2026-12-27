#!/usr/bin/env python3
"""Headless Gmsh quadratic mesher wrapper (C3D10/C3D20R)."""
from __future__ import annotations

import argparse
import importlib.util
import json
import shutil


def probe() -> dict:
    py_dep = 'gmsh'
    bin_dep = None
    py_ok = True if py_dep is None else importlib.util.find_spec(py_dep) is not None
    bin_ok = True if bin_dep is None else shutil.which(bin_dep) is not None
    if py_ok and bin_ok:
        return {"status": "READY_INTERFACE", "script": 'gmsh_mesh.py', "note": "Install optional extra 'sim' (gmsh)."}
    missing = []
    if not py_ok:
        missing.append(f"python:{py_dep}")
    if not bin_ok:
        missing.append(f"binary:{bin_dep}")
    return {"status": "NOT_INSTALLED", "script": 'gmsh_mesh.py', "missing": missing, "note": "Install optional extra 'sim' (gmsh)."}


def main() -> int:
    parser = argparse.ArgumentParser(description='Headless Gmsh quadratic mesher wrapper (C3D10/C3D20R).')
    parser.add_argument("--probe", action="store_true", help="Check dependency availability as JSON")
    parser.parse_args()
    res = probe()
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "READY_INTERFACE" else 3


if __name__ == "__main__":
    raise SystemExit(main())
