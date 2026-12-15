#!/usr/bin/env python3
"""Zero-network deterministic verifier for orthogon-w10b-jwst-halo-ultracool-dwarfs-ext."""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.stats import f as f_dist

HERE = Path(__file__).resolve().parent
EXPECTED_PROTOCOL_SHA256 = "d19cb3c9dc3b039cf2b7e78348a58ecf9d45cc698bbed0d6d4a9f6f84164a9ac"
H_C_OVER_K_UM_K = 14387.76877


def _canonical_sha256(doc: dict) -> str:
    clean = {k: v for k, v in doc.items() if k != "protocol_sha256"}
    raw = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _planck(w: np.ndarray, t_k: float) -> np.ndarray:
    x = np.clip(H_C_OVER_K_UM_K / np.maximum(w * t_k, 1e-6), 1e-4, 500.0)
    return (1.0 / np.maximum(w ** 3, 1e-12)) / np.expm1(x)


def _refit(w: np.ndarray, f_ujy: np.ndarray, e_ujy: np.ndarray) -> tuple[float, float]:
    f, e = f_ujy * 1e-6, e_ujy * 1e-6
    n = len(w)
    g14 = np.exp(-0.5 * ((w - 1.40) / 0.095) ** 2)
    g19 = np.exp(-0.5 * ((w - 1.89) / 0.135) ** 2)
    g27 = np.exp(-0.5 * ((w - 2.78) / 0.280) ** 2)
    g33 = np.exp(-0.5 * ((w - 3.32) / 0.260) ** 2)
    g46 = np.exp(-0.5 * ((w - 4.65) / 0.240) ** 2)
    r0 = least_squares(lambda p: ((10.0 ** p[0]) * _planck(w, p[1]) - f) / e, x0=[-7.0, 1800.0], bounds=([-12.0, 400.0], [0.0, 5000.0]))
    chi2_bb = float(np.sum(r0.fun ** 2))
    def res_bd(p):
        sc, teff, t14, t19, t27, t33, t46 = p
        return ((10.0 ** sc) * _planck(w, teff) * np.exp(-(t14 * g14 + t19 * g19 + t27 * g27 + t33 * g33 + t46 * g46)) - f) / e
    r2 = least_squares(res_bd, x0=[float(r0.x[0]) + 0.1, min(3500.0, float(r0.x[1])), 0.4, 0.4, 0.5, 0.5, 0.3], bounds=([-12.0, 400.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 4000.0, 5.0, 5.0, 5.0, 6.0, 5.0]))
    chi2_bd = float(np.sum(r2.fun ** 2))
    dchi2 = chi2_bb - chi2_bd
    dof = max(1, n - 7)
    f_stat = (max(dchi2, 0.0) / 5.0) / max(chi2_bd / dof, 1.0)
    p_f = max(float(f_dist.sf(f_stat, 5, dof)), 1e-300)
    p_glob_f = 1.0 - (1.0 - p_f) ** 18177 if p_f > 1e-12 else 18177.0 * p_f
    return dchi2, p_glob_f


def main() -> int:
    proto = json.loads((HERE / "protocol.json").read_text(encoding="utf-8"))
    comp_sha = _canonical_sha256(proto)
    assert comp_sha == proto["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256
    sm = json.loads((HERE / "summary_metrics.json").read_text(encoding="utf-8"))
    assert sm["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256

    with (HERE / "candidates_catalog.csv").open("r", encoding="utf-8", newline="") as fh:
        cat = list(csv.DictReader(fh))
    assert len(cat) == 6

    with (HERE / "prism_spectra_six_dwarfs.csv").open("r", encoding="utf-8", newline="") as fh:
        srows = list(csv.DictReader(fh))
    for row in cat:
        nm = row["name"]
        sub = [r for r in srows if r["name"] == nm]
        w = np.array([float(r["wl_um"]) for r in sub])
        f = np.array([float(r["f_nu_ujy"]) for r in sub])
        e = np.array([float(r["f_err_ujy"]) for r in sub])
        dchi2, pg_f = _refit(w, f, e)
        assert abs(dchi2 - float(row["delta_chi2_bb"])) <= 1.5, f"dchi2 mismatch on {nm}"
        assert pg_f < 1e-20, f"p_global,F too large on {nm}: {pg_f}"
        assert float(row["nircam_f150w_fwhm_arcsec"]) <= 0.080
        print(f"[TWO-LOCK VERIFIED] {nm:15s} ({row['spectral_type_est']:31s}): dChi2={dchi2:+7.1f}, p_F={pg_f:.1e}, NIRCam={row['nircam_f150w_fwhm_arcsec']} arcsec")

    with (HERE / "prism_controls_and_vetting.csv").open("r", encoding="utf-8", newline="") as fh:
        vrows = list(csv.DictReader(fh))
    assert sum(1 for r in vrows if r["role"] == "SCIENCE_TRIGGER") == 38
    assert sum(1 for r in vrows if r["disposition"] == "NOVEL_DISCOVERY_TWO_LOCK") == 6
    assert sum(1 for r in vrows if r["disposition"] == "EXCLUDED_BLIND_RECOVERY_PUBLISHED_BD") == 2

    print(f"Protocol SHA-256 VERIFIED: {comp_sha}")
    print("REPRODUCE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
