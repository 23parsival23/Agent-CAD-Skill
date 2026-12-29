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
sys.path.insert(0, str(ROOT / "core" / "scripts" / "release"))
sys.path.insert(0, str(ROOT / "core" / "scripts" / "verify"))
sys.path.insert(0, str(ROOT / "hooks"))

import ashby_select  # noqa: E402
import audit_drawing_gps  # noqa: E402
import buckling_check  # noqa: E402
import build_bom  # noqa: E402
import check_mesh  # noqa: E402
import din743_shaft  # noqa: E402
import fkm_linear  # noqa: E402
import inspect_step_tree  # noqa: E402
import iso281_bearing  # noqa: E402
import iso286_fits  # noqa: E402
import pre_cad_gate  # noqa: E402
import stop_claim_gate  # noqa: E402
import thermo_fluids  # noqa: E402
import tolerance_stackup  # noqa: E402
import vdi2230_bolt  # noqa: E402
import weld_throat_calc  # noqa: E402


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

    def test_iso281_6208_vs_6308(self) -> None:
        r6208 = iso281_bearing.calc_bearing_life(
            C_kN=32.5, C0_kN=19.0, Fr_N=3000, Fa_N=750, rpm=1480, f0=14.0, K_A=1.25, target_L10h=25000
        )
        self.assertEqual(r6208["status"], "FAIL")
        self.assertLess(r6208["L10h"], 20000)

        r6308 = iso281_bearing.calc_bearing_life(
            C_kN=42.3, C0_kN=24.0, Fr_N=3000, Fa_N=750, rpm=1480, f0=13.2, K_A=1.25, target_L10h=25000
        )
        self.assertEqual(r6308["status"], "PASS")
        self.assertGreater(r6308["L10h"], 25000)
        self.assertGreater(r6308["S0_static_safety"], 5.0)

    def test_vdi2230_r10_washer_fix(self) -> None:
        # Direct M10 10.9 on cast iron without washer -> high surface pressure FAIL
        direct = vdi2230_bolt.calc_vdi2230(
            thread="M10", prop_class="10.9", clamp_len_mm=22.0,
            FA_N=4641.0, FQ_N=1933.0, alpha_A=1.6, p_G_MPa=420.0,
        )
        self.assertEqual(direct["status"], "FAIL")
        self.assertIn("R10_SURFACE_PRESSURE_EXCEEDED", direct["failures"])

        # With hardened ISO 7090 washer (dw = 18.0 mm) -> PASS
        washer = vdi2230_bolt.calc_vdi2230(
            thread="M10", prop_class="10.9", clamp_len_mm=22.0,
            FA_N=4641.0, FQ_N=1933.0, alpha_A=1.6, p_G_MPa=420.0, dw_mm=18.0,
        )
        self.assertEqual(washer["status"], "PASS")
        self.assertLess(washer["R10_p_max_MPa"], 420.0)
        self.assertGreater(washer["R13_tightening_torque_Nm"], 30.0)

    def test_fkm_linear_pass_and_escalation(self) -> None:
        ok = fkm_linear.calc_fkm_linear(
            material_family="cast_iron", Rp02_MPa=250.0, Rm_MPa=400.0,
            sigma_max_static_MPa=25.4, sigma_a_MPa=9.2, sigma_m_MPa=9.2,
            K_t=1.45, j_s=1.4, j_D=1.4, j_G=1.25, f_W_sigma=0.35, M_sigma=0.35,
        )
        self.assertEqual(ok["status"], "PASS")
        self.assertLess(ok["static"]["a_BK_s"], 1.0)
        self.assertLess(ok["fatigue"]["a_BK_D"], 1.0)
        self.assertFalse(ok["escalate_to_fkm_nonlinear"])

        hot_alu = fkm_linear.calc_fkm_linear(
            material_family="aluminum", Rp02_MPa=240.0, Rm_MPa=290.0,
            sigma_max_static_MPa=50.0, temp_C=250.0,
        )
        self.assertEqual(hot_alu["status"], "OUT_OF_VALIDITY")

        over = fkm_linear.calc_fkm_linear(
            material_family="steel", Rp02_MPa=235.0, Rm_MPa=360.0,
            sigma_max_static_MPa=220.0, K_t=1.5,
        )
        self.assertEqual(over["status"], "FAIL")
        self.assertTrue(over["escalate_to_fkm_nonlinear"])

    def test_thermo_fluids_smooth_vs_finned(self) -> None:
        smooth = thermo_fluids.solve_surface_temp(Q_W=49.0, area_m2=0.052, T_amb_C=30.0, emissivity=0.85, air_vel_ms=0.0)
        self.assertEqual(smooth["status"], "FAIL")
        self.assertGreater(smooth["T_surface_C"], 70.0)

        finned_forced = thermo_fluids.solve_surface_temp(Q_W=49.0, area_m2=0.115, T_amb_C=30.0, emissivity=0.85, air_vel_ms=1.0)
        self.assertEqual(finned_forced["status"], "PASS")
        self.assertLess(finned_forced["T_surface_C"], 65.0)

    def test_buckling_euler_and_tetmajer(self) -> None:
        # Slender rod (L=1000, d=20 mm): Euler regime, low F_crit
        import math
        d = 20.0
        A = math.pi * (d ** 2) / 4.0
        Imin = math.pi * (d ** 4) / 64.0
        res_fail = buckling_check.check_buckling(force_N=10000, length_mm=1000, area_mm2=A, I_min_mm4=Imin, end_condition="pinned-pinned", safety_factor=3.0)
        self.assertEqual(res_fail["status"], "FAIL")
        self.assertIn("euler", res_fail["method"])

        res_ok = buckling_check.check_buckling(force_N=5000, length_mm=400, area_mm2=A, I_min_mm4=Imin, end_condition="fixed-fixed", safety_factor=3.0)
        self.assertEqual(res_ok["status"], "PASS")

    def test_din743_shaft_screening(self) -> None:
        ok = din743_shaft.calc_shaft(d_outer_mm=40.0, M_b_a_Nm=120.0, M_t_m_Nm=80.0, M_t_a_Nm=20.0)
        self.assertEqual(ok["status"], "PASS")
        self.assertGreater(ok["S_D_fatigue"], 1.2)
        self.assertGreater(ok["S_S_static"], 1.2)

        fail = din743_shaft.calc_shaft(d_outer_mm=20.0, M_b_a_Nm=300.0, M_t_m_Nm=200.0, M_t_a_Nm=100.0)
        self.assertEqual(fail["status"], "FAIL")

    def test_weld_throat_calc(self) -> None:
        ok = weld_throat_calc.calc_fillet_weld(force_N=20000, throat_a_mm=4.0, length_mm=100.0, weld_count=2, material="S355", iso5817_class="C")
        self.assertEqual(ok["status"], "PASS")
        self.assertLessEqual(ok["utilization"], 1.0)

        fail = weld_throat_calc.calc_fillet_weld(force_N=120000, throat_a_mm=3.0, length_mm=50.0, weld_count=1, material="S235")
        self.assertEqual(fail["status"], "FAIL")

    def test_build_bom_no_invented_prices(self) -> None:
        spec = {
            "object_name": "test assembly",
            "batch_size": 50,
            "currency": "EUR",
            "items": [
                {"name": "housing", "category": "make", "qty": 1, "material": "EN-GJS-400-15", "unit_mass_kg": 4.2, "cost_band": "MEDIUM", "unit_cost": None, "sourcing_tier": "multi_source_jobshop", "lead_time_risk": "MEDIUM"},
                {"name": "servo motor", "category": "buy", "qty": 1, "material": "assembly", "unit_mass_kg": 2.1, "cost_band": "HIGH", "unit_cost": 350.0, "sourcing_tier": "specialized_single_source", "lead_time_risk": "HIGH"},
                {"name": "M10 bolt", "category": "standard", "qty": 4, "material": "10.9", "unit_mass_kg": 0.03, "cost_band": "LOW", "unit_cost": 0.5, "sourcing_tier": "standard_catalog", "lead_time_risk": "LOW"},
            ],
        }
        summary, csv_text, md_text = build_bom.rollup_bom(spec)
        self.assertEqual(summary["status"], "OK")
        self.assertEqual(summary["total_qty"], 6)
        self.assertAlmostEqual(summary["total_mass_kg"], 6.42, places=2)
        self.assertEqual(summary["priced_lines"], 2)
        self.assertEqual(summary["unpriced_lines"], 1)
        self.assertAlmostEqual(summary["priced_subtotal_per_unit"], 352.0, places=2)
        self.assertEqual(len(summary["high_sourcing_risks"]), 1)
        self.assertIn("housing", csv_text)
        self.assertIn("High Sourcing", md_text)

    def test_validate_skill_cli(self) -> None:
        proc = subprocess.run([sys.executable, str(ROOT / "core" / "scripts" / "release" / "validate_skill.py")], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["status"], "PASS")
        self.assertEqual(data["skill_count"], 10)


if __name__ == "__main__":
    unittest.main()
