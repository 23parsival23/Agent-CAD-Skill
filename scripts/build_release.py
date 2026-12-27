#!/usr/bin/env python3
"""Build an English-only SSOT release bundle (ZIP + SHA-256) for Agent-CAD-Skill."""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
INCLUDE_PATHS = [
    "README.md",
    "LICENSE-MIT",
    "LICENSE-APACHE",
    "SECURITY.md",
    "TEST_MATRIX.md",
    "pyproject.toml",
    ".claude-plugin",
    "skills",
    "core",
    "hooks",
    "adapters",
    "evals",
    "scripts/sync_adapters.py",
]


def build_bundle(version: str, out_dir: pathlib.Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_name = f"agent-cad-skill-{version}-en.zip"
    zip_path = out_dir / zip_name
    file_count = 0

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel in INCLUDE_PATHS:
            src = ROOT / rel
            if not src.exists():
                continue
            if src.is_file():
                zf.write(src, f"agent-cad-skill-{version}/{rel}")
                file_count += 1
            else:
                for p in sorted(src.rglob("*")):
                    if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
                        arc = f"agent-cad-skill-{version}/{p.relative_to(ROOT)}"
                        zf.write(p, arc)
                        file_count += 1

    digest = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    sha_path = out_dir / f"{zip_name}.sha256"
    sha_path.write_text(f"{digest}  {zip_name}\n", encoding="utf-8")
    return {
        "status": "PASS",
        "version": version,
        "bundle": str(zip_path),
        "sha256_file": str(sha_path),
        "sha256": digest,
        "files_packed": file_count,
        "bytes": zip_path.stat().st_size,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Build English SSOT release bundle.")
    ap.add_argument("--version", default="v0.1.0")
    ap.add_argument("--out-dir", default="dist")
    args = ap.parse_args()
    res = build_bundle(args.version, pathlib.Path(args.out_dir).resolve())
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
