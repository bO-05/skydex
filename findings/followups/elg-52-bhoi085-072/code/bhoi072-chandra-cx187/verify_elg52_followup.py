#!/usr/bin/env python3
"""Offline verifier for ELG-52 follow-up: Gaia-BHOI-072 Chandra CSC 2.0 hard X-ray & raw DR4 orbit."""
import json, math
from pathlib import Path
import numpy as np

b = json.loads((Path(__file__).parent / "bhoi072_chandra_astro.json").read_text())
cx = b["chandra_csc2"]
d_cm = b["d_kpc"] * 1e3 * 3.08567758e18
area = 4.0 * math.pi * d_cm ** 2
lx_b = cx["flux_b_cgs"] * area
lx_avg = cx["flux_avg_b_cgs"] * area
lx_h = cx["flux_h_cgs"] * area
hard_frac = cx["flux_h_cgs"] / cx["flux_b_cgs"]

# Refit 56 raw Gaia DR4 EpochAstrometryGoldenSample transits (5-param vs 9-param P=1466.4 d)
tr = b["epoch_astrometry_transits"]
t = np.array([r["t_tcb_d"] for r in tr], float)
psi = np.radians([r["psi_deg"] for r in tr])
pf = np.array([r["pf_al"] for r in tr], float)
w_al = np.array([r["w_al_mas"] for r in tr], float)
err = np.array([r["err_mas"] for r in tr], float)
dt_yr = (t - 2739.375) / 365.25
sp, cp = np.sin(psi), np.cos(psi)
wt = 1.0 / (err ** 2)
X5 = np.column_stack([sp, cp, dt_yr*sp, dt_yr*cp, pf])
b5 = np.linalg.lstsq((X5 * wt[:, None]).T @ X5, (X5 * wt[:, None]).T @ w_al, rcond=None)[0]
c2_5 = float(np.sum(wt * (w_al - X5 @ b5)**2))

P = b["gaia_dr4_orbit"]["period_d"]
ph = 2.0 * np.pi * (t - 2739.375) / P
X9 = np.column_stack([X5, np.cos(ph)*sp, np.sin(ph)*sp, np.cos(ph)*cp, np.sin(ph)*cp])
b9 = np.linalg.lstsq((X9 * wt[:, None]).T @ X9, (X9 * wt[:, None]).T @ w_al, rcond=None)[0]
c2_9 = float(np.sum(wt * (w_al - X9 @ b9)**2))
sv = np.linalg.svd(np.column_stack([[b9[5], b9[7]], [b9[6], b9[8]]]), compute_uv=False)
i_deg = math.degrees(math.acos(min(1.0, sv[1] / sv[0])))

print("ELG-52 (Gaia-BHOI-072 = IRAS 17339-2821 / CX187) OFFLINE VERIFICATION")
print(f"  Chandra 2CXO J173707.2-282323 offset = {cx['offset_arcsec']:.2f}\" (95% ellipse {cx['err_r0_arcsec']}x{cx['err_r1_arcsec']}\", Wevers+16 L={cx['wevers2016_L']})")
print(f"  CSC 2.0 hard fraction (2-7 / 0.5-7 keV) = {100*hard_frac:.1f}% (Flux_s = {cx['flux_s_cgs']:.1f}, HR_hs = {cx['hr_hs']:+.3f})")
print(f"  Observed L_X (d={b['d_kpc']} kpc): L_X,b = {lx_b:.2e} erg/s | L_X,avg = {lx_avg:.2e} erg/s | L_X,2-7 = {lx_h:.2e} erg/s")
print(f"  Raw DR4 transit refit (N={len(tr)} transits): 5-param chi2={c2_5:.1f} -> 9-param P=1466.4d chi2={c2_9:.1f} (dchi2={c2_5-c2_9:.1f}), a0={sv[0]:.3f} mas, i={i_deg:.1f} deg")
assert hard_frac > 0.70 and lx_b > 8e31 and (c2_5 - c2_9) > 5000.0
print("ALL CHECKS PASSED")
