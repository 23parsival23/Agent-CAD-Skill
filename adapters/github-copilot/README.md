# GitHub Copilot Adapter

Copilot reads skills from `.github/skills/` (synced by `scripts/sync_adapters.py`) or `.agents/skills/`.
Add `cad-engineering-ci` checks to your project's `.github/workflows/` to run `audit_drawing_gps.py` and `check_mesh.py` / `verify_brep_ocp.py` on pull requests.
