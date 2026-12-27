"""Unit tests for Agent CAD Skill v1 foundation (pure stdlib unittest)."""
from __future__ import annotations

import json
import pathlib
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "core" / "scripts" / "calc"))
sys.path.insert(0, str(ROOT / "core" / "scripts" / "verify"))
sys.path.insert(0, str(ROOT / "hooks"))

import ashby_select  # noqa: E402
import audit_drawing_gps  # noqa: E402
import check_mesh  # noqa: E402
import inspect_step_tree  # noqa: E402
import iso286_fits  # noqa: E402
import pre_cad_gate  # noqa: E402
import stop_claim_gate  # noqa: E402
import tolerance_stackup  # noqa: E402


def _write_unit_cube_ascii_stl(path: pathlib.Path, size: float = 10.0) -> None:
    s = size
    # Outward-wound 12 triangles of a cube [0,s]^3
    faces = [
        ((0, 0, 0), (0, s, 0), (s, s, 0)), ((0, 0, 0), (s, s, 0), (s, 0, 0)),  # bottom z=0
        ((0, 0, s), (s, 0, s), (s, s, s)), ((0, 0, s), (s, s, s), (0, s, s)),  # top z=s
        ((0, 0, 0), (s, 0, 0), (s, 0, s)), ((0, 0, 0), (s, 0, s), (0, 0, s)),  # front y=0
        ((0, s, 0), (0, s, s), (s, s, s)), ((0, s, 0), (s, s, s), (s, s, 0)),  # back y=s
        ((0, 0, 0), (0, 0, s), (0, s, s)), ((0, 0, 0), (0, s, s), (0, s, 0)),  # left x=0
        ((s, 0, 0), (s, s, 0), (s, s, s)), ((s, 0, 0), (s, s, s), (s, 0, s)),  # right x=s
    ]
    lines = ["solid cube"]
    for a, b, c in faces:
        lines.append("  facet normal 0 0 0")
        lines.append("    outer loop")
        for v in (a, b, c):
            lines.append(f"      vertex {v[0]} {v[1]} {v[2]}")
        lines.append("    endloop")
        lines.append("  endfacet")
    lines.append("endsolid cube")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _write_unit_cube_binary_stl(path: pathlib.Path, size: float = 10.0) -> None:
    s = size
    faces = [
        ((0, 0, 0), (0, s, 0), (s, s, 0)), ((0, 0, 0), (s, s, 0), (s, 0, 0)),
        ((0, 0, s), (s, 0, s), (s, s, s)), ((0, 0, s), (s, s, s), (0, s, s)),
        ((0, 0, 0), (s, 0, 0), (s, 0, s)), ((0, 0, 0), (s, 0, s), (0, 0, s)),
        ((0, s, 0), (0, s, s), (s, s, s)), ((0, s, 0), (s, s, s), (s, s, 0)),
        ((0, 0, 0), (0, 0, s), (0, s, s)), ((0, 0, 0), (0, s, s), (0, s, 0)),
        ((s, 0, 0), (s, s, 0), (s, s, s)), ((s, 0, 0), (s, s, s), (s, 0, s)),
    ]
    buf = bytearray(b"bin cube".ljust(80, b"\x00"))
    buf.extend(struct.pack("<I", len(faces)))
    for a, b, c in faces:
        buf.extend(struct.pack("<12fH", 0, 0, 0, *a, *b, *c, 0))
    path.write_bytes(bytes(buf))


