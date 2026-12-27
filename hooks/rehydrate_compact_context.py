#!/usr/bin/env python3
"""SessionStart(compact) hook: re-inject compact CAD_STATE.md after context compaction."""
from __future__ import annotations

import json
import pathlib
import sys


def main() -> int:
    cwd = pathlib.Path.cwd()
    state = cwd / "CAD_STATE.md"
    if not state.exists():
        print(json.dumps({"status": "NO_STATE"}))
        return 0
    lines = state.read_text(encoding="utf-8").splitlines()[:60]
    print(json.dumps({"status": "REHYDRATED", "file": str(state), "summary": "\n".join(lines)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
