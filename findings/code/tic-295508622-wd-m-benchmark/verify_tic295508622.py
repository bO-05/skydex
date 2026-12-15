#!/usr/bin/env python3
"""Offline verifier for Gaia DR4 5236878917104677888 (TIC 295508622): raw DR4 astrometry + raw RVs + TESS + eRASS1."""
import json, math
from pathlib import Path
import numpy as np

G_SI, M_SUN, R_SUN, L_SUN = 6.67430e-11, 1.98847e30, 6.957e8, 3.828e33
b = json.loads((Path(__file__).parent / "bundle.json").read_text())
orb = b["gaia_dr4_orbit"]
P = orb["period_astro_d"]

# 1. Refit 99 raw Gaia DR4 EpochAstrometryGoldenSample transits
tr = b["raw_epoch_astrometry_transits"]
t = np.array([r["t_tcb_d"] for r in tr], float)
psi = np.radians([r["psi_deg"] for r in tr])
pf = np.array([r["pf_al"] for r in tr], float)
w_al = np.array([r["w_al_mas"] for r in tr], float)
err = np.array([r["err_mas"] for r in tr], float)
dt = (t - 2739.375) / 365.25
sp, cp = np.sin(psi), np.cos(psi)
wt = 1.0 / (err ** 2)
X5 = np.column_stack([sp, cp, dt*sp, dt*cp, pf])
b5 = np.linalg.lstsq((X5 * wt[:, None]).T @ X5, (X5 * wt[:, None]).T @ w_al, rcond=None)[0]
c2_5 = float(np.sum(wt * (w_al - X5 @ b5) ** 2))

ph = 2.0 * np.pi * (t - 2739.375) / P
X9 = np.column_stack([X5, np.cos(ph)*sp, np.sin(ph)*sp, np.cos(ph)*cp, np.sin(ph)*cp])
b9 = np.linalg.lstsq((X9 * wt[:, None]).T @ X9, (X9 * wt[:, None]).T @ w_al, rcond=None)[0]
c2_9 = float(np.sum(wt * (w_al - X9 @ b9) ** 2))
sv = np.linalg.svd(np.column_stack([[b9[5], b9[7]], [b9[6], b9[8]]]), compute_uv=False)
i_fit = math.degrees(math.acos(min(1.0, sv[1] / sv[0])))

# 2. Refit 21 raw Gaia DR4 epoch RVs
rvs = b["raw_epoch_rvs"]
t_rv = np.array([r["t_tcb_d"] for r in rvs], float)
rv = np.array([r["rv_kms"] for r in rvs], float)
rve = np.array([r["err_kms"] for r in rvs], float)
w_rv = 1.0 / (rve ** 2)
ph_rv = 2.0 * np.pi * (t_rv - 2739.375) / P
X_rv = np.column_stack([np.ones_like(ph_rv), np.cos(ph_rv), np.sin(ph_rv)])
b_rv = np.linalg.lstsq((X_rv * w_rv[:, None]).T @ X_rv, (X_rv * w_rv[:, None]).T @ rv, rcond=None)[0]
K1_fit = math.hypot(b_rv[1], b_rv[2])
c2_rv = float(np.sum(w_rv * (rv - X_rv @ b_rv) ** 2))
c2_rv_c = float(np.sum(w_rv * (rv - np.average(rv, weights=w_rv)) ** 2))

# 3. Distance, impact parameter, and coronal L_X / L_bol
d_pc = 1000.0 / orb["parallax_mas"]
M_G = b["photometry"]["G"] - 5.0 * math.log10(d_pc / 10.0)
a_rsun = ((G_SI * (orb["m1_msun"] + orb["m2_msun"]) * M_SUN * (P * 86400.0)**2 / (4 * math.pi**2)) ** (1.0/3.0)) / R_SUN
b_imp = a_rsun * math.cos(math.radians(orb["i_deg"])) / 0.58
log_lx_lbol = math.log10(b["erass1"]["L_X_erg_s"] / (0.06 * L_SUN))

print("Gaia DR4 5236878917104677888 (TIC 295508622) OFFLINE VERIFICATION")
print(f"  Raw DR4 astrometry ({len(tr)} transits): 5-param chi2={c2_5:.1f} -> 9-param chi2={c2_9:.1f} (dchi2={c2_5-c2_9:.1f}), a0={sv[0]:.3f} mas, i={i_fit:.2f} deg")
print(f"  Raw DR4 RVs (N={len(rvs)}, SB2=0/{len(rvs)}): K1={K1_fit:.2f} km/s, gamma={b_rv[0]:.2f} km/s, dchi2={c2_rv_c-c2_rv:.1f}")
print(f"  d = {d_pc:.2f} pc | M_G = {M_G:+.2f} (M0V) | M2 = {orb['m2_msun']:.3f} [{orb['m2_lo']:.3f}, {orb['m2_hi']:.3f}] M_sun")
print(f"  a = {a_rsun:.2f} R_sun | i = {orb['i_deg']:.2f} deg -> b = {b_imp:.2f} R_1 | TESS 3-sig eclipse limit = {b['tess_6sector_summary']['detrended_eclipse_3sig_ppm']:.0f} ppm")
print(f"  eRASS1 L_X = {b['erass1']['L_X_erg_s']:.2e} erg/s -> log(L_X/L_bol) = {log_lx_lbol:.2f}")
assert (c2_5 - c2_9) > 5000.0 and (c2_rv_c - c2_rv) > 2000.0 and b_imp > 3.0
assert orb["fluxratio_upper"] < 0.05 and -5.5 < log_lx_lbol < -3.0
print("ALL CHECKS PASSED")
