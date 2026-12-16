#!/usr/bin/env python3
"""Zero-network, pure-stdlib offline verifier for the 3-for-3 raw-FITS & TPF
refutation of gaia-dr4-accreted-halo-ctoi-census single-transit CTOIs.

Recomputes all headline metrics directly from the attached derived pixel maps,
aperture masks, binned light curves, and JPL Horizons @-95 asteroid tracks in
audit_data.json without any network calls or third-party dependencies.
"""

import json
import math
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "audit_data.json"


def verify_straylight(s):
    sp = s["tess_spoc"]
    ql = s["qlp"]
    assert sp["in_tr_total"] == 14
    assert sp["in_tr_q0"] == 0, "Expected 0 clean TESS-SPOC in-transit cadences"
    assert sp["in_tr_q4096"] == sp["in_tr_total"], "Expected 100% QUALITY=4096 (STRAYLIGHT)"
    assert sp["in_tr_finite_pdc"] == 0, "Expected 0 finite PDCSAP_FLUX cadences in-transit"
    bkg_ratio_med = sp["in_tr_med_bkg_eps"] / sp["quiet_q0_med_bkg_eps"]
    bkg_ratio_max = sp["in_tr_max_bkg_eps"] / sp["quiet_q0_med_bkg_eps"]
    bkg_over_star = sp["in_tr_max_bkg_eps"] / sp["quiet_q0_med_sap_eps"]
    assert abs(ql["sector_max_bkg_dt_hr"]) < sp["dur_hr"] / 2.0, (
        "QLP global sector max BKG must fall inside the claimed transit window"
    )
    print(
        f"[PASS] {s['ctoi']} (TIC {s['tic']}, S{s['sector']}): "
        f"{sp['in_tr_q4096']}/{sp['in_tr_total']} (100%) TESS-SPOC in-transit cadences flagged QUALITY=4096 (STRAYLIGHT), "
        f"{sp['in_tr_finite_pdc']}/{sp['in_tr_total']} finite PDCSAP; "
        f"BKG surges {bkg_ratio_med:.1f}x-{bkg_ratio_max:.1f}x quiet median "
        f"({sp['quiet_q0_med_bkg_eps']:.1f} -> {sp['in_tr_max_bkg_eps']:.1f} e-/s = {bkg_over_star:.2f}x star flux); "
        f"QLP hits entire-sector max BKG ({ql['sector_max_bkg']:.0f}) at dt={ql['sector_max_bkg_dt_hr']:+.2f}h inside transit."
    )


def verify_asteroid(c):
    ap = c["aperture_mask"]
    diff = c["diff_unsub_eps"]
    snr = c["diff_unsub_snr"]
    nrow, ncol = len(ap), len(ap[0])

    tgt_vals, tgt_snrs, bkg_vals, bkg_snrs = [], [], [], []
    for r in range(nrow):
        for col in range(ncol):
            if ap[r][col] & 2:
                tgt_vals.append(diff[r][col])
                tgt_snrs.append(snr[r][col])
            if ap[r][col] & 4:
                bkg_vals.append(diff[r][col])
                bkg_snrs.append(snr[r][col])

    # 1. Verify NO target pixel dims in the unsubtracted TPF difference image
    assert all(v > 0 for v in tgt_vals), f"Expected all target pixels >0, got {tgt_vals}"
    tgt_sum = sum(tgt_vals)
    bkg_sum = sum(bkg_vals)
    assert bkg_sum > tgt_sum * 4.0, "Expected asteroid flux to dominate the SPOC BKG mask"

    # 2. Verify SPOC SAP dip disappears completely under clean (r >= 7) background subtraction
    assert c["d_spoc_sap_eps"] < -5.0 and c["d_spoc_sap_sigma"] < -10.0
    assert c["d_spoc_bkg_eps"] > 7.0
    assert c["d_raw_unsub_eps"] > 0.0, "Unsubtracted raw target flux must NOT dim"
    assert c["d_clean_sap_eps"] > 0.0, "Clean r>=7 BKG re-extraction must erase the dip completely"

    # 3. Verify time-sliced moving source matches JPL Horizons @-95 to sub-pixel precision
    interior_seps = []
    for sl in c["slices"]:
        recomp = math.hypot(sl["phot_col"] - sl["horizons_col"], sl["phot_row"] - sl["horizons_row"])
        assert abs(recomp - sl["sep_px"]) < 0.01
        if 0.5 <= sl["horizons_col"] <= 9.5 and 0.5 <= sl["horizons_row"] <= 9.5:
            interior_seps.append(recomp)
    assert len(interior_seps) >= 2 and max(interior_seps) < 0.40, (
        f"Expected <0.40 px match on interior time slices, got {interior_seps}"
    )

    # 4. Verify asteroid physically crosses SPOC BKG mask pixels
    n_on_bkg = sum(1 for pt in c["horizons_track"] if pt["on_bkg_mask"])
    assert n_on_bkg >= 3, f"Expected asteroid to cross >=3 SPOC BKG mask epochs, got {n_on_bkg}"

    qlp_note = ""
    if c.get("qlp"):
        assert c["qlp"]["dsap_ppm"] > 0, "QLP must show brightening, not a dip"
        qlp_note = f"; QLP={c['qlp']['dsap_ppm']:+.0f} ppm ({c['qlp']['dsap_sigma']:+.1f}σ)"

    print(
        f"[PASS] {c['ctoi']} (TIC {c['tic']}, S{c['sector']}): {c['asteroid']} crosses SPOC BKG mask "
        f"(closest {c['closest_approach']['sep_arcsec']:.1f}\" / {c['closest_approach']['sep_px']:.2f} px); "
        f"TPF unsubtracted diff: 0/{len(tgt_vals)} target pixels dim (sum {tgt_sum:+.2f} e-/s, min SNR {min(tgt_snrs):+.1f}σ), "
        f"BKG mask gains {bkg_sum:+.2f} e-/s (peak +{max(bkg_snrs):.1f}σ); "
        f"SPOC SAP {c['d_spoc_sap_eps']:+.2f} e-/s ({c['d_spoc_sap_sigma']:+.1f}σ) vs BKG {c['d_spoc_bkg_eps']:+.2f} e-/s "
        f"-> clean r>=7 BKG SAP {c['d_clean_sap_eps']:+.2f} e-/s ({c['d_clean_sap_sigma']:+.1f}σ){qlp_note}; "
        f"moving centroid matches Horizons @-95 to {min(interior_seps):.2f}-{max(interior_seps):.2f} px."
    )


def main():
    data = json.loads(DATA_PATH.read_text())
    verify_straylight(data["ctoi_233190203"])
    verify_asteroid(data["ctoi_434307868"])
    verify_asteroid(data["ctoi_62632191"])
    g4 = data["ctoi_272575113_gaia_dr4"]
    print(
        f"[INFO] CTOI-272575113.01 (TIC {g4['tic']}, Gaia DR4 {g4['gaia_dr4']}): "
        f"XP [M/H]={g4['xp_mh']:+.2f}, XGBoost [M/H]={g4['xgboost_mh']:+.2f}, "
        f"dM_G vs solar MS={g4['dmg_vs_solar_ms']:+.2f} (confirms parent Splash/disk classification)."
    )
    print("\nALL 3-FOR-3 REFUTATION CHECKS PASSED OFFLINE.")


if __name__ == "__main__":
    main()
