#!/usr/bin/env python3
"""Generate a SHA-256 export/release manifest JSON for a directory."""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import pathlib


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(target_dir: pathlib.Path, revision: str) -> dict:
    entries = []
    for p in sorted(target_dir.rglob("*")):
        if not p.is_file() or p.name == "export-manifest.json":
            continue
        entries.append({
            "path": str(p.relative_to(target_dir)),
            "bytes": p.stat().st_size,
            "sha256": sha256_file(p),
        })
    return {
        "schema": "agent-cad-skill/export-manifest/v1",
        "revision": revision,
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "file_count": len(entries),
        "files": entries,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Create SHA-256 export manifest.")
    parser.add_argument("--dir", required=True, help="Directory to hash")
    parser.add_argument("--revision", default="work", help="Revision label")
    parser.add_argument("--out", help="Optional output file path")
    args = parser.parse_args()

    target = pathlib.Path(args.dir).resolve()
    if not target.is_dir():
        print(json.dumps({"status": "ERROR", "message": f"Not a directory: {target}"}))
        return 2
    manifest = build_manifest(target, args.revision)
    if args.out:
        pathlib.Path(args.out).write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
