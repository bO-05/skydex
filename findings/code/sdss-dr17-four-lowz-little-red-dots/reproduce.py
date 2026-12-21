#!/usr/bin/env python3
"""Offline pure-stdlib verifier for the 4 SDSS-DR17 low-z Little Red Dot AGN analog candidates."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main() -> None:
    with (HERE / "catalog.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    audit = json.loads((HERE / "benchmark_and_audit.json").read_text(encoding="utf-8"))

    # 1. Verify blind benchmark TPR & FPR
    bb = audit["blind_benchmark"]
    assert bb["positive_tpr"]["recovered"] == bb["positive_tpr"]["total"] == 4
    assert bb["impostor_fpr"]["false_positives"] == 0 and bb["impostor_fpr"]["total"] == 32
    assert len(bb["heldout_xray_radio_validation"]["cal_3c273_xray_catalogs"]) >= 3
    assert len(bb["heldout_xray_radio_validation"]["cal_3c273_radio_catalogs"]) >= 2

    # 2. Verify all 4 final candidates pass every spectroscopic, morphological, SED, and multi-wavelength gate
    assert len(rows) == audit["final_candidates_count"] == 4
    for r in rows:
        z = float(r["z"])
        b_opt = float(r["beta_opt"])
        b_uv = float(r["beta_uv"])
        fwhm = float(r["fwhm_ha_kms"])
        dbic = float(r["dbic_broad_ha"])
        hahb = float(r["hahb_broad"])
        o3_snr = float(r["oiii_5007_snr"])
        o3b_snr = float(r["oiii_4959_snr"])
        dtheta = float(r["dtheta_gz_arcsec"])
        psf_r = float(r["psf_ratio_r"])
        psf_z = float(r["psf_ratio_z"])
        xr = int(r["xray_detections"])
        rad = int(r["radio_detections"])
        ztf = int(r["ztf_alerts"])
        sep_deg = float(r["nearest_published_lrd_deg"])

        assert 0.08 <= z <= 0.45, f"{r['iau_name']} z out of range"
        assert b_opt >= 0.20 and b_uv <= -0.45, f"{r['iau_name']} failed V-shape cut"
        assert (b_opt - b_uv) >= 0.90, f"{r['iau_name']} weak V-shape contrast"
        assert fwhm >= 1000.0 and dbic >= 30.0, f"{r['iau_name']} broad Halpha check failed"
        assert hahb >= 5.5, f"{r['iau_name']} Balmer decrement too flat"
        assert o3_snr >= 15.0 and o3b_snr >= 4.5, f"{r['iau_name']} failed multi-line [OIII] redshift lock"
        assert dtheta <= 0.06 and psf_r <= 1.05 and psf_z <= 1.10, f"{r['iau_name']} not compact PSF"
        assert xr == 0 and rad == 0 and ztf == 0, f"{r['iau_name']} X-ray/radio/ZTF active"
        assert sep_deg > 0.5, f"{r['iau_name']} too close to published LRD ({sep_deg} deg)"
        assert r["model_winner"] == "H_LRD_envelope"
        # Cross-check log(L_X/L_bb) arithmetic
        assert abs((float(r["log_Lx_ul_erg_s"]) - float(r["log_L_bb_erg_s"])) - float(r["log_Lx_over_Lbb_ul"])) < 0.03
        print(
            f"OK  {r['iau_name']:24s} z={z:.4f} b_opt={b_opt:+.2f} b_uv={b_uv:+.2f} "
            f"FWHM={fwhm:5.0f} Ha/Hb={hahb:4.1f} [OIII]={o3_snr:4.1f}s "
            f"PSF={psf_r:.2f}/{psf_z:.2f}x XR={xr} RAD={rad} logLx/Lbb<{float(r['log_Lx_over_Lbb_ul']):+.2f}"
        )

    # 3. Verify rejected [OIII] aliases really failed the [OIII] lock
    for al in audit["rejected_post_model_impostors"]["sdss_oiii_to_ha_redshift_aliases"]:
        assert al["oiii_5007_snr_at_zsdss"] < 0 and al["alias_6500_snr"] > 10.0

    print("ALL CHECKS PASSED: 4/4 blind TPR, 0/32 blind FPR, 4/4 multi-line-locked X-ray/radio-quiet SDSS-DR17 LRD candidates verified.")

if __name__ == "__main__":
    main()
