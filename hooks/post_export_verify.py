#!/usr/bin/env python3
"""PostToolUse hook: run mesh/B-Rep verification automatically after STL or STEP exports."""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


def verify_export(export_path: pathlib.Path) -> dict:
    ext = export_path.suffix.lower()
    if ext == ".stl":
        script = REPO_ROOT / "core" / "scripts" / "verify" / "check_mesh.py"
    elif ext in (".step", ".stp"):
        script = REPO_ROOT / "core" / "scripts" / "verify" / "verify_brep_ocp.py"
    else:
        return {"status": "SKIPPED", "file": str(export_path), "reason": f"No automatic verifier for {ext}"}
    proc = subprocess.run([sys.executable, str(script), str(export_path)], capture_output=True, text=True)
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {"status": "ERROR", "returncode": proc.returncode, "stderr": proc.stderr.strip()}


def main() -> int:
    if len(sys.argv) >= 2:
        print(json.dumps(verify_export(pathlib.Path(sys.argv[1])), indent=2))
        return 0
    payload = json.loads(sys.stdin.read() or "{}") if not sys.stdin.isatty() else {}
    target = payload.get("export_path")
    if not target:
        print(json.dumps({"status": "SKIPPED", "reason": "No export_path provided"}))
        return 0
    print(json.dumps(verify_export(pathlib.Path(target)), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
