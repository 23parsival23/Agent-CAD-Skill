# BOM-Schema, Kostentreiber & Quellenanalyse

- **JSON-Eingabe (`bom-input.json`):** `object_name`, `batch_size`, `currency`, `items[]` mit `name`, `category` (`make`/`buy`/`standard`), `qty`, `material`, `process`, `unit_mass_kg`, `cost_band` (`LOW`/`MEDIUM`/`HIGH`/`UNVERIFIED`), `unit_cost` (`null` solange kein echtes Angebot vorliegt!), `sourcing_tier`, `lead_time_risk`, `standard_ref`, `notes`.
- **Kostentreiber prüfen:** `< ±0,05 mm` / `Ra < 0,8 µm`, zusätzliche Aufspannungen/Wärmebehandlung/Maskierung, Werkzeuge/NRE, Schraubenvielfalt.
- **Quellenrisiko-Stufen:** `standard_catalog` (gering), `multi_source_jobshop` (gering–mittel), `specialized_single_source` (**hoch** — Dual-Source/Puffer prüfen!).
