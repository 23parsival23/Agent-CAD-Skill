#!/usr/bin/env python3
"""Parametric +-10% rebuild stress-test harness."""
from __future__ import annotations

import argparse
import importlib.util
import json
import shutil


def probe() -> dict:
    py_dep = None
    bin_dep = 'solidcraft-cli'
    py_ok = True if py_dep is None else importlib.util.find_spec(py_dep) is not None
    bin_ok = True if bin_dep is None else shutil.which(bin_dep) is not None
    if py_ok and bin_ok:
        return {"status": "READY_INTERFACE", "script": 'audit_param_rebuild.py', "note": 'Requires SolidCraft CLI or build123d runtime.'}
    missing = []
    if not py_ok:
        missing.append(f"python:{py_dep}")
    if not bin_ok:
        missing.append(f"binary:{bin_dep}")
    return {"status": "NOT_INSTALLED", "script": 'audit_param_rebuild.py', "missing": missing, "note": 'Requires SolidCraft CLI or build123d runtime.'}


def main() -> int:
    parser = argparse.ArgumentParser(description='Parametric +-10% rebuild stress-test harness.')
    parser.add_argument("--probe", action="store_true", help="Check dependency availability as JSON")
    parser.parse_args()
    res = probe()
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "READY_INTERFACE" else 3


if __name__ == "__main__":
    raise SystemExit(main())
