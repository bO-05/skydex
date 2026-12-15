"""Independent test of the PM 1-23 period change with ASAS-3 V photometry (2000-2009), which was not
used in the timing analysis. Measures the photometric period in ASAS-3 alone and in two halves and
compares with what the quadratic ephemeris predicts for those years.

Usage: uv run python -I etv/scripts/e07_asas.py data/asas/065413-1045.6.txt <modern photometric period d> <epoch year of that period> <Pdot photometric (d/d)> <Pdot err>
"""
import sys
import numpy as np

fn, P0, Y0, PDOT, PDOT_E = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
t, m, e = [], [], []
for line in open(fn):
    if line.startswith("#") or not line.strip():
        continue
    p = line.split()
    if len(p) < 12 or p[11] not in ("A", "B"):
        continue
    mag, err = float(p[3]), float(p[8])          # MAG_2 aperture and its frame error
    if mag > 29 or err <= 0:
        continue
    t.append(float(p[0])); m.append(mag); e.append(max(err, 0.02))
t, m, e = np.array(t), np.array(m), np.array(e)
k = np.abs(m - np.median(m)) < 5 * 1.4826 * np.median(np.abs(m - np.median(m)))
t, m, e = t[k], m[k], e[k]
yr = 2000.0 + (t + 2450000 - 2451544.5) / 365.25
print(f"ASAS-3 grade A/B points: {len(t)}, {yr.min():.2f} to {yr.max():.2f}, median V = {np.median(m):.2f}, rms {np.std(m):.3f}, median error {np.median(e):.3f}")


def scan(t, m, e, f0, half=0.004, n=8001):
    w = 1 / e**2
    fs = f0 + np.linspace(-half, half, n); chi = np.empty(n); amp = np.empty(n)
    for i, f in enumerate(fs):
        A = np.c_[np.ones_like(t), np.cos(2*np.pi*f*t), np.sin(2*np.pi*f*t)]
        c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None)
        chi[i] = np.sum(w * (m - A @ c) ** 2); amp[i] = np.hypot(c[1], c[2])
    i = int(np.argmin(chi)); red = chi[i] / (len(t) - 3)
    ins = fs[chi <= chi[i] + red]
    chi_const = np.sum(w * (m - np.average(m, weights=w)) ** 2)
    return fs[i], (ins.max() - ins.min()) / 2, amp[i], chi_const, chi[i], fs, chi


f0 = 1 / P0
import json
out = dict(n=int(len(t)), year_min=float(yr.min()), year_max=float(yr.max()), modern_period=P0, modern_epoch=Y0, pdot=PDOT, parts={})
for lab, sel in (("all", np.ones(len(t), bool)), ("first half", yr < np.median(yr)), ("second half", yr >= np.median(yr))):
    fb, fe, amp, c0, c1, fs, chi = scan(t[sel], m[sel], e[sel], f0)
    ymid = float(np.mean(yr[sel]))
    Ppred = P0 + PDOT * (ymid - Y0) * 365.25
    Ppred_e = PDOT_E * abs(ymid - Y0) * 365.25
    Pb, Pe = 1 / fb, fe / fb**2
    # competing local minima (aliases) within the scan
    order = np.argsort(chi); alts = []
    for j in order:
        if all(abs(fs[j] - a) > 3e-4 for a in alts):
            alts.append(fs[j])
        if len(alts) >= 3:
            break
    out["parts"][lab] = dict(n=int(sel.sum()), epoch=ymid, period=float(Pb), period_err=float(Pe), semi_amp=float(amp), chi2_const=float(c0), chi2_sin=float(c1),
                             predicted=float(Ppred), predicted_err=float(Ppred_e), sigma_vs_constant=float((Pb - P0) / Pe), sigma_vs_predicted=float((Pb - Ppred) / np.hypot(Pe, Ppred_e)))
    print(f"{lab:11s} n={sel.sum():3d} mean epoch {ymid:.2f}: P = {Pb:.6f} +/- {Pe:.6f} d, semi-amp {amp:.3f} mag, chi2 {c0:.0f} -> {c1:.0f} | "
          f"predicted from the period change: {Ppred:.6f} +/- {Ppred_e:.6f} | constant-period value: {P0:.6f} | "
          f"measured minus constant = {(Pb - P0) / Pe:+.1f} sigma, minus predicted = {(Pb - Ppred) / np.hypot(Pe, Ppred_e):+.1f} sigma | other minima at P = {[round(1 / a, 6) for a in alts[1:]]}")

from pathlib import Path
Path(__file__).resolve().parents[1].joinpath("results/asas_pm1-23.json").write_text(json.dumps(out, indent=1))
