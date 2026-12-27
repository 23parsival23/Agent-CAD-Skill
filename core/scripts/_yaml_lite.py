"""Minimal YAML helper: uses PyYAML if installed, otherwise parses simple flat/list YAML."""
from __future__ import annotations

import pathlib
from typing import Any


def _coerce_scalar(raw: str) -> Any:
    s = raw.strip()
    if s in ("null", "~", ""):
        return None
    if s.lower() == "true":
        return True
    if s.lower() == "false":
        return False
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    try:
        return int(s)
    except ValueError:
        pass
    try:
        return float(s)
    except ValueError:
        return s


def load_yaml_file(path: pathlib.Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(text)
        return data if isinstance(data, dict) else {}
    except ImportError:
        pass

    result: dict[str, Any] = {}
    current_list_key: str | None = None
    for line in text.splitlines():
        stripped = line.split(" #", 1)[0].strip() if " #" in line else line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and current_list_key is not None:
            result.setdefault(current_list_key, []).append(_coerce_scalar(stripped[2:]))
            continue
        if ":" in stripped:
            key, val = stripped.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val == "":
                result[key] = []
                current_list_key = key
            else:
                result[key] = _coerce_scalar(val)
                current_list_key = None
    return result


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Parse simple YAML frontmatter (supports >- folded block scalars)."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text
    fm_block = text[4:end]
    body = text[end + 4 :].lstrip("\n")
    data: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []
    for line in fm_block.splitlines():
        if line.startswith((" ", "\t")) and current_key is not None:
            buf.append(line.strip())
            continue
        if current_key is not None:
            data[current_key] = " ".join(buf).strip()
            current_key = None
            buf = []
        if ":" in line:
            k, v = line.split(":", 1)
            k, v = k.strip(), v.strip()
            if v in (">-", ">", "|-", "|"):
                current_key = k
                buf = []
            else:
                data[k] = v.strip('"').strip("'")
    if current_key is not None:
        data[current_key] = " ".join(buf).strip()
    return data, body
