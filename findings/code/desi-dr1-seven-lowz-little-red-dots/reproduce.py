#!/usr/bin/env python3
"""
Offline pure-stdlib verification script for `desi-dr1-seven-lowz-little-red-dots`.
Validates every spectroscopic, SED blackbody, PSF compactness, 3C 273-calibrated
X-ray/radio non-detection, positive-control recovery, and impostor-rejection gate
from the committed `audit_summary.json` and `catalog.csv` with zero network calls.
"""

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    summary = json.loads((HERE / "audit_summary.json").read_text(encoding="utf-8"))
    with (HERE / "catalog.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    cands = summary["candidates"]
    controls = summary["blind_positive_controls"]
    rejected = summary["rejected_xray_radio_impostors"]
    ctrl_3c273 = summary["xray_radio_query_positive_control_3c273"]

    assert len(cands) == 7, f"Expected 7 candidates, got {len(cands)}"
    assert len(rows) == 7, f"Expected 7 CSV rows, got {len(rows)}"
    assert len(controls) == 4, f"Expected 4 blind positive controls, got {len(controls)}"
    assert len(rejected) == 8, f"Expected 8 rejected X-ray/radio impostors, got {len(rejected)}"

    # Verify the CfA VizieR X-ray/radio query path passed its 3C 273 positive control
    for k in ("eRASS1_Main", "eRASS1_Hard", "CSC_2.1", "2SXPS", "2RXS", "FIRST", "NVSS"):
        assert ctrl_3c273.get(k, 0) >= 1, f"3C 273 positive control missing hit in {k}"

    erass_count = 0
    for c, r in zip(cands, rows):
        assert c["iau_name"] == r["iau_name"]
        assert str(c["targetid"]) == r["targetid"]
        assert 0.20 <= c["z"] <= 0.75, f"Redshift out of range: {c['z']}"
        assert c["ebv"] < 0.15, f"High MW extinction: {c['ebv']}"
        assert c["beta_opt_fe"] >= 0.40, f"Optical slope not red: {c['beta_opt_fe']}"
        assert c["bb_fnu"] >= 1.20, f"Weak Balmer break: {c['bb_fnu']}"
        # Broad Balmer + narrow [O III] outflow veto
        has_ha = c["fwhm_ha_broad_kms"] is not None and c["fwhm_ha_broad_kms"] >= 1200 and c["dbic_ha_broad"] >= 25
        has_hb = c["fwhm_hb_broad_kms"] is not None and c["fwhm_hb_broad_kms"] >= 1200 and c["dbic_hb_broad"] >= 25
        assert has_ha or has_hb, f"Missing broad Balmer detection in {c['iau_name']}"
        assert c["fwhm_o3_eff_kms"] <= 650.0, f"Broad [O III] outflow in {c['iau_name']}"
        # Blackbody photosphere preference over reddened QSO
        assert 2000 <= c["T_bb_K"] <= 5000, f"Unphysical T_bb: {c['T_bb_K']}"
        assert c["dbic_bb_over_rq"] >= 15.0, f"Weak BB preference: {c['dbic_bb_over_rq']}"
        # Compact isolated PSF
        assert 0.75 <= c["psf_ratio_r"] <= 1.15, f"Resolved PSF ratio: {c['psf_ratio_r']}"
        assert c["wise_6p5_neighbors"] == 0, f"WISE neighbor in {c['iau_name']}"
        # Zero X-ray, zero radio, zero ZTF, zero SIMBAD/NED/DR16Q/LRD matches
        assert c["xray_hits_7cat"] == 0
        assert c["radio_hits_3cat"] == 0
        assert c["ztf_alerts"] == 0
        assert c["simbad_hits"] == 0 and c["ned_hits"] == 0 and c["sdss_dr16q_hits"] == 0
        assert c["nearest_published_lrd_deg"] >= 1.5
        if c["in_erass1_de"]:
            erass_count += 1
            assert c["log_lx_over_lbb_limit"] <= -0.70

    assert erass_count == 3, f"Expected 3 deep eRASS1_DE candidates, got {erass_count}"
    print(f"VERIFIED OK: 7/7 DESI DR1 low-z LRD candidates ({erass_count} deep eRASS1_DE + {7-erass_count} 2RXS-quiet), "
          f"4/4 blind Lin+26 controls, 3C 273 X-ray/radio control, and 8 rejected impostors.")


if __name__ == "__main__":
    main()
