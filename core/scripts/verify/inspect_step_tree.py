#!/usr/bin/env python3
"""Kernel-free pure-stdlib STEP (ISO 10303-21) assembly/structure scanner.

Extracts schema, length-unit sanity, unique PRODUCT names, assembly usage
occurrence count (NAUO), and estimated max assembly depth without requiring OCP.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
from collections import defaultdict

SCHEMA_RE = re.compile(r"FILE_SCHEMA\s*\(\s*\(\s*'([^']+)'", re.IGNORECASE)
PRODUCT_RE = re.compile(r"#(\d+)\s*=\s*PRODUCT\s*\(\s*'([^']*)'\s*,\s*'([^']*)'", re.IGNORECASE)
DEF_FORM_RE = re.compile(r"#(\d+)\s*=\s*PRODUCT_DEFINITION_FORMATION(?:_WITH_SPECIFIED_SOURCE)?\s*\([^,]*,[^,]*,\s*#(\d+)", re.IGNORECASE)
PROD_DEF_RE = re.compile(r"#(\d+)\s*=\s*PRODUCT_DEFINITION\s*\([^,]*,[^,]*,\s*#(\d+)", re.IGNORECASE)
NAUO_RE = re.compile(
    r"NEXT_ASSEMBLY_USAGE_OCCURRENCE\s*\(\s*'[^']*'\s*,\s*'[^']*'\s*,\s*'[^']*'\s*,\s*#(\d+)\s*,\s*#(\d+)",
    re.IGNORECASE,
)
SI_LENGTH_RE = re.compile(r"SI_UNIT\s*\(\s*([^,)]+)\s*,\s*\.METRE\.\s*\)", re.IGNORECASE)


def _compute_max_depth(children: dict[str, list[str]], roots: list[str]) -> int:
    memo: dict[str, int] = {}

    def dfs(node: str, visiting: set[str]) -> int:
        if node in memo:
            return memo[node]
        if node in visiting:
            return 0
        visiting.add(node)
        best = 0
        for ch in children.get(node, ()):
            d = 1 + dfs(ch, visiting)
            if d > best:
                best = d
        visiting.remove(node)
        memo[node] = best
        return best

    return max((dfs(r, set()) for r in roots), default=0)


def inspect_step_text(text: str) -> dict:
    schema_m = SCHEMA_RE.search(text)
    schema = schema_m.group(1) if schema_m else "UNKNOWN"

    unit_m = SI_LENGTH_RE.search(text)
    if unit_m:
        prefix = unit_m.group(1).strip().upper()
        length_unit = "mm" if "MILLI" in prefix else ("m" if prefix == "$" else prefix)
    else:
        length_unit = "UNKNOWN"

    products = {pid: (name or code) for pid, code, name in PRODUCT_RE.findall(text)}
    forms = {fid: pid for fid, pid in DEF_FORM_RE.findall(text)}
    defs = {did: forms.get(fid, "") for did, fid in PROD_DEF_RE.findall(text)}

    children: dict[str, list[str]] = defaultdict(list)
    child_ids: set[str] = set()
    nauo_count = 0
    for parent_def, child_def in NAUO_RE.findall(text):
        nauo_count += 1
        children[parent_def].append(child_def)
        child_ids.add(child_def)

    roots = [d for d in defs if d not in child_ids]
    max_depth = _compute_max_depth(children, roots) if nauo_count else 0

    warnings = []
    if length_unit == "m":
        warnings.append("STEP length unit is meters (.METRE. with $ prefix); verify mm scaling on import!")
    if "AP203" in schema.upper():
        warnings.append("Legacy AP203 schema detected (no PMI/colors); prefer STEP AP242.")

    product_names = sorted({n for n in products.values() if n})
    return {
        "status": "OK",
        "source_status": "PARSED_TEXT_ONLY_NO_BREP",
        "schema": schema,
        "length_unit": length_unit,
        "unique_products": len(products),
        "assembly_occurrences": nauo_count,
        "estimated_max_depth": max_depth,
        "product_names_sample": product_names[:25],
        "warnings": warnings,
    }


def main() -> int:
    if len(sys.argv) < 2:
        print(json.dumps({"status": "ERROR", "usage": "inspect_step_tree.py <file.step>"}))
        return 2
    p = pathlib.Path(sys.argv[1])
    if not p.exists():
        print(json.dumps({"status": "ERROR", "message": f"File not found: {p}"}))
        return 2
    res = inspect_step_text(p.read_text(encoding="utf-8", errors="ignore"))
    res["file"] = str(p)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
