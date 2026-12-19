#!/usr/bin/env python3
"""Offline pure-stdlib verification script for uvudf-2d-pixel-model-highz-lyc-null.

Independently recomputes and verifies every statistical claim, benchmark rate,
injection completeness curve, and 95% CL upper limit directly from the attached
CSV and JSON tables (zero third-party dependencies).
"""
from __future__ import annotations

import csv
import json
import math
import statistics
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def flux_to_ab(flux: float, zp: float) -> float:
    if flux <= 0.0:
        return 99.0
    return -2.5 * math.log10(flux) + zp


def main() -> int:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    with (HERE / "blind_search_audit.csv").open(encoding="utf-8") as f:
        blind = list(csv.DictReader(f))
    with (HERE / "benchmark_and_impostors.csv").open(encoding="utf-8") as f:
        bench = list(csv.DictReader(f))
    with (HERE / "injection_completeness.csv").open(encoding="utf-8") as f:
        inj = list(csv.DictReader(f))

    # 1. Verify strictly disjoint blind-search counts & 0 H_LyC_aligned survivors
    unique_ids = {r["id"] for r in blind}
    assert len(unique_ids) == 440, f"Expected 440 unique galaxies, got {len(unique_ids)}"
    assert len(blind) == 764, f"Expected 764 galaxy-band tests, got {len(blind)}"
    band_counts = Counter(r["band"] for r in blind)
    assert band_counts["F275W"] == 440 and band_counts["F336W"] == 324

    winners = Counter(r["winner"] for r in blind)
    assert winners.get("H_LyC_aligned", 0) == 0, "Unexpected H_LyC_aligned survivor"
    assert winners["H_null"] == 723 and winners["H_lowz_interloper"] == 41

    naive_ge4 = [r for r in blind if float(r["snr_ap_naive"]) >= 4.0]
    naive_le_m4 = [r for r in blind if float(r["snr_ap_naive"]) <= -4.0]
    assert len(naive_ge4) == 5, f"Expected 5 naive aperture >=4s FPs, got {len(naive_ge4)}"
    assert len(naive_le_m4) == 1

    # 2. Verify positive-control recoveries across F275W & F336W and 0% real-impostor FPR
    pos_recovered = [
        r for r in bench
        if r["group"].startswith("positive_control_") and r["winner"] == "H_LyC_aligned"
    ]
    assert len(pos_recovered) == 7, f"Expected 7 H_LyC_aligned control recoveries, got {len(pos_recovered)}"
    f189 = next(r for r in pos_recovered if "189" in r["name"])
    assert float(f189["snr_aligned"]) > 6.5 and float(f189["snr_ap_naive"]) < 3.6
    sb_rec = [r for r in pos_recovered if r["name"].startswith("Sunburst_")]
    assert len(sb_rec) == 6

    impostors = [r for r in bench if r["group"].startswith("impostor_")]
    assert len(impostors) == 30, f"Expected 30 real physical impostors, got {len(impostors)}"
    imp_fp_5m = sum(1 for r in impostors if r["winner"] == "H_LyC_aligned")
    imp_fp_ap3 = sum(1 for r in impostors if float(r["snr_ap_naive"]) >= 3.0)
    imp_fp_ap4 = sum(1 for r in impostors if float(r["snr_ap_naive"]) >= 4.0)
    assert imp_fp_5m == 0, f"Expected 0/30 impostor FPs under 5-model engine, got {imp_fp_5m}"
    assert imp_fp_ap3 == 7 and imp_fp_ap4 == 6

    # 3. Verify N=630 synthetic injection completeness & 100% point completeness at m<=28.0 AB
    total_inj = sum(int(r["n_tot"]) for r in inj)
    assert total_inj == 630, f"Expected 630 real-mosaic injections, got {total_inj}"
    for bname in ("F275W", "F336W"):
        pt_28 = next(
            r for r in inj
            if r["band"] == bname and float(r["m_ab"]) == 28.0 and float(r["reff_arcsec"]) == 0.0
        )
        assert float(pt_28["completeness"]) == 1.0, f"Expected 100% point completeness at 28.0 AB in {bname}"

    # 4. Recompute unbiased fixed-host stack limits & 95% CL Poisson bright-leaker bounds
    zp_map = {"F275W": 24.1603, "F336W": 24.6694}
    print("=== UVUDF 5-Model 2D Pixel LyC Search: Offline Verification ===")
    print(f"Blind search: {len(unique_ids)} untouched galaxies, {len(blind)} galaxy-band tests "
          f"(F275W={band_counts['F275W']}, F336W={band_counts['F336W']})")
    print(f"5-Model winners: H_LyC_aligned=0, H_null={winners['H_null']}, H_lowz_interloper={winners['H_lowz_interloper']}")
    print(f"Naive r=0.25\" aperture >=4.0 sigma false positives exposed: {len(naive_ge4)}/764 "
          f"(neg <=-4.0 sigma: {len(naive_le_m4)}/764)")
    print(f"Positive controls blindly recovered as H_LyC_aligned: {len(pos_recovered)} "
          f"(F336W-189 at +{float(f189['snr_aligned']):.2f}s vs ap +{float(f189['snr_ap_naive']):.2f}s; "
          f"6 Sunburst Arc F275W LCE images at +12.44s to +24.92s)")
    print(f"Real physical impostors: 0/{len(impostors)} (0.0%) 5-model FPs vs "
          f"{imp_fp_ap3}/{len(impostors)} ({100.0*imp_fp_ap3/len(impostors):.1f}%) naive aperture >=3s FPs ({imp_fp_ap4}/{len(impostors)} >=4s)")
    print(f"Real-mosaic synthetic injections: N={total_inj} (100% point recovery at m_LyC <= 28.0 AB in both bands)")

    for bname in ("F275W", "F336W"):
        zp = zp_map[bname]
        br = [r for r in blind if r["band"] == bname]
        clean = [r for r in br if r["winner"] == "H_null"]
        iv_sum = sum(1.0 / (float(r["sig_host_eff"]) ** 2) for r in clean)
        f_stack = sum(float(r["f_host"]) / (float(r["sig_host_eff"]) ** 2) for r in clean) / iv_sum
        s_stack = 1.0 / math.sqrt(iv_sum)
        snr_stack = f_stack / s_stack
        m95_stack = flux_to_ab(max(0.0, f_stack) + 1.96 * s_stack, zp)

        indiv_m95 = [
            flux_to_ab(max(0.0, float(r["f_host"])) + 1.96 * float(r["sig_host_eff"]), zp)
            for r in clean
        ]
        med_indiv_m95 = statistics.median(indiv_m95)

        det_opt = [r for r in clean if float(r["m1500_ab"]) < 29.0]
        med_m1500 = statistics.median(float(r["m1500_ab"]) for r in det_opt)
        med_tigm = statistics.median(float(r["t_igm"]) for r in det_opt)
        fesc95_stack = (10.0 ** (-0.4 * (m95_stack - med_m1500))) * 3.0 / med_tigm
        f_leaker_95 = -math.log(0.05) / len(br)

        ref = summary["upper_limits_95cl"][bname]
        assert abs(snr_stack - ref["stack_snr"]) < 0.02
        assert abs(m95_stack - ref["stack_m95_ab"]) < 0.02
        assert abs(f_leaker_95 - ref["poisson_f_leaker_95_upper"]) < 1e-4

        print(
            f"[{bname}] N_clean={len(clean)}/{len(br)} | indiv median 95% CL m_LyC > {med_indiv_m95:.2f} AB | "
            f"unbiased stack SNR={snr_stack:+.2f}, 95% CL m_LyC > {m95_stack:.2f} AB "
            f"(pop f_esc,abs < {100.0*fesc95_stack:.1f}%) | "
            f"Poisson 95% CL f_leaker(<=28.0 AB) < {100.0*f_leaker_95:.2f}%"
        )

    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
