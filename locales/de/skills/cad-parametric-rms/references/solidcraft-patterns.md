# SolidCraft-MCP-Muster

Default `solidcraft-cli mcp` stellt **Core-Tools** bereit: `find_commands`, `call_command`, `batch`, `inspect_design`, `measure`, `body_topology`, `screenshot`, `pending`, `skill_reference` (`--all-tools` bzw. ältere Server nutzen `list_commands`, `describe_command`, `execute`, `new_design`, `open`, `save`, `export`).

- **Flags:** `--param-check strict`, `--allow-path <projektordner>`.
- **Headless-Standard / Live auf Anforderung:** Standardmäßig immer **headless** über `solidcraft` (`--headless --structured`) konstruieren (spart RAM/GPU). Nur auf ausdrücklichen Wunsch (*„live in SolidCraft“*, *„im Viewport“*, *„bridged“*) auf `solidcraft-live` (`--connect 127.0.0.1:7878`) umschalten. Vor jedem Moduswechsel die `.sc`-Datei in `work/` speichern und neu laden!
- **Check vor Bau:** Sollwerte (`bbox`, Volumen, Lochabstände) *vorher* festhalten → bauen → `measure` → gezielt korrigieren.
- **Token-Schutz:** Niemals ungefilterten Befehlskatalog oder komplette Topology-Dumps anfordern (`find_commands` gezielt nutzen).
- **Typische Fallen prüfen:** stille Fehl-Cuts (trotz `success` → Volumendelta prüfen!), Achsenorientierung der `XZ`-Skizzenebene, Edge-Picks die an Nachbarkanten snappen.
- **Export:** **`STEP AP242`** neben `.sc` archivieren; `3MF` (`lay_on_print_faces: true`) für 3D-Druck.
