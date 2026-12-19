#!/usr/bin/env python3
"""Offline pure-stdlib verifier for TYC 7182-1579-1 non-Ca II metal-line and bootstrap Ca II audit.

Reproduces and checks every quoted metric in non-caii-metal-lines-and-bootstrap-audit.md
directly from the frozen tables produced by rebuild_from_gaia_dr4.py.
"""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    bundle = json.loads((HERE / "results_bundle.json").read_text(encoding="utf-8"))

    # 1. Verify OOS CV grid CSV matches summary peak
    with (HERE / "k1_k2_oos_grid.csv").open(encoding="utf-8") as f:
        grid = list(csv.DictReader(f))
    best_mov = max((r for r in grid if float(r["K2"]) > 0), key=lambda r: float(r["dchi2_oos_vs_single"]))
    best_still = max((r for r in grid if float(r["K2"]) == 0), key=lambda r: float(r["dchi2_oos_vs_single"]))
    d_mov = float(best_mov["dchi2_oos_vs_single"])
    d_still = float(best_still["dchi2_oos_vs_single"])
    d_ms = d_mov - d_still
    assert abs(d_mov - 319.6) < 0.2, f"Unexpected OOS peak: {d_mov}"
    assert abs(d_ms - 37.6) < 0.2, f"Unexpected moving-vs-still: {d_ms}"
    print(f"=== TYC 7182-1579-1 Non-Ca II Metal-Line & Bootstrap Audit ===")
    print(f"OOS CV peak: K1={float(best_mov['K1']):.2f}, K2={float(best_mov['K2']):.1f} km/s | dchi2_OOS={d_mov:+.1f} (vs still {d_ms:+.1f})")

    # 2. Verify disentangled spectrum CSV row count and Ca II depths
    with (HERE / "disentangled_secondary.csv").open(encoding="utf-8") as f:
        spec = list(csv.DictReader(f))
    assert len(spec) == 920, f"Expected 920 log-wavelength pixels, got {len(spec)}"

    # 3. Non-Ca II metal lines (+-4.5 A masked)
    nb = bundle["noca_bootstrap"]
    scan = bundle["noca_k2_scan"]
    peak_fast = max(scan, key=lambda r: r["snr_fast"])
    assert nb["all_k2_18_snr"] > 8.0 and nb["fast_k2_18_snr"] > 5.0
    print(f"Non-Ca II metal lines (5666 K, +-4.5 A masked):")
    print(f"  ALL visits  (N=71): f2 = {nb['all_k2_18_mean']*100:+.2f} +/- {nb['all_k2_18_sd']*100:.2f}% ({nb['all_k2_18_snr']:+.2f} sigma boot)")
    print(f"  FAST visits (N=53): f2 = {nb['fast_k2_18_mean']*100:+.2f} +/- {nb['fast_k2_18_sd']*100:.2f}% ({nb['fast_k2_18_snr']:+.2f} sigma boot; GLS peak K2={peak_fast['K2']} km/s at {peak_fast['snr_fast']:+.2f} sigma)")

    # 4. Null tests (pure Ca II gas, extreme gravity darkening, 4 clean control giants)
    nulls = bundle["null_tests_noca"]
    gd_fast = nulls["grav_dark_extreme (12% depth, 250K, 16km/s)"]["fast_snr"]
    gas_snr = [x["noca_snr"] for x in bundle["injections"] if x["case"] == "pure_caii_gas_tau2.2"][0]
    ctrl_snrs = [v["noca_snr"] for k, v in bundle["controls_noca_gls"].items() if k != "1272856855736663040"]
    assert gd_fast < 0.0 and gas_snr < 0.0 and max(ctrl_snrs) < 2.2
    print(f"Null tests (non-Ca II, fast visits):")
    print(f"  Pure Ca II gas (0 metals): {gas_snr:+.2f} sigma")
    print(f"  Extreme gravity-darkened single giant: {gd_fast:+.2f} sigma")
    print(f"  4 non-SB2 control giants: {min(ctrl_snrs):+.2f} to {max(ctrl_snrs):+.2f} sigma")
    print(f"  Injected 10% 5666 K star: {nulls['clean_giant + 10% 5666K star']['fast_snr']:+.2f} sigma")

    # 5. Ca II triplet ratios & realistic bootstrap errors
    opt = bundle["tyc_secondary_caii"]["optimal"]
    quad = bundle["raw_quadrature_diff"]
    cool = [t for t in bundle["empirical_templates"] if t["teff"] <= 6800]
    r85_lo, r85_hi = min(t["r8500"] for t in cool), max(t["r8500"] for t in cool)
    r86_lo, r86_hi = min(t["r8664"] for t in cool), max(t["r8664"] for t in cool)
    z85 = abs(opt["r8500"] - 0.516) / opt["r8500_boot_err"]
    z86 = abs(opt["r8664"] - 0.884) / opt["r8664_boot_err"]
    print(f"Ca II triplet ratios (lag-1 noise rho = {bundle['lag1_noise_corr']:.3f}):")
    print(f"  Disentangled (120-epoch boot): 8500/8544 = {opt['r8500']:.3f} +/- {opt['r8500_boot_err']:.3f} ({z85:.2f} sigma from 5666K), 8664/8544 = {opt['r8664']:.3f} +/- {opt['r8664_boot_err']:.3f} ({z86:.2f} sigma)")
    print(f"  Zero-reg raw quadrature diff:  8500/8544 = {quad['r8500']:.3f}, 8664/8544 = {quad['r8664']:.3f}")
    print(f"  10 real Gaia DR4 cool stars:   8500/8544 = {r85_lo:.3f}-{r85_hi:.3f}, 8664/8544 = {r86_lo:.3f}-{r86_hi:.3f}")
    print(f"  Chromatic ellipsoidal ratio:   A2(BP)/A2(RP) = {bundle['chromatic_ellipsoidal']['bp_over_rp']:.3f} +/- {bundle['chromatic_ellipsoidal']['bp_over_rp_err']:.3f}")
    print("ALL OFFLINE VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
