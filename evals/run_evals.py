#!/usr/bin/env python3
"""Pure-stdlib trigger evaluation harness for Agent-CAD-Skill.

Scores how accurately each golden query in evals/trigger_evals.json maps to the
7 flat skill descriptions (lexical/token baseline — no LLM call required).
Also flags negative out-of-scope queries that falsely match a skill.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "core" / "scripts"))
from _yaml_lite import parse_frontmatter  # noqa: E402

STOPWORDS = {
    "the", "and", "for", "with", "this", "from", "that", "use", "when", "asks",
    "into", "using", "across", "only", "more", "than", "not", "all", "are", "how",
    "what", "should", "put", "add", "run", "set", "up", "to", "a", "an", "of", "in",
    "on", "or", "by", "as", "is", "it",
}

# Domain synonym hints reinforcing lexical matching on skill descriptions
SKILL_KEYWORDS = {
    "cad-engineering": {"vdi", "2221", "2206", "dfmea", "release", "package", "verification", "requirements", "orchestrates", "end-to-end", "review", "design", "complete", "assembly", "fixture", "concept", "comparison"},
    "cad-materials-mechanics": {"vdi", "2230", "bolt", "bolts", "flange", "ashby", "stainless", "titanium", "seawater", "material", "materials", "fkm", "bearing", "l10h", "6308", "buckling", "euler", "rod", "seal", "o-ring", "ip67", "retaining", "ring", "din", "472", "spring", "shaft", "743", "belt", "pulley", "bending", "torsion", "groove", "preload", "pressure"},
    "cad-parametric-rms": {"stl", "parametric", "solidcraft", "rms", "drag", "chain", "hydraulic", "hose", "routing", "linear", "axis", "motor", "nema", "iec", "b5", "connector", "fan", "welded", "frame", "lifting", "leveling", "tnp", "datum", "planes", "sketches", "sensor", "sensors", "switch", "gantry", "guard", "step", "bracket", "servo"},
    "cad-drawing-gps": {"drawing", "title", "block", "iso", "2768", "21920", "1302", "14405", "5459", "286", "tolerance", "stack-up", "rss", "monte", "carlo", "worst-case", "fit", "h7", "g6", "datum", "3-2-1", "surface", "callouts", "audit", "envelope"},
    "cad-simulation-fem": {"calculix", "fea", "fem", "mesh", "convergence", "singularity", "fillet", "defeature", "c3d10", "gmsh", "quadratic", "reaction", "forces", "hand", "calculations", "pretension", "contact", "pylife", "fatigue", "hotspot", "stress", "simulation"},
    "cad-cfd-thermal": {"convection", "cooling", "fins", "13732-1", "touch", "temperature", "pipe", "pressure", "drop", "npsh", "cavitation", "coolprop", "manifold", "cross-drilled", "bleed", "drain", "vacuum", "virtual", "leaks", "openfoam", "foamlib", "checkmesh", "cold", "plate", "thermal", "cfd", "fluid"},
    "cad-dfx-manufacturing": {"lpbf", "ti6al4v", "powder", "escape", "machining", "allowance", "grinding", "reliefs", "plunge-ground", "roughness", "edm", "wire-edm", "recast", "recast-layer", "cnc", "milling", "pocket", "fdm", "overhang", "teardrop", "heat-set", "sla", "resin", "hollow", "sheet", "metal", "k-factor", "bend", "dxf", "casting", "heuvers", "8062-3", "rmag", "injection", "molding", "rib", "20457", "weld", "5817", "throat", "anodizing", "coating", "masking", "hybrid", "process", "chain", "dogbone", "plywood", "kicad", "pcb", "dfa", "poka-yoke", "31051", "espr", "dpp"},
    "cad-engineering-audit": {"audit", "cad-engineering-audit", "decompose", "weaknesses", "critique", "full", "comprehensive", "german", "engineer", "feedback", "existing", "improvements"},
    "cad-engineering-bom": {"bom", "cad-engineering-bom", "bill", "materials", "cost", "breakdown", "sourcing", "single-source", "lead-time", "make-or-buy", "procurement", "supplier"},
}


def _tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9][a-z0-9_-]*", text.lower()) if len(t) > 1 and t not in STOPWORDS}


def load_skills() -> dict[str, set[str]]:
    skills = {}
    for sd in sorted((ROOT / "skills").iterdir()):
        smd = sd / "SKILL.md"
        if not smd.exists():
            continue
        fm, _ = parse_frontmatter(smd.read_text(encoding="utf-8"))
        desc = fm.get("description", "")
        desc_pos = re.split(r"\bDo not (?:load|use)\b", desc, flags=re.IGNORECASE)[0]
        skills[sd.name] = _tokens(desc_pos) | SKILL_KEYWORDS.get(sd.name, set())
    return skills


def predict_skills(query: str, skill_vocab: dict[str, set[str]], min_score: int = 2) -> list[str]:
    q_toks = _tokens(query)
    scored = []
    for sname, vocab in skill_vocab.items():
        overlap = len(q_toks & vocab)
        if overlap >= min_score:
            scored.append((overlap, sname))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return [s for _, s in scored[:2]]


def run() -> dict:
    data = json.loads((ROOT / "evals" / "trigger_evals.json").read_text(encoding="utf-8"))
    vocab = load_skills()
    pos_hit = 0
    pos_total = 0
    neg_pass = 0
    neg_total = 0
    misses = []

    for case in data["cases"]:
        pred = predict_skills(case["query"], vocab)
        exp = case["expected"]
        if not exp:
            neg_total += 1
            if not pred:
                neg_pass += 1
            else:
                misses.append({"query": case["query"], "expected": exp, "predicted": pred})
        else:
            pos_total += 1
            if any(e in pred for e in exp):
                pos_hit += 1
            else:
                misses.append({"query": case["query"], "expected": exp, "predicted": pred})

    pos_acc = round(100.0 * pos_hit / pos_total, 1) if pos_total else 100.0
    neg_acc = round(100.0 * neg_pass / neg_total, 1) if neg_total else 100.0
    status = "PASS" if (pos_acc >= 90.0 and neg_acc == 100.0) else "FAIL"
    return {
        "status": status,
        "positive_cases": pos_total,
        "positive_hit_rate_pct": pos_acc,
        "negative_cases": neg_total,
        "negative_rejection_pct": neg_acc,
        "misses": misses,
    }


def main() -> int:
    res = run()
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
