#!/usr/bin/env python3
"""Offline verifier for Gaia DR4 6833523216838630016 (TIC 99363286): raw Gaia DR4 RVs + RV-locked TESS BEER."""
import json, math
from pathlib import Path
import numpy as np

G_SI, M_SUN, C_KMS = 6.67430e-11, 1.98847e30, 299792.458
b = json.loads((Path(__file__).parent / "bundle.json").read_text())
sb1 = b["gaia_dr4_sb1"]
P = sb1["period_d"]
P_j = sb1["period_joint_rv_tess_d"]
K1 = sb1["K1_kms"]
fM = (P * 86400.0) * (K1 * 1e3) ** 3 / (2.0 * math.pi * G_SI * M_SUN)

# 1. Refit all 29 raw Gaia DR4 epoch RVs
rvs = b["gaia_dr4_epoch_rvs"]
t_rv = np.array([r["btjd"] for r in rvs], float)
rv = np.array([r["rv_kms"] for r in rvs], float)
rve = np.array([r["err_kms"] for r in rvs], float)
n_sb2 = sum(1 for r in rvs if r["sb2"])
w_rv = 1.0 / (rve ** 2)
ph_rv = 2.0 * np.pi * (t_rv - 3817.0) / P_j
X_rv = np.column_stack([np.ones_like(ph_rv), np.sin(ph_rv), np.cos(ph_rv)])
b_rv = np.linalg.lstsq((X_rv * w_rv[:, None]).T @ X_rv, (X_rv * w_rv[:, None]).T @ rv, rcond=None)[0]
K1_raw = math.hypot(b_rv[1], b_rv[2])
phi0 = math.atan2(b_rv[2], b_rv[1])
chi2_rv = float(np.sum(w_rv * (rv - X_rv @ b_rv) ** 2))

# 2. Lock TESS S92 QLP directly to raw Gaia DR4 RV phase (ZERO free phase!)
t = np.array(b["tess_s92_qlp_subsample_2000"]["btjd"], float)
y = np.array(b["tess_s92_qlp_subsample_2000"]["flux_ppm"], float)
ph_t = 2.0 * np.pi * (t - 3817.0) / P_j + phi0
X_t = np.column_stack([np.ones_like(ph_t), -np.sin(ph_t), -np.cos(ph_t), -np.cos(2*ph_t), np.cos(3*ph_t), np.sin(3*ph_t)])
beta = np.linalg.lstsq(X_t, y, rcond=None)[0]
rms = float(np.std(y - X_t @ beta))
err = np.sqrt(np.diag((rms ** 2) * np.linalg.inv(X_t.T @ X_t)))

# 3. Relativistic Doppler beaming prediction (TESS 786.5 nm, 6450 K)
h, c, kb = 6.62607e-34, 2.99792e8, 1.38065e-23
x = h * c / (0.7865e-6 * kb * 6450.0)
alpha_b = (x * math.exp(x) / (math.exp(x) - 1.0)) / 4.0
a_beam_pred = alpha_b * 4.0 * (K1 / C_KMS) * 1e6

# 4. Companion mass solver at M1 = 1.178 (Gaia FLAME) and 1.30 M_sun
def solve_m2(M1, inc_deg):
    si = math.sin(math.radians(inc_deg))
    lo, hi = 0.1, 20.0
    for _ in range(60):
        m = 0.5 * (lo + hi)
        if (m ** 3 * si ** 3) / ((M1 + m) ** 2) < fM:
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi)

ctrl_max = max(c["a2_ppm"] for c in b["sector92_controls"])
ecl_claimed = b["gaia_dr4_vari_eb_refuted"]["claimed_primary_ecl_depth_ppm"]

print("Gaia DR4 6833523216838630016 (TIC 99363286) OFFLINE VERIFICATION")
print(f"  Raw Gaia DR4 RVs (N={len(rvs)}, SB2={n_sb2}/{len(rvs)}): K1={K1_raw:.2f} km/s, gamma={b_rv[0]:.2f} km/s, chi2={chi2_rv:.1f}/{len(rvs)-3} dof")
print(f"  SB1 f(M) = {fM:.5f} M_sun | M2(M1=1.18, i=55 deg) = {solve_m2(1.178, 55):.3f} M_sun | M2(M1=1.30, i=55 deg) = {solve_m2(1.30, 55):.3f} M_sun")
print(f"  RV-locked TESS S92 (0 free phase, 2000-pt subsample):")
print(f"    Ellipsoidal (-cos 2phi): {beta[3]:+.1f} +/- {err[3]:.1f} ppm ({beta[3]/err[3]:+.1f} sig) [+ = physical ellip]")
print(f"    Beaming     (-sin phi):  {beta[1]:+.1f} +/- {err[1]:.1f} ppm ({beta[1]/err[1]:+.1f} sig) vs pred +{a_beam_pred:.1f} ppm [+ = physical beaming]")
print(f"  Controls (N={len(b['sector92_controls'])}): max A_2f = {ctrl_max:.1f} ppm | Refuted Gaia DR4 ECL dip = {ecl_claimed} ppm")
assert n_sb2 == 0 and K1_raw > 125.0 and fM > 0.30
assert beta[3] > 8500.0 and beta[1] > 1000.0 and ctrl_max < 1000.0
print("ALL CHECKS PASSED")
