#!/usr/bin/env python3
"""Check structural parity between English SSOT (skills/) and German mirror (locales/de/skills/)."""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]


def check_parity() -> dict:
    en_root = ROOT / "skills"
    de_root = ROOT / "locales" / "de" / "skills"
    if not de_root.exists():
        return {"status": "FAIL", "errors": ["Missing locales/de/skills directory"]}

    en_files = sorted(str(p.relative_to(en_root)) for p in en_root.rglob("*.md"))
    de_files = sorted(str(p.relative_to(de_root)) for p in de_root.rglob("*.md"))

    en_set, de_set = set(en_files), set(de_files)
    missing_in_de = sorted(en_set - de_set)
    extra_in_de = sorted(de_set - en_set)

    status = "PASS" if not missing_in_de and not extra_in_de else "FAIL"
    return {
        "status": status,
        "en_markdown_files": len(en_files),
        "de_markdown_files": len(de_files),
        "missing_in_de": missing_in_de,
        "extra_in_de": extra_in_de,
    }


def main() -> int:
    report = check_parity()
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
