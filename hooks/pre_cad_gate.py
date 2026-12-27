#!/usr/bin/env python3
"""PreToolUse hook: block CAD write calls until design-brief.yaml exists (balanced/strict)."""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path.cwd()


def check_gate(project_dir: pathlib.Path, autonomy: str = "balanced") -> tuple[int, dict]:
    if autonomy == "autonomous":
        return 0, {"status": "ALLOW", "autonomy": autonomy, "note": "Autonomous mode logs assumptions in CAD_STATE.md."}
    brief = project_dir / "design-brief.yaml"
    if not brief.exists():
        return 2, {
            "status": "BLOCK",
            "gate": "Gate 0 (No Spec, No Sketch)",
            "message": "Missing design-brief.yaml. Create the design brief before executing CAD write operations.",
        }
    return 0, {"status": "ALLOW", "brief": str(brief)}


def main() -> int:
    try:
        payload = json.loads(sys.stdin.read() or "{}") if not sys.stdin.isatty() else {}
    except json.JSONDecodeError:
        print(json.dumps({"status": "BLOCK", "message": "Malformed hook JSON payload"}), file=sys.stderr)
        return 2
    project_dir = pathlib.Path(payload.get("cwd", str(ROOT)))
    autonomy = payload.get("autonomy_profile", "balanced")
    code, msg = check_gate(project_dir, autonomy)
    stream = sys.stdout if code == 0 else sys.stderr
    print(json.dumps(msg), file=stream)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
