# Security Policy (`Agent-CAD-Skill`)

- **MCP Path Sandboxing:** Always launch CAD MCP servers restricted to the active project directory (e.g., SolidCraft `--allow-path <project_dir>`).
- **Strict Parameter Checks:** Enable `--param-check strict` where supported to prevent silent mis-routed mutations.
- **Loopback Only & Auth:** Never expose local HTTP CAD MCP ports beyond `127.0.0.1` without token authentication.
- **Version Gate (Autodesk Fusion):** Verify local Fusion build **`≥ 2703.1.20`** before enabling write actions (`CVE-2026-10789` mitigation).
- **No Secrets in Repo:** Store Onshape/cloud API keys and tokens exclusively in environment variables or OS secret stores.
- **Untrusted CAD Files:** Never execute embedded macros (`.FCMacro`, VBA, scripts) from third-party CAD downloads without explicit manual review.
- **Release Protection:** Never allow autonomous deletion of source files or silent overwriting of approved `release/` artifacts.
