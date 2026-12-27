# BOM Schema, Cost Drivers & Sourcing Analysis Rubric

## Input JSON Schema (`bom-input.json`)

```json
{
  "object_name": "pump bearing housing assembly",
  "batch_size": 250,
  "currency": "EUR",
  "items": [
    {
      "name": "pump bearing housing",
      "category": "make",
      "qty": 1,
      "material": "EN-GJS-400-15",
      "process": "sand-casting + CNC finish",
      "unit_mass_kg": 4.2,
      "cost_band": "MEDIUM",
      "unit_cost": null,
      "sourcing_tier": "multi_source_jobshop",
      "lead_time_risk": "MEDIUM",
      "standard_ref": "DIN EN 1563",
      "notes": "Confirm foundry pattern lead time"
    }
  ]
}
```

*(Keep `unit_cost: null` unless the user explicitly provided a quote or rate — never invent prices!)*

## Cost-Driver Checklist (No Invented Prices)

- **Tolerance cliffs:** `< ±0.05 mm` or `Ra < 0.8 µm` driving grinding/EDM/CMM inspection.
- **Extra setups & multi-stage chains:** Heat treat, anodizing/masking, welding + stress relief + post-machining.
- **Tooling / NRE:** Casting patterns, injection molds, press-brake/stamping dies, EDM electrodes, custom fixtures.
- **Fastener & variant sprawl:** Unnecessary mix of bolt sizes, head drives, or near-duplicate brackets.

## Sourcing-Risk Tiers

| Tier | Risk | Typical Action |
| :--- | :---: | :--- |
| `standard_catalog` | LOW | Multi-vendor DIN/ISO fasteners, standard bearings/seals |
| `multi_source_jobshop` | LOW–MED | Standard CNC, sheet metal, laser cutting, polymer AM |
| `specialized_single_source` | **HIGH** | Proprietary motors/drives, custom optics, specialized LPBF/casting — flag dual-source or buffer strategy! |
