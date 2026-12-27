#!/usr/bin/env python3
"""FKM 7th ed. (2020) linear static/fatigue solver interface."""
from __future__ import annotations

import argparse
import importlib.util
import json
import shutil


def probe() -> dict:
    py_dep = 'numpy'
    bin_dep = None
    py_ok = True if py_dep is None else importlib.util.find_spec(py_dep) is not None
    bin_ok = True if bin_dep is None else shutil.which(bin_dep) is not None
    if py_ok and bin_ok:
        return {"status": "READY_INTERFACE", "script": 'fkm_linear.py', "note": 'Phase 2: populate licensed FKM factors in core/data/fkm_factors_ed7.json.'}
    missing = []
    if not py_ok:
        missing.append(f"python:{py_dep}")
    if not bin_ok:
        missing.append(f"binary:{bin_dep}")
    return {"status": "NOT_INSTALLED", "script": 'fkm_linear.py', "missing": missing, "note": 'Phase 2: populate licensed FKM factors in core/data/fkm_factors_ed7.json.'}


def main() -> int:
    parser = argparse.ArgumentParser(description='FKM 7th ed. (2020) linear static/fatigue solver interface.')
    parser.add_argument("--probe", action="store_true", help="Check dependency availability as JSON")
    parser.parse_args()
    res = probe()
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "READY_INTERFACE" else 3


if __name__ == "__main__":
    raise SystemExit(main())
