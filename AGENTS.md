# Repository Developer Rules (`Agent-CAD-Skill`)

- **SSOT:** `skills/` and `core/` (English) are authoritative. Never edit generated files under `adapters/*/skills/` directly; run `python3 scripts/sync_adapters.py`.
- **i18n:** Mirror structural changes to `locales/de/`. Keep English and German filenames aligned and verify with `python3 core/scripts/release/check_i18n.py`.
- **Token Economy:** Every `SKILL.md` must stay ≤ 200 lines and ≤ 2,500 words. All `references/*.md` files must sit exactly 1 directory level deep inside their skill without multi-hop chains.
- **Data Integrity:** Tag every norm/preset entry with `source_status` (`CALCULATED`, `TYPICAL_STARTING_VALUE`, `REFERENCE_TEMPLATE`, `UNVERIFIED_PLACEHOLDER`). Never fabricate DIN/ISO/FKM table numbers.
- **No PDM/PLM:** Use plain engineering object names (`bracket`, `angle`, `plate`, `housing`, `flange`, `shaft`). Keep PDM/PLM schemas out of this repo.
- **Mandatory Checks:** Run before opening a PR:
  ```bash
  python3 core/scripts/release/validate_skill.py
  python3 core/scripts/release/check_i18n.py
  python3 -m unittest discover -s tests -v
  python3 scripts/sync_adapters.py --check
  ```
