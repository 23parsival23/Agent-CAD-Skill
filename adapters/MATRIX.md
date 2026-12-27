# Coding-Agent Adapter Matrix (Late 2026)

All adapters are synced deterministically from the **authoritative English SSOT (`skills/`)** via `python3 scripts/sync_adapters.py`. Never edit copied skill files under `adapters/*/*/skills/` directly.

| Coding Agent | Project Discovery Path | Extra Agent-Specific Sidecar / Features | Deterministic Hooks | MCP Config |
| :--- | :--- | :--- | :--- | :--- |
| **Claude Code** | `.claude/skills/<name>/SKILL.md` | Optional `allowed-tools` (scoped, never bare `Bash`), `context: fork` (ideal for `cad-simulation-fem` & `cad-cfd-thermal`) | `.claude/settings.json` (`PreToolUse`, `PostToolUse`, `Stop`, `SessionStart/compact`; Exit `2` blocks) | `claude mcp add solidcraft -- solidcraft-cli mcp --allow-path <dir>` |
| **OpenAI Codex** | `.agents/skills/<name>/SKILL.md` | Reads only `name` & `description`; use `agents/openai.yaml` sidecar for invocation policy & MCP dependencies; 2% startup budget | Sandbox modes (`read-only`/`workspace-write`) + approval policy | `~/.codex/config.toml` |
| **Cursor** | `.agents/skills/` or `.cursor/skills/` (fallback `.claude/skills/`) | Complementary `.cursor/rules/*.mdc` for always-on gates | Workflow script enforcement | `.cursor/mcp.json` |
| **GitHub Copilot** | `.github/skills/` or `.agents/skills/` | Supports `context: inline | fork`, `disable-model-invocation` | CI workflow gates (`.github/workflows/ci.yml`) | VS Code `mcp.json` / Copilot CLI plugins |
| **Google Antigravity / Gemini CLI** | `.agents/skills/<name>/SKILL.md` (Global: `~/.gemini/config/skills/`, 1 level flat) or native plugin `plugins/agent-cad-skill/` | `plugin.json` bundle built via `scripts/build_release.py --target antigravity-plugin` (single toggleable card synced to Remote) | Sync hooks (`PreToolUse`, `PostToolUse`, `Stop`, `SessionStart`) + OS sandbox | `~/.gemini/config/mcp_config.json` (key `serverUrl`) |

## `npx skills` Compatibility

The repo root exposes `skills/` following the open `agentskills.io` layout (`skills/<name>/SKILL.md`). Phase 2 adds marketplace/plugin manifests for Claude Code and Antigravity.
