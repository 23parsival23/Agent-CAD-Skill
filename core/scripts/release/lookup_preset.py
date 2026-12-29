#!/usr/bin/env python3
"""Query a single preset YAML file and print compact JSON (avoids loading entire preset trees)."""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "core" / "scripts"))
from _yaml_lite import load_yaml_file  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Look up a single CAD preset.")
    parser.add_argument("--category", choices=["manufacturing", "autonomy", "costs", "design-languages"], help="Preset category")
    parser.add_argument("--name", help="Preset name without .yaml")
    parser.add_argument("--list", action="store_true", help="List available presets")
    args = parser.parse_args()

    base = ROOT / "core" / "presets"
    if args.list or (not args.category and not args.name):
        items = {}
        for cat in sorted(p for p in base.iterdir() if p.is_dir()):
            items[cat.name] = sorted(f.stem for f in cat.glob("*.yaml"))
        print(json.dumps({"status": "OK", "presets": items}, indent=2))
        return 0

    if not args.category or not args.name:
        print(json.dumps({"status": "ERROR", "message": "Provide both --category and --name"}))
        return 2

    target = base / args.category / f"{args.name}.yaml"
    if not target.exists():
        print(json.dumps({"status": "NOT_FOUND", "path": str(target.relative_to(ROOT))}))
        return 1

    print(json.dumps({"status": "OK", "data": load_yaml_file(target)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
