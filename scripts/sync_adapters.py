#!/usr/bin/env python3
"""Deterministically sync English SSOT skills/ into thin coding-agent adapters/."""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
SSOT_SKILLS = ROOT / "skills"
ADAPTERS = {
    "claude-code": pathlib.Path("adapters/claude-code/.claude/skills"),
    "codex-openai": pathlib.Path("adapters/codex-openai/.agents/skills"),
    "cursor": pathlib.Path("adapters/cursor/.agents/skills"),
    "github-copilot": pathlib.Path("adapters/github-copilot/.github/skills"),
    "gemini-antigravity": pathlib.Path("adapters/gemini-antigravity/.agents/skills"),
}


def tree_digest(base: pathlib.Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if not base.exists():
        return out
    for p in sorted(base.rglob("*")):
        if p.is_file():
            out[str(p.relative_to(base))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync English SSOT skills/ into adapters/.")
    parser.add_argument("--check", action="store_true", help="Verify adapters match SSOT without modifying files")
    args = parser.parse_args()

    ssot_hash = tree_digest(SSOT_SKILLS)
    drifts = {}

    for name, rel in ADAPTERS.items():
        target = ROOT / rel
        if args.check:
            cur = tree_digest(target)
            if cur != ssot_hash:
                drifts[name] = {
                    "missing_or_changed": sorted(k for k, v in ssot_hash.items() if cur.get(k) != v),
                    "extra": sorted(k for k in cur if k not in ssot_hash),
                }
        else:
            if target.exists():
                shutil.rmtree(target)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(SSOT_SKILLS, target)

    status = "PASS" if not drifts else "FAIL"
    print(json.dumps({"status": status, "mode": "check" if args.check else "sync", "adapters": list(ADAPTERS), "drifts": drifts}, indent=2))
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
