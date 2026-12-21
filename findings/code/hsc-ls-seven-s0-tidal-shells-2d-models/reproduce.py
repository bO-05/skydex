#!/usr/bin/env python3
"""Pure-stdlib offline verification script for hsc-ls-seven-s0-tidal-shells-2d-models.

Verifies every exported CSV column (flat LCDM distances, shell radii, debris mass
fractions, circular velocities, Hernquist-Quinn / orbital merger ages, photometric
color/SB consistency), every frozen 5-model competing gate, >= 2.0 deg sky
disjointness from all 28 prior Skydex extragalactic-tidal-features coordinates,
real-positive / real-impostor benchmark calibration (14/15 impostor rejection),
and exact screening funnel accounting.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
CATALOG_CSV = HERE / "catalog.csv"
CONTROLS_JSON = HERE / "benchmark_and_controls.json"

# Planck 2018 flat LCDM parameters matching tidal_2d_engine.cosmo_distances
H0 = 67.4
OM = 0.315
OL = 0.685
C_KMS = 299792.458
KPC_PER_KMS_TO_GYR = 0.977792


def cosmo_distances(z: float) -> tuple[float, float]:
    """Return (d_L_mpc, kpc_per_arcsec) in flat LCDM via 1000-step midpoint quadrature."""
    n = 1000
    dz = z / n
    chi = 0.0
    for i in range(n):
        zi = (i + 0.5) * dz
        ez = math.sqrt(OM * ((1.0 + zi) ** 3) + OL)
        chi += dz / ez
    dc_mpc = (C_KMS / H0) * chi
    dl_mpc = dc_mpc * (1.0 + z)
    da_mpc = dc_mpc / (1.0 + z)
    kpc_per_arcsec = da_mpc * 1000.0 * (math.pi / (180.0 * 3600.0))
    return dl_mpc, kpc_per_arcsec


def angsep_deg(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    c = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(r1 - r2)
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def passes_frozen_gate(rec: dict, gates: dict) -> tuple[bool, list[str]]:
    if not rec.get("ok", True):
        return False, ["engine_skip"]
    fails = []
    if rec["heldout_snr_h2d"] < gates["H_artifact_heldout_snr_min"] or rec["heldout_snr_d2h"] < gates["H_artifact_heldout_snr_min"]:
        fails.append("heldout_snr")
    if rec["r_dual_roi"] < gates["H_artifact_r_dual_roi_min"] or rec["r_dual_odd"] < gates["H_artifact_r_dual_odd_min"]:
        fails.append("dual_corr")
    if rec["dmu_r_h_d"] > gates["H_artifact_dmu_r_max"]:
        fails.append("dmu_mismatch")
    if rec["dbic_smooth_hsc"] < gates["H_smooth_halo_dbic_hsc_min"] or rec["dbic_smooth_decam"] < gates["H_smooth_halo_dbic_decam_min"]:
        fails.append("dbic_smooth")
    if (
        rec["dbic_psf_hsc"] < gates["H_psf_wing_dbic_hsc_min"]
        or rec["dbic_psf_decam"] < gates["H_psf_wing_dbic_decam_min"]
        or min(rec["r_psf_hsc"], rec["r_psf_decam"]) < gates["H_psf_wing_ratio_host_min"]
        or rec["r_psf_star"] < gates["H_psf_wing_ratio_star_min"]
    ):
        fails.append("psf_wing")
    if (
        (rec["i100_mjysr"] is not None and rec["i100_mjysr"] >= gates["H_cirrus_i100_max_mjysr"])
        or rec["ebv"] >= gates["H_cirrus_ebv_max"]
        or rec["cirrus_edge_ratio"] > gates["H_cirrus_edge_ratio_max"]
    ):
        fails.append("cirrus")
    gr_avg = 0.5 * (rec["gr0_hsc"] + rec["gr0_decam"])
    lo_gr, hi_gr = gates["H_cirrus_gr0_range"]
    if not (lo_gr <= gr_avg <= hi_gr) or rec["dgr_h_d"] > gates["H_cirrus_dgr_max"]:
        fails.append("stellar_color")
    if rec["min_ext_core_ratio"] < gates["H_proj_companion_ext_core_ratio_min"]:
        fails.append("proj_companion_halo")
    return len(fails) == 0, fails


def main() -> int:
    controls = json.loads(CONTROLS_JSON.read_text(encoding="utf-8"))
    gates = controls["frozen_5model_gates"]
    prior28 = controls["search_scope"]["prior_skydex_tidal_coords"]
    assert len(prior28) == 28, f"Expected 28 prior Skydex coordinates, got {len(prior28)}"

    with CATALOG_CSV.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 7, f"Expected 7 Gold S0 systems, got {len(rows)}"

    # 1. Verify every column and frozen 5-model gate for all 7 Gold S0 discoveries
    min_d28_all = 999.0
    for row in rows:
        gid = row["id"]
        ra = float(row["ra_deg"])
        dec = float(row["dec_deg"])
        z = float(row["z"])
        dl_rep = float(row["d_L_mpc"])
        kpc_rep = float(row["kpc_per_arcsec"])

        dl_calc, kpc_calc = cosmo_distances(z)
        assert abs(dl_calc - dl_rep) < 0.25, f"{gid}: d_L mismatch {dl_calc:.2f} vs {dl_rep}"
        assert abs(kpc_calc - kpc_rep) < 0.002, f"{gid}: kpc/arcsec mismatch {kpc_calc:.4f} vs {kpc_rep}"

        # Sky disjointness from all 28 prior extragalactic-tidal-features coordinates
        d28 = min(angsep_deg(ra, dec, p["ra"], p["dec"]) for p in prior28)
        d28_rep = float(row["min_sep_prior28_deg"])
        assert abs(d28 - d28_rep) <= 0.02, f"{gid}: d28 mismatch {d28:.3f} vs {d28_rep}"
        assert d28 >= 2.0, f"{gid}: violates >= 2.0 deg disjointness ({d28:.2f} deg)"
        min_d28_all = min(min_d28_all, d28)

        # Shell radius, debris mass fraction, v_circ, and Hernquist-Quinn dynamical clock
        r_arc = float(row["R_shell_arcsec"])
        r_kpc = float(row["R_shell_kpc"])
        assert abs(r_arc * kpc_calc - r_kpc) <= 0.15, f"{gid}: R_shell_kpc mismatch"

        log_mh = float(row["log_Mstar_host"])
        log_md = float(row["log_Mstar_debris"])
        f_deb_rep = float(row["f_debris_pct"])
        f_deb_calc = 100.0 * (10.0 ** (log_md - log_mh))
        assert abs(f_deb_calc - f_deb_rep) <= 0.06, f"{gid}: f_debris mismatch {f_deb_calc:.3f} vs {f_deb_rep}"

        vc_rep = float(row["v_circ_kms"])
        vc_calc = max(120.0, min(380.0, 220.0 * ((10.0 ** (log_mh - 11.0)) ** 0.25)))
        assert abs(vc_calc - vc_rep) <= 2.0, f"{gid}: v_circ mismatch {vc_calc:.1f} vs {vc_rep}"

        r2_str = row["R_shell2_kpc"].strip()
        r2_kpc = float(r2_str) if r2_str else None
        t_rep = float(row["t_merger_gyr"])
        clock_rep = row["clock_type"]
        t_half = math.sqrt(2.0 * math.pi) * r_kpc * KPC_PER_KMS_TO_GYR / vc_calc
        if r2_kpc is not None and abs(r_kpc - r2_kpc) > 1.5:
            r_hi, r_lo = max(r_kpc, r2_kpc), min(r_kpc, r2_kpc)
            t_calc = min(6.0, math.sqrt(2.0 * math.pi) * (r_hi * r_lo) / max(r_hi - r_lo, 1.5) * KPC_PER_KMS_TO_GYR / vc_calc)
            assert clock_rep == "multi-shell_HQ87", f"{gid}: expected multi-shell_HQ87"
        else:
            t_calc = 1.5 * t_half
            assert clock_rep == "single-feature_orbital", f"{gid}: expected single-feature_orbital"
        assert abs(t_calc - t_rep) <= 0.03, f"{gid}: t_merger mismatch {t_calc:.3f} vs {t_rep}"

        # Photometric consistency
        mu_gh, mu_rh = float(row["mu_g0_hsc"]), float(row["mu_r0_hsc"])
        mu_gd, mu_rd = float(row["mu_g0_decam"]), float(row["mu_r0_decam"])
        gr_h, gr_d = float(row["gr0_hsc"]), float(row["gr0_decam"])
        assert abs((mu_gh - mu_rh) - gr_h) <= 0.02, f"{gid}: HSC (g-r)0 mismatch"
        assert abs((mu_gd - mu_rd) - gr_d) <= 0.02, f"{gid}: DECam (g-r)0 mismatch"
        assert abs(abs(mu_rh - mu_rd) - float(row["dmu_r_h_d"])) <= 0.02, f"{gid}: dmu_r mismatch"
        assert abs(abs(gr_h - gr_d) - float(row["dgr_h_d"])) <= 0.02, f"{gid}: dgr mismatch"

        # Frozen 5-model gate check
        num_rec = {
            "ok": True,
            "heldout_snr_h2d": float(row["heldout_snr_h2d"]),
            "heldout_snr_d2h": float(row["heldout_snr_d2h"]),
            "r_dual_roi": float(row["r_dual_roi"]),
            "r_dual_odd": float(row["r_dual_odd"]),
            "dmu_r_h_d": float(row["dmu_r_h_d"]),
            "dbic_smooth_hsc": float(row["dbic_smooth_hsc"]),
            "dbic_smooth_decam": float(row["dbic_smooth_decam"]),
            "dbic_psf_hsc": float(row["dbic_psf_hsc"]),
            "dbic_psf_decam": float(row["dbic_psf_decam"]),
            "r_psf_hsc": float(row["r_psf_hsc"]),
            "r_psf_decam": float(row["r_psf_decam"]),
            "r_psf_star": float(row["r_psf_star"]),
            "ebv": float(row["ebv"]),
            "i100_mjysr": float(row["i100_mjysr"]),
            "cirrus_edge_ratio": float(row["cirrus_edge_ratio"]),
            "gr0_hsc": gr_h,
            "gr0_decam": gr_d,
            "dgr_h_d": float(row["dgr_h_d"]),
            "min_ext_core_ratio": float(row["min_ext_core_ratio"]),
        }
        ok, fails = passes_frozen_gate(num_rec, gates)
        assert ok, f"{gid} failed frozen 5-model gates: {fails}"

    # 2. Independently re-verify all 25 real-positive + real-impostor benchmark entries
    pos_pass, pos_tot, imp_rej, imp_tot = 0, 0, 0, 0
    for b in controls["benchmark_entries"]:
        ok, fails = passes_frozen_gate(b, gates)
        assert ok == b["passed_frozen_gate"], f"Benchmark {b['name']} gate mismatch"
        if b["bench_group"] == "POSITIVE":
            pos_tot += 1
            if ok:
                pos_pass += 1
        else:
            imp_tot += 1
            if not ok:
                imp_rej += 1

    bsum = controls["benchmark_summary"]
    assert (pos_pass, pos_tot) == (bsum["positives_passed"], bsum["positives_tested"])
    assert (imp_rej, imp_tot) == (bsum["impostors_rejected"], bsum["impostors_tested"])
    assert imp_rej == 14 and imp_tot == 15

    # 3. Verify screening funnel accounting
    f = controls["screening_funnel"]
    assert f["automated_5model_survivors"] == (
        f["promoted_gold_discoveries"]
        + f["excluded_prior_art_mergers"]
        + f["excluded_ring_lens_buta17"]
        + f["excluded_visual_edgeon_or_companion"]
    )
    assert len(controls["excluded_survivors"]) == 14

    print("OK: Verified all 7 Gold S0 tidal shell/plume systems (catalog.csv)")
    print(f"    Sky disjointness vs 28 prior Skydex tidal coords: min = {min_d28_all:.2f} deg (>= 2.00 deg)")
    print(f"    Frozen 5-model benchmark: {pos_pass}/{pos_tot} positives passed, {imp_rej}/{imp_tot} ({100*imp_rej/imp_tot:.1f}%) real impostors rejected")
    print(f"    Screening funnel: {f['screened_brightest_s0']} scanned -> {f['dual_hsc_decam_covered']} dual -> {f['automated_5model_survivors']} survivors -> {f['promoted_gold_discoveries']} Gold (+14 documented exclusions)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
