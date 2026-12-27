#!/usr/bin/env python3
"""Targeted single-key lookup inside core/data/*.json (preserves source_status metadata)."""
from __future__ import annotations

import argparse
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]


def main() -> int:
    parser = argparse.ArgumentParser(description="Query a single key from core/data/*.json.")
    parser.add_argument("--dataset", help="Dataset filename without .json")
    parser.add_argument("--key", help="Item key inside dataset['items']")
    parser.add_argument("--list", action="store_true", help="List datasets or keys")
    args = parser.parse_args()

    data_dir = ROOT / "core" / "data"
    if args.list and not args.dataset:
        print(json.dumps({"status": "OK", "datasets": sorted(p.stem for p in data_dir.glob("*.json"))}, indent=2))
        return 0
    if not args.dataset:
        print(json.dumps({"status": "ERROR", "message": "Specify --dataset or --list"}))
        return 2

    target = data_dir / f"{args.dataset}.json"
    if not target.exists():
        print(json.dumps({"status": "NOT_FOUND", "dataset": args.dataset}))
        return 1
    payload = json.loads(target.read_text(encoding="utf-8"))
    items = payload.get("items", {})
    if args.list or not args.key:
        print(json.dumps({"status": "OK", "_meta": payload.get("_meta", {}), "keys": sorted(items.keys())}, indent=2))
        return 0
    if args.key not in items:
        print(json.dumps({"status": "NOT_FOUND", "_meta": payload.get("_meta", {}), "key": args.key}))
        return 1
    print(json.dumps({"status": "OK", "_meta": payload.get("_meta", {}), "key": args.key, "value": items[args.key]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
