#!/usr/bin/env python3
"""Offline verification for desi-j132643-lowz-lrd-candidate."""
import json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
d = json.loads((HERE / "audit_summary.json").read_text(encoding="utf-8"))

assert d["simbad_ned_prior_matches"] == 0
assert d["xray_detections_10_catalogs"] == 0 and d["gal_l_deg"] >= 180.0
assert min(d["beta_opt_fe_masked_range"]) >= 1.0
assert min(d["balmer_break_range"]) >= 1.9
assert d["beta_uv_spec"] < 0.0
assert min(d["halpha_broad_fwhm_kms_range"]) >= 1000.0
assert min(d["balmer_abs_dchi2_range"]) >= 20.0
assert max(d["ls10_psf_ratio_range"]) <= 1.10 and d["gaia_dr4_ruwe"] < 1.2
assert min(d["neowise_w1_pvar_range"]) >= 0.50
assert d["positive_controls_deep"] == [3, 3]

print(f"PASS: {d['designation']} (z={d['z_spec']}, beta_opt={d['beta_opt_fe_masked_range']}, "
      f"BB={d['balmer_break_range']}, Balmer abs dchi2={d['balmer_abs_dchi2_range']}, "
      f"RUWE={d['gaia_dr4_ruwe']}, 0/10 X-ray)")
