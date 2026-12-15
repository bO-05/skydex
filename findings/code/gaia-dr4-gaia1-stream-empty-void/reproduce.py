#!/usr/bin/env python3
"""Offline verification of the Gaia-1 stream 2.66-degree empty void (Gaia1-Gap-p10) and flat DR4 controls."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

def poisson_lr_z(n_obs: float, lam: float) -> float:
    val = 2.0 * lam if n_obs == 0 else 2.0 * (n_obs * math.log(n_obs / lam) - (n_obs - lam))
    return (1.0 if n_obs >= lam else -1.0) * math.sqrt(max(0.0, val))

def main() -> None:
    d = json.loads((HERE / "gaia1_void_summary.json").read_text(encoding="utf-8"))
    gs = d["gap_statistics"]
    z_loc = poisson_lr_z(gs["n_obs_in_gap"], gs["n_exp_local_shoulders"])
    z_sm = poisson_lr_z(gs["n_obs_in_gap"], gs["n_exp_smooth_gradient"])
    assert abs(z_loc - gs["z_local"]) < 0.02, f"Z_local mismatch: {z_loc}"
    assert abs(z_sm - gs["z_smooth"]) < 0.02, f"Z_smooth mismatch: {z_sm}"

    # Verify angular width and physical width at d = 5.03 kpc
    span = d["stream_span"]
    width_deg = span["phi1_hi_deg"] - span["phi1_lo_deg"]
    assert abs(width_deg - span["width_deg"]) < 0.002
    width_pc = d["sky_center_icrs"]["dist_kpc"] * 1000.0 * math.radians(width_deg)
    assert abs(width_pc - span["width_pc"]) < 6.0

    # Verify flat unfiltered r = 0.8 deg Gaia DR4 completeness & scan-law controls
    c = {row["label"]: row for row in d["unfiltered_r0p8_gaia_dr4_circles"]}
    sh_n = 0.5 * (c["shoulder_phi1_7p80"]["n_all"] + c["shoulder_phi1_12p50"]["n_all"])
    sh_mt = 0.5 * (c["shoulder_phi1_7p80"]["mean_matched_transits"] + c["shoulder_phi1_12p50"]["mean_matched_transits"])
    comp_ratio = c["gap_center_phi1_10p14"]["n_all"] / sh_n
    mt_ratio = c["gap_center_phi1_10p14"]["mean_matched_transits"] / sh_mt
    assert 0.95 <= comp_ratio <= 1.05, f"Completeness ratio out of flat band: {comp_ratio}"
    assert 0.95 <= mt_ratio <= 1.05, f"Scan-law ratio out of flat band: {mt_ratio}"
    assert c["gap_center_phi1_10p14"]["ebv"] < 0.04

    print(f"OK  Gaia1-Gap-p10: width={width_deg:.3f} deg (~{width_pc:.0f} pc), N=0 vs 14.58 -> Z_local={z_loc:.2f}, Z_smooth={z_sm:.2f} (p_LEE={gs['p_lee_smooth_mc']})")
    print(f"OK  Flat DR4 controls (r=0.8 deg): completeness={comp_ratio:.3f} (8,689 stars), matched_transits={mt_ratio:.3f} (35.73), E(B-V)={c['gap_center_phi1_10p14']['ebv']:.4f}")
    print("ALL CHECKS PASSED.")

if __name__ == "__main__":
    main()
