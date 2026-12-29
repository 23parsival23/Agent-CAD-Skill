#!/usr/bin/env python3
"""Build release bundles (English SSOT ZIP or single-card Antigravity plugin ZIP) + SHA-256."""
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
    "plugin.json",
    "assets",
    ".claude-plugin",
    "skills",
    "core",
    "hooks",
    "adapters",
    "evals",
    "scripts/sync_adapters.py",
]


def _write_sha256(zip_path: pathlib.Path) -> tuple[pathlib.Path, str]:
    digest = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    sha_path = zip_path.parent / f"{zip_path.name}.sha256"
    sha_path.write_text(f"{digest}  {zip_path.name}\n", encoding="utf-8")
    return sha_path, digest


def build_ssot_bundle(version: str, out_dir: pathlib.Path) -> dict:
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

    sha_path, digest = _write_sha256(zip_path)
    return {
        "status": "PASS",
        "target": "ssot",
        "version": version,
        "bundle": str(zip_path),
        "sha256_file": str(sha_path),
        "sha256": digest,
        "files_packed": file_count,
        "bytes": zip_path.stat().st_size,
    }


def build_antigravity_plugin(version: str, out_dir: pathlib.Path) -> dict:
    """Build a self-contained Antigravity plugin ZIP (plugin.json + assets/ + skills/ + core/)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_name = f"agent-cad-skill-antigravity-plugin-{version}.zip"
    zip_path = out_dir / zip_name
    manifest = ROOT / "adapters" / "gemini-antigravity" / "plugin.json"
    file_count = 0

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(manifest, "agent-cad-skill/plugin.json")
        file_count += 1
        for folder in ("assets", "skills", "core"):
            src_root = ROOT / folder
            for p in sorted(src_root.rglob("*")):
                if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
                    arc = f"agent-cad-skill/{folder}/{p.relative_to(src_root)}"
                    zf.write(p, arc)
                    file_count += 1

    sha_path, digest = _write_sha256(zip_path)
    return {
        "status": "PASS",
        "target": "antigravity-plugin",
        "version": version,
        "bundle": str(zip_path),
        "sha256_file": str(sha_path),
        "sha256": digest,
        "files_packed": file_count,
        "bytes": zip_path.stat().st_size,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Build Agent-CAD-Skill release bundles.")
    ap.add_argument("--version", default="v0.2.0")
    ap.add_argument("--out-dir", default="dist")
    ap.add_argument("--target", choices=["ssot", "antigravity-plugin", "all"], default="ssot")
    args = ap.parse_args()

    out_dir = pathlib.Path(args.out_dir).resolve()
    if args.target == "ssot":
        res = build_ssot_bundle(args.version, out_dir)
    elif args.target == "antigravity-plugin":
        res = build_antigravity_plugin(args.version, out_dir)
    else:
        res = {
            "status": "PASS",
            "bundles": [
                build_ssot_bundle(args.version, out_dir),
                build_antigravity_plugin(args.version, out_dir),
            ],
        }
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
