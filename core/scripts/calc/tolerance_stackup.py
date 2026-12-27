#!/usr/bin/env python3
"""1D tolerance stack-up: Worst-Case, RSS (3-sigma), and Monte Carlo + variance share (pure stdlib)."""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import random


def run_stackup(chain: list[dict], samples: int = 100000, seed: int = 42, target_min: float | None = None) -> dict:
    mean_sum = 0.0
    wc_half = 0.0
    var_sum = 0.0
    items_out = []

    for item in chain:
        sign = float(item.get("sign", 1.0))
        nominal = float(item["nominal"])
        upper = float(item.get("upper", item.get("tol", 0.0)))
        lower = float(item.get("lower", -item.get("tol", 0.0)))
        mid = nominal + 0.5 * (upper + lower)
        half = 0.5 * (upper - lower)
        cp = float(item.get("cp", 1.0))
        sigma = half / (3.0 * cp) if cp > 0 else 0.0
        var = sigma ** 2
        mean_sum += sign * mid
        wc_half += abs(sign) * half
        var_sum += var
        items_out.append({"name": item["name"], "sign": sign, "mid": mid, "half": half, "sigma": sigma, "var": var})

    rss_3sigma = 3.0 * math.sqrt(var_sum)
    rng = random.Random(seed)
    mc_below_min = 0
    mc_vals = []
    for _ in range(samples):
        val = sum(it["sign"] * rng.gauss(it["mid"], it["sigma"]) for it in items_out)
        mc_vals.append(val)
        if target_min is not None and val < target_min:
            mc_below_min += 1
    mc_vals.sort()
    p_low = mc_vals[int(0.00135 * samples)]
    p_high = mc_vals[min(samples - 1, int(0.99865 * samples))]

    variance_share = [
        {"name": it["name"], "share_pct": round(100.0 * it["var"] / var_sum, 1) if var_sum > 0 else 0.0}
        for it in items_out
    ]
    variance_share.sort(key=lambda x: x["share_pct"], reverse=True)

    return {
        "status": "PASS" if (target_min is None or (mean_sum - wc_half) >= target_min) else "AMBER",
        "source_status": "CALCULATED",
        "mean_mm": round(mean_sum, 4),
        "worst_case_mm": [round(mean_sum - wc_half, 4), round(mean_sum + wc_half, 4)],
        "rss_3sigma_mm": [round(mean_sum - rss_3sigma, 4), round(mean_sum + rss_3sigma, 4)],
        "monte_carlo_99_73_mm": [round(p_low, 4), round(p_high, 4)],
        "mc_samples": samples,
        "mc_fail_rate_pct": round(100.0 * mc_below_min / samples, 4) if target_min is not None else None,
        "variance_contribution": variance_share,
    }


def main() -> int:
    p = argparse.ArgumentParser(description="1D tolerance stack-up (WC, RSS, Monte Carlo).")
    p.add_argument("--input", required=True, help="JSON file with 'chain' list and optional 'target_min'")
    p.add_argument("--samples", type=int, default=100000)
    args = p.parse_args()
    spec = json.loads(pathlib.Path(args.input).read_text(encoding="utf-8"))
    res = run_stackup(spec["chain"], samples=args.samples, target_min=spec.get("target_min"))
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
