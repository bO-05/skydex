#!/usr/bin/env python3
"""Verify summary statistics and diagnostic thresholds across all 20 active
TESS Planet Candidates (PC) flagged as hidden eclipsing binaries in catalog.csv.

Usage:
    python3 findings/code/tess-pc-20-hidden-ebs/reproduce.py
"""
from __future__ import annotations

import csv
import json
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    with (here / "catalog.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    n_total = len(rows)
    sec_gt_3 = sum(1 for r in rows if float(r["secondary_snr"]) >= 3.0)
    oe_gt_3 = sum(1 for r in rows if float(r["odd_even_sigma"]) >= 3.0)
    both_gt_3 = sum(
        1 for r in rows
        if float(r["secondary_snr"]) >= 3.0 and float(r["odd_even_sigma"]) >= 3.0
    )
    prim_sec = sum(1 for r in rows if r["primary_flag"] == "secondary_eclipse")
    prim_oe = sum(1 for r in rows if r["primary_flag"] == "odd_even_asymmetry")
    periods = [float(r["period_days"]) for r in rows]
    max_sigs = [float(r["max_eb_sigma"]) for r in rows]

    summary = {
        "n_targets": n_total,
        "all_exofop_pc": all(r["exofop_disp"] == "PC" for r in rows),
        "period_range_days": [round(min(periods), 4), round(max(periods), 4)],
        "max_eb_sigma_range": [round(min(max_sigs), 2), round(max(max_sigs), 2)],
        "secondary_eclipse_ge_3sigma": sec_gt_3,
        "odd_even_asymmetry_ge_3sigma": oe_gt_3,
        "both_secondary_and_odd_even_ge_3sigma": both_gt_3,
        "primary_flag_counts": {
            "secondary_eclipse": prim_sec,
            "odd_even_asymmetry": prim_oe,
        },
        "lead_target": rows[0],
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
