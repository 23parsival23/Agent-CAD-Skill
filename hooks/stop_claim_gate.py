#!/usr/bin/env python3
"""Stop hook: prevent false completion claims if final verification-report.md is missing or FAIL."""
from __future__ import annotations

import json
import pathlib
import re
import sys


def check_completion(project_dir: pathlib.Path) -> tuple[int, dict]:
    report = project_dir / "verification-report.md"
    if not report.exists():
        return 2, {
            "status": "BLOCK",
            "gate": "Gate 4 (Measure-then-Claim)",
            "message": "Missing verification-report.md. Run mandatory post-design verification before completing.",
        }
    text = report.read_text(encoding="utf-8")
    if re.search(r"Final Verdict:\*{0,2}\s*`?FAIL`?", text, re.IGNORECASE):
        return 2, {
            "status": "BLOCK",
            "gate": "Gate 4 (Measure-then-Claim)",
            "message": "verification-report.md contains Final Verdict: FAIL. Resolve failures before claiming done.",
        }
    return 0, {"status": "ALLOW", "report": str(report)}


def main() -> int:
    try:
        payload = json.loads(sys.stdin.read() or "{}") if not sys.stdin.isatty() else {}
    except json.JSONDecodeError:
        print(json.dumps({"status": "BLOCK", "message": "Malformed hook JSON payload"}), file=sys.stderr)
        return 2
    code, msg = check_completion(pathlib.Path(payload.get("cwd", str(pathlib.Path.cwd()))))
    stream = sys.stdout if code == 0 else sys.stderr
    print(json.dumps(msg), file=stream)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
