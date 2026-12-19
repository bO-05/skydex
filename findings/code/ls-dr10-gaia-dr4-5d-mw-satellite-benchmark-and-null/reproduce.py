#!/usr/bin/env python3
"""Pure-stdlib offline verifier for the LS-DR10.1 x Gaia DR4 5D Milky Way satellite benchmark & null."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    with (HERE / "benchmark_24_targets.csv").open(encoding="utf-8") as f:
        bench = list(csv.DictReader(f))
    with (HERE / "injection_completeness.csv").open(encoding="utf-8") as f:
        inj = list(csv.DictReader(f))

    # 1. Verify 24-target real-population benchmark (8/8 known UFDs, 0/16 real physical impostors)
    pos = [r for r in bench if r["group"] == "positive_mw_sat"]
    imp = [r for r in bench if r["group"] != "positive_mw_sat"]
    gal = [r for r in bench if r["group"] == "impostor_bg_cluster"]
    assert len(pos) == 8, f"Expected 8 positive controls, got {len(pos)}"
    assert len(imp) == 16, f"Expected 16 real physical impostors, got {len(imp)}"
    n_pos_ok = sum(1 for r in pos if r["winner"] == "H_MW_sat" and float(r["ts_gr"]) >= 40.0 and float(r["ts_z_heldout"]) >= 12.0)
    n_imp_fp = sum(1 for r in imp if r["winner"] == "H_MW_sat")
    n_gal_ok = sum(1 for r in gal if r["winner"] == "H_bg_cluster")
    assert n_pos_ok == 8, f"Expected 8/8 known UFDs passing 0-FP gate, got {n_pos_ok}"
    assert n_imp_fp == 0, f"Expected 0/16 impostor FPs, got {n_imp_fp}"
    assert n_gal_ok == 6, f"Expected 6/6 z=0.30-0.51 redMaPPer clusters classified H_bg_cluster, got {n_gal_ok}"

    # 2. Verify blind recoveries & empirical null ceiling across 152.13 deg^2
    area = float(s["effective_area_deg2"])
    assert abs(area - 152.13) < 0.05
    assert len(s["known_blind_recoveries"]) == 9
    nc = s["empirical_null_ceiling"]
    assert nc["real_sga_masked_max_z"] <= max(nc["color_shuffled_max_z_list"])
    assert nc["off_isochrone_red_max_z"] > nc["real_sga_masked_max_z"]

    # 3. Recompute 95% CL Sigma_95 = 2.9957 / (C * area) for all 640 real-sky MIST injections
    tot_inj = 0
    for r in inj:
        nt = int(r["n_trials"])
        nr = int(r["n_recovered"])
        c = float(r["completeness"])
        tot_inj += nt
        assert abs(c - nr / nt) < 1e-3
        if c > 0:
            s95_calc = 2.9957 / (c * area)
            s95_rep = float(r["sigma_95_deg2"])
            assert abs(s95_calc - s95_rep) / s95_calc < 1e-3, f"Sigma_95 mismatch: {s95_calc} vs {s95_rep}"
    assert tot_inj == 640, f"Expected 640 injections, got {tot_inj}"

    print(
        f"ALL CHECKS PASSED: {n_pos_ok}/8 known MW UFDs (M_V=-4.3 to +0.4, d=39-111 kpc) recovered; "
        f"{n_imp_fp}/16 real impostors (6/6 redMaPPer clusters classified H_bg_cluster); "
        f"9/9 blind recoveries across {area:.2f} deg^2; "
        f"{tot_inj} real-sky MIST injections verified (Sigma_95 < {2.9957/area:.4f} deg^-2 at C=100%)."
    )


if __name__ == "__main__":
    main()
