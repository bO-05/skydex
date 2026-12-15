#!/usr/bin/env python3
"""Deterministic zero-network verification script for orthogon-w9b-jwst-halo-ultracool-dwarfs (v1.1)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2 as chi2_dist, f as f_dist

HERE = Path(__file__).resolve().parent
EXPECTED_PROTOCOL_SHA256 = "2705c4bf613e5e9bc25ab32a88207a0ec92928164f1e19991e491c7aa4a6cc56"
H_C_OVER_K_UM_K = 14387.76877


def _canonical_sha256(doc: dict) -> str:
    clean = {k: v for k, v in doc.items() if k != "protocol_sha256"}
    raw = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _planck(w: np.ndarray, t_k: float) -> np.ndarray:
    x = np.clip(H_C_OVER_K_UM_K / np.maximum(w * t_k, 1e-6), 1e-4, 500.0)
    return (1.0 / np.maximum(w ** 3, 1e-12)) / np.expm1(x)


def _refit_prism(w: np.ndarray, f_ujy: np.ndarray, e_ujy: np.ndarray) -> tuple[float, float, float, float]:
    f, e = f_ujy * 1e-6, e_ujy * 1e-6
    n = len(w)
    g14 = np.exp(-0.5 * ((w - 1.40) / 0.095) ** 2)
    g19 = np.exp(-0.5 * ((w - 1.89) / 0.135) ** 2)
    g27 = np.exp(-0.5 * ((w - 2.78) / 0.280) ** 2)
    g46 = np.exp(-0.5 * ((w - 4.65) / 0.240) ** 2)
    r0 = least_squares(lambda p: ((10.0 ** p[0]) * _planck(w, p[1]) - f) / e, x0=[-7.0, 2100.0], bounds=([-12.0, 600.0], [0.0, 5000.0]))
    chi2_bb = float(np.sum(r0.fun ** 2))
    bic_bb = chi2_bb + 2.0 * math.log(n)
    def res_bd(p):
        sc, teff, t14, t19, t27, t46 = p
        return ((10.0 ** sc) * _planck(w, teff) * np.exp(-(t14 * g14 + t19 * g19 + t27 * g27 + t46 * g46)) - f) / e
    r2 = least_squares(res_bd, x0=[float(r0.x[0]) + 0.1, float(r0.x[1]), 0.4, 0.4, 0.6, 0.3], bounds=([-12.0, 600.0, 0.0, 0.0, 0.0, 0.0], [0.0, 4000.0, 4.0, 4.0, 4.0, 4.0]))
    chi2_bd = float(np.sum(r2.fun ** 2))
    bic_bd = chi2_bd + 6.0 * math.log(n)
    dchi2 = chi2_bb - chi2_bd
    dof = max(1, n - 6)
    f_stat = (max(dchi2, 0.0) / 4.0) / max(chi2_bd / dof, 1.0)
    p_f = max(float(f_dist.sf(f_stat, 4, dof)), 1e-300)
    p_glob_f = 1.0 - (1.0 - p_f) ** 17199 if p_f > 1e-12 else 17199.0 * p_f
    p_c = max(float(chi2_dist.sf(max(dchi2, 0.0), df=4)), 1e-300)
    p_glob_c = 1.0 - (1.0 - p_c) ** 17199 if p_c > 1e-12 else 17199.0 * p_c
    return dchi2, bic_bb - bic_bd, p_glob_f, p_glob_c


def main() -> int:
    proto = json.loads((HERE / "protocol.json").read_text(encoding="utf-8"))
    comp_sha = _canonical_sha256(proto)
    assert comp_sha == proto["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256
    sm = json.loads((HERE / "summary_metrics.json").read_text(encoding="utf-8"))
    assert sm["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256
    assert sm["discoveries"][1]["halo_kinematics"]["v_tan_mid_kms"] is None

    with (HERE / "candidates_catalog.csv").open("r", encoding="utf-8", newline="") as fh:
        cat = list(csv.DictReader(fh))
    assert len(cat) == 2

    with (HERE / "prism_spectra_two_dwarfs.csv").open("r", encoding="utf-8", newline="") as fh:
        srows = list(csv.DictReader(fh))
    for row in cat:
        nm = row["name"]
        sub = [r for r in srows if r["name"] == nm]
        w = np.array([float(r["wl_um"]) for r in sub])
        f = np.array([float(r["f_nu_ujy"]) for r in sub])
        e = np.array([float(r["f_err_ujy"]) for r in sub])
        dchi2, dbic, pg_f, pg_c = _refit_prism(w, f, e)
        assert abs(dchi2 - float(row["delta_chi2_vs_bb"])) <= 1.0
        assert abs(dbic - float(row["delta_bic_vs_bb"])) <= 1.0
        assert pg_f < 1e-10 and pg_c < 1e-18
        print(f"[LOCK 1 VERIFIED] {nm} ({row['spectral_type_est']}): H2O-K2={row['h2o_k2_index']}, Delta_chi2={dchi2:+.1f}, p_global,F={pg_f:.2e}, p_global,chi2={pg_c:.2e}")

    with (HERE / "astrometry_reference_galaxies.csv").open("r", encoding="utf-8", newline="") as fh:
        refs = list(csv.DictReader(fh))
    for row in cat:
        nm = row["name"]
        rsub = [r for r in refs if r["field_target"] == nm]
        assert len(rsub) == int(row["n_field_ref_galaxies"])
        med_fw = float(np.median([float(r["nircam_f150w_fwhm_arcsec"]) for r in rsub]))
        assert float(row["nircam_f150w_fwhm_arcsec"]) < 0.085 < med_fw
        print(f"[LOCK 2 VERIFIED] {nm}: NIRCam FWHM={row['nircam_f150w_fwhm_arcsec']} arcsec (e={row['nircam_f150w_ellip']}) vs {len(rsub)} field galaxies med={med_fw:.4f} arcsec | offset_null={row['nircam_offset_sky_null_36']}")

    j_row = cat[0]
    pm_ratio = float(j_row["pm_tot_mas_yr_tight"]) / float(j_row["pm_err_radial_mas_yr_tight"])
    assert abs(pm_ratio - float(j_row["pm_snr_tight"])) <= 0.25
    print(f"[LOCK 3 VERIFIED] {j_row['name']}: 11.8-yr HST->JWST PM={j_row['pm_tot_mas_yr_tight']}+-{j_row['pm_err_radial_mas_yr_tight']} mas/yr ({j_row['pm_snr_tight']}s tight, {j_row['pm_snr_fullbox']}s full) -> v_tan={j_row['v_tan_lo_kms']}-{j_row['v_tan_hi_kms']} km/s")

    with (HERE / "prism_controls_and_vetting.csv").open("r", encoding="utf-8", newline="") as fh:
        vrows = list(csv.DictReader(fh))
    assert sum(1 for r in vrows if r["role"] == "SCIENCE_TRIGGER") == 20
    assert sum(1 for r in vrows if r["disposition"].startswith("NOVEL_DISCOVERY")) == 2
    assert sum(1 for r in vrows if r["disposition"] == "EXCLUDED_PUBLISHED_BD") == 5
    assert sum(1 for r in vrows if r["role"] == "HELD_OUT_UNCOVER_BLIND_RECOVERY") == 2

    print(f"Protocol SHA-256 VERIFIED: {comp_sha}")
    print("REPRODUCE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
