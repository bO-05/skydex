#!/usr/bin/env python3
"""Offline verifier for ELG-57 follow-up: ZTF barycentric timing correction (Delta chi2 = -282.8)."""
import json, math
from pathlib import Path
import numpy as np

b = json.loads((Path(__file__).parent / "elg57_ztf_bary.json").read_text())
P = b["tess_ephemeris"]["period_d"]
T0 = b["tess_ephemeris"]["t0_max_bjd_tdb"]

def fit_h1(t, m, e):
    ph = 2.0 * np.pi * (t - T0) / P
    X = np.column_stack([np.ones_like(ph), np.cos(ph), np.sin(ph)])
    w = 1.0 / (e ** 2)
    sw = np.sqrt(w)
    beta = np.linalg.lstsq(X * sw[:, None], m * sw, rcond=None)[0]
    c2 = float(np.sum(w * (m - X @ beta) ** 2))
    ptp = 2.0 * float(math.hypot(beta[1], beta[2]))
    phi_max = (math.atan2(-beta[2], -beta[1]) / (2.0 * math.pi)) % 1.0
    return c2, ptp, phi_max

print("ELG-57 (WDJ205249.27-032419.53) ZTF BARYCENTRIC TIMING VERIFICATION")
tot_dc2 = 0.0
for fc in ("zg", "zr", "zi"):
    zd = b["ztf_bands"][fc]
    mjd = np.array(zd["mjd"], float)
    bjd = np.array(zd["bjd_tdb"], float)
    mag = np.array(zd["mag"], float)
    err = np.array(zd["err"], float)
    c2_g, ptp_g, pm_g = fit_h1(mjd + 2400000.5, mag, err)
    c2_b, ptp_b, pm_b = fit_h1(bjd, mag, err)
    dc2 = c2_b - c2_g
    tot_dc2 += dc2
    print(f"  {fc} (N={len(mjd)}): chi2 {c2_g:.1f} -> {c2_b:.1f} (dchi2={dc2:+.1f}) | ptp {ptp_g:.4f} -> {ptp_b:.4f} mag | phi_max {pm_g:.4f} -> {pm_b:.4f}")
    assert dc2 < -10.0 and (pm_b < 0.02 or pm_b > 0.98)
print(f"  TOTAL Delta chi2 = {tot_dc2:+.2f}")
assert tot_dc2 < -270.0
print("ALL CHECKS PASSED")
