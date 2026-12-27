#!/usr/bin/env python3
"""Deterministic BOM roll-up generator (JSON, CSV, Markdown) — pure Python stdlib.

Never invents prices: sums currency totals ONLY for items with explicit numeric
`unit_cost` provided by the user. Flags unpriced items, mass totals, make/buy/standard
counts, and high sourcing/lead-time risks.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import pathlib
from collections import Counter


def rollup_bom(spec: dict) -> tuple[dict, str, str]:
    items = spec.get("items", [])
    currency = spec.get("currency", "EUR")
    obj = spec.get("object_name", "unnamed assembly")
    batch = spec.get("batch_size", 1)

    total_qty = 0
    total_mass_kg = 0.0
    priced_total = 0.0
    priced_items = 0
    unpriced_items = 0
    cat_counts: Counter = Counter()
    sourcing_counts: Counter = Counter()
    high_risks = []
    unverified_items = []
    rows = []

    for it in items:
        qty = int(it.get("qty", 1))
        mass = it.get("unit_mass_kg")
        mass_sub = round(qty * float(mass), 4) if mass is not None else None
        if mass_sub is not None:
            total_mass_kg += mass_sub

        uc = it.get("unit_cost")
        cost_sub = None
        if isinstance(uc, (int, float)):
            cost_sub = round(qty * float(uc), 2)
            priced_total += cost_sub
            priced_items += 1
        else:
            unpriced_items += 1

        cat = it.get("category", "unclassified")
        tier = it.get("sourcing_tier", "UNVERIFIED")
        lt_risk = it.get("lead_time_risk", "UNVERIFIED")
        cost_band = it.get("cost_band", "UNVERIFIED")

        total_qty += qty
        cat_counts[cat] += 1
        sourcing_counts[tier] += 1
        if tier == "specialized_single_source" or lt_risk == "HIGH":
            high_risks.append({"name": it["name"], "sourcing_tier": tier, "lead_time_risk": lt_risk})
        if "UNVERIFIED" in (tier, lt_risk, cost_band) or it.get("unverified"):
            unverified_items.append(it["name"])

        rows.append({
            "name": it["name"],
            "category": cat,
            "qty": qty,
            "material": it.get("material", ""),
            "process": it.get("process", ""),
            "unit_mass_kg": mass,
            "line_mass_kg": mass_sub,
            "cost_band": cost_band,
            "unit_cost": uc,
            "line_cost": cost_sub,
            "sourcing_tier": tier,
            "lead_time_risk": lt_risk,
            "standard_ref": it.get("standard_ref", ""),
            "notes": it.get("notes", ""),
        })

    summary = {
        "status": "OK",
        "source_status": "USER_SUPPLIED_PRICES_ONLY" if priced_items else "QUALITATIVE_NO_PRICES",
        "object_name": obj,
        "batch_size": batch,
        "currency": currency,
        "unique_lines": len(rows),
        "total_qty": total_qty,
        "total_mass_kg": round(total_mass_kg, 4),
        "category_lines": dict(cat_counts),
        "sourcing_lines": dict(sourcing_counts),
        "priced_lines": priced_items,
        "unpriced_lines": unpriced_items,
        "priced_subtotal_per_unit": round(priced_total, 2) if priced_items else None,
        "high_sourcing_risks": high_risks,
        "unverified_items": unverified_items,
        "items": rows,
    }

    # CSV
    buf = io.StringIO()
    cols = ["name", "category", "qty", "material", "process", "unit_mass_kg", "line_mass_kg",
            "cost_band", "unit_cost", "line_cost", "sourcing_tier", "lead_time_risk", "standard_ref", "notes"]
    writer = csv.DictWriter(buf, fieldnames=cols)
    writer.writeheader()
    writer.writerows(rows)
    csv_text = buf.getvalue()

    # Markdown
    md = [
        f"# Engineering BOM — {obj}",
        "",
        f"- **Batch size:** `{batch}` | **Unique lines:** `{len(rows)}` | **Total parts:** `{total_qty}` | **Known mass:** `{round(total_mass_kg, 3)} kg`",
        f"- **Pricing basis:** `{summary['source_status']}`" + (f" (`{round(priced_total, 2)} {currency}` priced subtotal across `{priced_items}/{len(rows)}` lines)" if priced_items else " *(no prices invented)*"),
        f"- **Make / Buy / Standard lines:** `{dict(cat_counts)}`",
        "",
        "| Part Name | Cat | Qty | Material | Process | Mass (kg) | Cost Band | Unit Cost | Sourcing Tier | Lead Risk | Ref / Notes |",
        "| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :---: | :--- |",
    ]
    for r in rows:
        m_str = f"{r['line_mass_kg']:.3f}" if r["line_mass_kg"] is not None else "—"
        c_str = f"{r['unit_cost']:.2f} {currency}" if isinstance(r["unit_cost"], (int, float)) else "—"
        ref_note = " — ".join(x for x in (r["standard_ref"], r["notes"]) if x)
        md.append(f"| {r['name']} | {r['category']} | {r['qty']} | {r['material']} | {r['process']} | {m_str} | {r['cost_band']} | {c_str} | {r['sourcing_tier']} | {r['lead_time_risk']} | {ref_note} |")
    if high_risks:
        md.extend(["", "## High Sourcing / Lead-Time Risks"])
        for hr in high_risks:
            md.append(f"- **{hr['name']}** (`{hr['sourcing_tier']}`, lead-time risk: `{hr['lead_time_risk']}`)")
    if unverified_items:
        md.extend(["", "## Unverified Items", f"- {', '.join(unverified_items)}"])
    md_text = "\n".join(md) + "\n"
    return summary, csv_text, md_text


def main() -> int:
    ap = argparse.ArgumentParser(description="Build deterministic BOM (JSON, CSV, Markdown).")
    ap.add_argument("--input", required=True, help="BOM input JSON file")
    ap.add_argument("--out-dir", help="Optional output directory for BOM.json, BOM.csv, BOM.md")
    args = ap.parse_args()

    spec = json.loads(pathlib.Path(args.input).read_text(encoding="utf-8"))
    summary, csv_text, md_text = rollup_bom(spec)
    if args.out_dir:
        out = pathlib.Path(args.out_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "BOM.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        (out / "BOM.csv").write_text(csv_text, encoding="utf-8")
        (out / "BOM.md").write_text(md_text, encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
