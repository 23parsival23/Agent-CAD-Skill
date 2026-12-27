#!/usr/bin/env python3
"""Audit drawing text, SVG, DXF, or Markdown specs for legacy/undated ISO-GPS strings."""
from __future__ import annotations

import json
import pathlib
import re
import sys

ISO2768_TOKEN = re.compile(r"\bISO\s*2768(?:-[12])?(?:-[fcmv][HKL])?(?:\s*:\s*2026|\s*\(1989\))?", re.IGNORECASE)
LEGACY_SURFACE = re.compile(r"\b(?:ISO\s*1302|ISO\s*4287|ISO\s*4288|ISO\s*13565)\b", re.IGNORECASE)
LEGACY_N_CLASS = re.compile(r"\bN(?:1[0-2]|[1-9])\b(?=\s*(?:roughness|surface|Ra|Rz|\)|,|$))")
LEGACY_LAMBDA_C = re.compile(r"(?:λ_?c|lambda_?c)\s*=", re.IGNORECASE)


def audit_text(text: str) -> dict:
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for m in ISO2768_TOKEN.finditer(line):
            tok = m.group(0)
            if not (re.search(r":\s*2026$", tok) or re.search(r"\(1989\)$", tok)):
                findings.append({"line": lineno, "rule": "UNDATED_ISO_2768", "match": tok,
                                 "fix": "Use ISO 2768:2026-m + ISO 22081/DIN 2769, or strictly date ISO 2768-mK (1989)."})
        for m in LEGACY_SURFACE.finditer(line):
            findings.append({"line": lineno, "rule": "WITHDRAWN_SURFACE_STD", "match": m.group(0),
                             "fix": "Migrate to DIN EN ISO 21920-1/-2/-3."})
        for m in LEGACY_N_CLASS.finditer(line):
            findings.append({"line": lineno, "rule": "LEGACY_N_CLASS", "match": m.group(0),
                             "fix": "Specify explicit Ra/Rz/Rzx per ISO 21920."})
        for m in LEGACY_LAMBDA_C.finditer(line):
            findings.append({"line": lineno, "rule": "LEGACY_LAMBDA_C", "match": m.group(0),
                             "fix": "Use nesting index N_ic / N_is and evaluation length l_e per ISO 21920."})
    return {
        "status": "PASS" if not findings else "FAIL",
        "finding_count": len(findings),
        "findings": findings,
    }


def main() -> int:
    if len(sys.argv) < 2:
        print(json.dumps({"status": "ERROR", "usage": "audit_drawing_gps.py <file.md|svg|dxf|txt>"}))
        return 2
    p = pathlib.Path(sys.argv[1])
    if not p.exists():
        print(json.dumps({"status": "ERROR", "message": f"File not found: {p}"}))
        return 2
    res = audit_text(p.read_text(encoding="utf-8", errors="ignore"))
    res["file"] = str(p)
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
