#!/usr/bin/env python3
"""Validate all SSOT SKILL.md files, reference depth, links, JSON data, and YAML presets."""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "core" / "scripts"))
from _yaml_lite import load_yaml_file, parse_frontmatter  # noqa: E402

MAX_SKILL_LINES = 200
MAX_STARTUP_TOKENS_EST = 1200  # ~700-800 expected for 7 crisp skills
LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+)\)")


def estimate_tokens(text: str) -> int:
    return max(1, round(len(text) / 4))


def validate() -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    skills_dir = ROOT / "skills"
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    startup_tokens = 0
    skill_summaries = []

    for sd in skill_dirs:
        skill_md = sd / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"Missing SKILL.md in {sd.name}")
            continue
        text = skill_md.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) > MAX_SKILL_LINES:
            errors.append(f"{sd.name}/SKILL.md exceeds {MAX_SKILL_LINES} lines ({len(lines)})")
        fm, _ = parse_frontmatter(text)
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if name != sd.name:
            errors.append(f"{sd.name}/SKILL.md frontmatter name '{name}' != folder '{sd.name}'")
        if not desc or len(desc) < 40:
            errors.append(f"{sd.name}/SKILL.md description missing or too short")
        tokens_est = estimate_tokens(f"{name}: {desc}")
        startup_tokens += tokens_est
        skill_summaries.append({"skill": sd.name, "lines": len(lines), "startup_tokens_est": tokens_est})

        refs_dir = sd / "references"
        if refs_dir.exists():
            for item in refs_dir.rglob("*"):
                if item.is_dir():
                    errors.append(f"Nested dir forbidden under references/ (must be 1-level flat): {item.relative_to(ROOT)}")
                elif item.suffix == ".md":
                    rtext = item.read_text(encoding="utf-8")
                    if LINK_RE.search(rtext):
                        warnings.append(f"Chained relative link in reference {item.relative_to(ROOT)}")

        for match in LINK_RE.finditer(text):
            target = (sd / match.group(1)).resolve()
            if not target.exists():
                errors.append(f"Broken link in {sd.name}/SKILL.md -> {match.group(1)}")

    if startup_tokens > MAX_STARTUP_TOKENS_EST:
        errors.append(f"Total startup metadata tokens ({startup_tokens}) exceed cap ({MAX_STARTUP_TOKENS_EST})")

    data_count = 0
    for jf in sorted((ROOT / "core" / "data").glob("*.json")):
        data_count += 1
        try:
            payload = json.loads(jf.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON {jf.relative_to(ROOT)}: {exc}")
            continue
        meta = payload.get("_meta", {})
        if "source_status" not in meta:
            errors.append(f"Missing _meta.source_status in {jf.relative_to(ROOT)}")

    preset_count = 0
    for yf in sorted((ROOT / "core" / "presets").rglob("*.yaml")):
        preset_count += 1
        parsed = load_yaml_file(yf)
        if "source_status" not in parsed:
            errors.append(f"Missing source_status in preset {yf.relative_to(ROOT)}")

    status = "PASS" if not errors else "FAIL"
    return {
        "status": status,
        "skill_count": len(skill_summaries),
        "startup_tokens_est_total": startup_tokens,
        "data_files": data_count,
        "preset_files": preset_count,
        "skills": skill_summaries,
        "warnings": warnings,
        "errors": errors,
    }


def main() -> int:
    report = validate()
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