class TestCalculationsAndOracles(unittest.TestCase):
    def test_iso286_it7_90mm(self) -> None:
        res = iso286_fits.calc_it_width_um(90.0, "IT7")
        self.assertEqual(res["status"], "OK")
        # 80..120 range: D_geo=sqrt(9600)~97.98, i~2.17 um, IT7 = 16*i ~ 34.7 um (ISO table: 35 um)
        self.assertAlmostEqual(res["tolerance_width_um_formula"], 34.74, delta=0.5)

    def test_tolerance_stackup_bearing_retention(self) -> None:
        # Matches the LB-40-HT axial clearance example
        chain = [
            {"name": "groove_span_Lg", "sign": 1, "nominal": 26.050, "upper": 0.030, "lower": -0.030},
            {"name": "bearing_width_B", "sign": -1, "nominal": 23.000, "upper": 0.000, "lower": -0.120},
            {"name": "retaining_ring_s", "sign": -1, "nominal": 3.000, "upper": 0.000, "lower": -0.080},
        ]
        res = tolerance_stackup.run_stackup(chain, samples=50000, seed=7, target_min=0.0)
        self.assertEqual(res["status"], "PASS")
        self.assertAlmostEqual(res["mean_mm"], 0.150, places=3)
        self.assertAlmostEqual(res["worst_case_mm"][0], 0.020, places=3)
        self.assertAlmostEqual(res["worst_case_mm"][1], 0.280, places=3)
        self.assertEqual(res["variance_contribution"][0]["name"], "bearing_width_B")

    def test_ashby_edm_filter(self) -> None:
        res = ashby_select.rank_materials("stiff_beam", edm_only=True)
        self.assertEqual(res["status"], "OK")
        names = [r["material"] for r in res["ranking"]]
        self.assertNotIn("POM-C", names)
        self.assertIn("Ti6Al4V", names)

    def test_check_mesh_ascii_and_binary_cube(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ascii_p = pathlib.Path(td) / "cube_ascii.stl"
            bin_p = pathlib.Path(td) / "cube_bin.stl"
            _write_unit_cube_ascii_stl(ascii_p, 10.0)
            _write_unit_cube_binary_stl(bin_p, 10.0)
            for p in (ascii_p, bin_p):
                res = check_mesh.analyze_stl(p)
                self.assertEqual(res["status"], "PASS", res)
                self.assertTrue(res["watertight"])
                self.assertAlmostEqual(res["volume_signed_units3"], 1000.0, delta=0.1)
                self.assertAlmostEqual(res["surface_area_units2"], 600.0, delta=0.1)
                self.assertEqual(res["bbox_size"], [10.0, 10.0, 10.0])

    def test_gps_audit_catches_legacy_and_allows_dated(self) -> None:
        bad = audit_drawing_gps.audit_text("General tol: ISO 2768-mK\nSurface: ISO 1302 Ra 1.6\n")
        self.assertEqual(bad["status"], "FAIL")
        self.assertGreaterEqual(bad["finding_count"], 2)
        good = audit_drawing_gps.audit_text("ISO 8015 | ISO 2768:2026-m | ISO 22081 | ISO 21920 Ra 1.6\n")
        self.assertEqual(good["status"], "PASS")
        legacy_dated = audit_drawing_gps.audit_text("Legacy: ISO 2768-mK (1989)\n")
        self.assertEqual(legacy_dated["status"], "PASS")

    def test_hooks_block_and_allow(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td)
            code, _ = pre_cad_gate.check_gate(d, "balanced")
            self.assertEqual(code, 2)
            code_auto, _ = pre_cad_gate.check_gate(d, "autonomous")
            self.assertEqual(code_auto, 0)
            (d / "design-brief.yaml").write_text("object_name: bracket\n", encoding="utf-8")
            code_ok, _ = pre_cad_gate.check_gate(d, "balanced")
            self.assertEqual(code_ok, 0)

            code_stop_missing, _ = stop_claim_gate.check_completion(d)
            self.assertEqual(code_stop_missing, 2)
            (d / "verification-report.md").write_text("- **Final Verdict:** `FAIL`\n", encoding="utf-8")
            code_stop_fail, _ = stop_claim_gate.check_completion(d)
            self.assertEqual(code_stop_fail, 2)
            (d / "verification-report.md").write_text("- **Final Verdict:** `PASS`\n", encoding="utf-8")
            code_stop_pass, _ = stop_claim_gate.check_completion(d)
            self.assertEqual(code_stop_pass, 0)

    def test_inspect_step_tree(self) -> None:
        sample = """ISO-10303-21;
HEADER;
FILE_SCHEMA(('AP242_MANAGED_MODEL_BASED_3D_ENGINEERING_MIM_LF'));
ENDSEC;
DATA;
#1 = ( LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.) );
#10 = PRODUCT('ASM','TopAssembly','',(#99));
#11 = PRODUCT('BRK','Bracket','',(#99));
#20 = PRODUCT_DEFINITION_FORMATION('','',#10);
#21 = PRODUCT_DEFINITION_FORMATION('','',#11);
#30 = PRODUCT_DEFINITION('design','',#20,#98);
#31 = PRODUCT_DEFINITION('design','',#21,#98);
#40 = NEXT_ASSEMBLY_USAGE_OCCURRENCE('u1','b1','',#30,#31,$);
#41 = NEXT_ASSEMBLY_USAGE_OCCURRENCE('u2','b2','',#30,#31,$);
ENDSEC;
END-ISO-10303-21;
"""
        res = inspect_step_tree.inspect_step_text(sample)
        self.assertEqual(res["status"], "OK")
        self.assertEqual(res["length_unit"], "mm")
        self.assertEqual(res["unique_products"], 2)
        self.assertEqual(res["assembly_occurrences"], 2)
        self.assertEqual(res["estimated_max_depth"], 1)
        self.assertIn("AP242", res["schema"])

    def test_validate_skill_cli(self) -> None:
        proc = subprocess.run([sys.executable, str(ROOT / "core" / "scripts" / "release" / "validate_skill.py")], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["status"], "PASS")
        self.assertEqual(data["skill_count"], 7)


if __name__ == "__main__":
    unittest.main()
