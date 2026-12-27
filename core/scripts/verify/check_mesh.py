#!/usr/bin/env python3
"""Pure-stdlib STL mesh oracle: bounding box, signed volume, surface area, and edge manifoldness."""
from __future__ import annotations

import json
import math
import pathlib
import struct
import sys
from collections import Counter


def _parse_ascii_stl(text: str) -> list[tuple[tuple[float, float, float], ...]]:
    tris = []
    verts = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("vertex "):
            parts = s.split()
            if len(parts) >= 4:
                verts.append((float(parts[1]), float(parts[2]), float(parts[3])))
                if len(verts) == 3:
                    tris.append(tuple(verts))
                    verts = []
    return tris


def _parse_binary_stl(raw: bytes) -> list[tuple[tuple[float, float, float], ...]]:
    count = struct.unpack_from("<I", raw, 80)[0]
    tris = []
    offset = 84
    for _ in range(count):
        if offset + 50 > len(raw):
            break
        vals = struct.unpack_from("<12f", raw, offset)
        tris.append(((vals[3], vals[4], vals[5]), (vals[6], vals[7], vals[8]), (vals[9], vals[10], vals[11])))
        offset += 50
    return tris


def _quant(v: tuple[float, float, float], tol: float = 1e-5) -> tuple[int, int, int]:
    return (round(v[0] / tol), round(v[1] / tol), round(v[2] / tol))


def analyze_stl(path: pathlib.Path) -> dict:
    raw = path.read_bytes()
    if len(raw) >= 84:
        expected = 84 + 50 * struct.unpack_from("<I", raw, 80)[0]
        if expected == len(raw):
            tris = _parse_binary_stl(raw)
            fmt = "binary_stl"
        else:
            tris = _parse_ascii_stl(raw.decode("utf-8", errors="ignore"))
            fmt = "ascii_stl"
    else:
        tris = _parse_ascii_stl(raw.decode("utf-8", errors="ignore"))
        fmt = "ascii_stl"

    if not tris:
        return {"status": "FAIL", "error": "No triangles parsed", "file": str(path)}

    min_v = [math.inf, math.inf, math.inf]
    max_v = [-math.inf, -math.inf, -math.inf]
    vol6 = 0.0
    area = 0.0
    degenerate = 0
    edges: Counter = Counter()

    for a, b, c in tris:
        for v in (a, b, c):
            for i in range(3):
                if v[i] < min_v[i]:
                    min_v[i] = v[i]
                if v[i] > max_v[i]:
                    max_v[i] = v[i]
        ux, uy, uz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
        vx, vy, vz = c[0] - a[0], c[1] - a[1], c[2] - a[2]
        cx, cy, cz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        tri_area = 0.5 * math.sqrt(cx * cx + cy * cy + cz * cz)
        if tri_area < 1e-12:
            degenerate += 1
        area += tri_area
        vol6 += (
            a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0])
        )
        qa, qb, qc = _quant(a), _quant(b), _quant(c)
        for p, q in ((qa, qb), (qb, qc), (qc, qa)):
            edges[(p, q) if p <= q else (q, p)] += 1

    open_edges = sum(1 for c in edges.values() if c == 1)
    non_manifold_edges = sum(1 for c in edges.values() if c > 2)
    bbox = [round(max_v[i] - min_v[i], 4) for i in range(3)]
    signed_vol = vol6 / 6.0
    watertight = open_edges == 0 and non_manifold_edges == 0 and degenerate == 0

    warnings = []
    if max(bbox) < 1.0:
        warnings.append("Max dimension < 1.0: check meters vs mm scaling!")
    if signed_vol < 0:
        warnings.append("Negative signed volume: inverted triangle winding/normals.")

    return {
        "status": "PASS" if (watertight and signed_vol > 0) else "FAIL",
        "format": fmt,
        "triangles": len(tris),
        "bbox_min": [round(x, 4) for x in min_v],
        "bbox_max": [round(x, 4) for x in max_v],
        "bbox_size": bbox,
        "volume_signed_units3": round(signed_vol, 4),
        "surface_area_units2": round(area, 4),
        "degenerate_triangles": degenerate,
        "open_edges": open_edges,
        "non_manifold_edges": non_manifold_edges,
        "watertight": watertight,
        "warnings": warnings,
    }


def main() -> int:
    if len(sys.argv) < 2:
        print(json.dumps({"status": "ERROR", "usage": "check_mesh.py <part.stl>"}))
        return 2
    p = pathlib.Path(sys.argv[1])
    if not p.exists():
        print(json.dumps({"status": "ERROR", "message": f"File not found: {p}"}))
        return 2
    if p.suffix.lower() != ".stl":
        print(json.dumps({
            "status": "NOT_SUPPORTED",
            "message": f"Pure-stdlib check_mesh.py supports .stl directly; install 'trimesh' extra for {p.suffix}.",
        }))
        return 3
    res = analyze_stl(p)
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
