"""Follow-up check: Gaia DR4 per-transit radial velocities of TYC 8656-1674-1 folded on the photometric ephemeris.
Fits gamma + A sin(2 pi phase) + B cos(2 pi phase) with the period and epoch fixed from the eclipses.
Usage: uv run --project ../pn-binaries python -I scripts/o10_rv.py
"""
import json
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
SID = 6060403265071464576
eph = json.loads((ROOT / "results/ephemeris_theia1934.json").read_text()); P, T0 = eph["period"], eph["T0_btjd"]
d = pd.read_csv(ROOT / "data/rvs" / f"{SID}.csv")
print("transits:", len(d), "| valid flag true:", int((d.rv_validity_flag == True).sum()), "| outlier_status counts:", d.outlier_status.value_counts().to_dict())  # noqa: E712
ok = (d.rv_validity_flag == True) & np.isfinite(d.radial_velocity) & np.isfinite(d.radial_velocity_error) & (d.radial_velocity_error > 0)  # noqa: E712
d = d[ok]
L_B = 1.550519768e-8
jd = d.obs_time_rv.to_numpy() + 2455197.5
t = jd - L_B * (jd - 2443144.5003725) - 2457000.0
v, e = d.radial_velocity.to_numpy(), d.radial_velocity_error.to_numpy()
ph = ((t - T0) / P) % 1.0
w = 1 / e**2

def fit(cols):
    A = np.c_[tuple(cols)]
    cov = np.linalg.inv((A * w[:, None]).T @ A); c = cov @ (A * w[:, None]).T @ v
    return c, cov, float(np.sum(w * (v - A @ c) ** 2))
one = np.ones_like(ph)
c0, _, chi0 = fit([one])
c1, cov1, chi1 = fit([one, np.sin(2 * np.pi * ph), np.cos(2 * np.pi * ph)])
K = float(np.hypot(c1[1], c1[2])); Ke = float(np.sqrt((cov1[1, 1] + cov1[2, 2]) / 2))
print(f"n = {len(v)}, RV range {v.min():.0f} to {v.max():.0f} km/s, median error {np.median(e):.1f} km/s")
print(f"constant: gamma = {c0[0]:.1f}, chi2 = {chi0:.1f} (dof {len(v) - 1})")
print(f"orbit at fixed ephemeris: gamma = {c1[0]:.1f} +/- {np.sqrt(cov1[0, 0]):.1f}, A(sin) = {c1[1]:.1f} +/- {np.sqrt(cov1[1, 1]):.1f}, B(cos) = {c1[2]:.1f} +/- {np.sqrt(cov1[2, 2]):.1f}, K = {K:.1f} +/- {Ke:.1f} km/s, chi2 = {chi1:.1f} (dof {len(v) - 3})")
# null: same fit at 2000 random periods between 2 and 30 d (does the true period stand out?)
rng = np.random.default_rng(1); better = 0
for Pr in rng.uniform(2, 30, 2000):
    pr = ((t - T0) / Pr) % 1.0
    A = np.c_[one, np.sin(2 * np.pi * pr), np.cos(2 * np.pi * pr)]
    c = np.linalg.lstsq(A * np.sqrt(w)[:, None], v * np.sqrt(w), rcond=None)[0]
    better += np.sum(w * (v - A @ c) ** 2) <= chi1
print(f"random periods fitting as well: {better} of 2000")
o = np.argsort(ph)
print("phase, rv, err:", [(round(float(a), 2), round(float(b)), round(float(c))) for a, b, c in zip(ph[o], v[o], e[o])])
json.dump(dict(n=int(len(v)), gamma=float(c1[0]), gamma_err=float(np.sqrt(cov1[0, 0])), A_sin=float(c1[1]), A_err=float(np.sqrt(cov1[1, 1])), B_cos=float(c1[2]), B_err=float(np.sqrt(cov1[2, 2])),
               K=K, K_err=Ke, chi2_const=chi0, chi2_orbit=chi1, random_periods_as_good=int(better), median_err=float(np.median(e)),
               phase=[float(x) for x in ph], rv=[float(x) for x in v], err=[float(x) for x in e]), open(ROOT / "results/rv_check.json", "w"), indent=1)
