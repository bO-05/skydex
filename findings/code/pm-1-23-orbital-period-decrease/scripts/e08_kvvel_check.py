"""Benchmark: compare our flat DS 1 (KV Vel) timing with the light-travel-time orbit of Qian et al. (2024, arXiv:2409.02480):
A = 0.0034 d, P3 = 29.55 yr, e = 0.67, omega = 247.1 deg. The time of periastron is not in the text I could read,
so every possible periastron date is tried: the model O-C is sampled at our epochs, the same offsets + linear + quadratic
model is fitted, and the model's quadratic term and leftover scatter are compared with what we measure.

Usage: uv run python -I etv/scripts/e08_kvvel_check.py
"""
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[2]
A, P3, ECC, OM = 0.0034 * 1440, 29.55, 0.67, np.deg2rad(247.1)
e = pd.read_csv(ROOT / "etv/results/timing_epochs.csv", dtype={"source_id": "int64"})
m = pd.read_csv(ROOT / "etv/results/oc_models.csv", dtype={"source_id": "int64"})
r = m[m.Name == "DS 1"].iloc[0]; P = r.period_d
x = e[(e.Name == "DS 1") & e.kept].sort_values("t_mid").reset_index(drop=True)
yr = 2019 + (x.t_mid.to_numpy() - 1484.5) / 365.25
y = x.oc_cycles.to_numpy() * P * 1440; s = x.err_cycles.to_numpy() * P * 1440 * r.err_scale
w = 1 / s**2
D = pd.get_dummies(x.survey).to_numpy(float); tau = yr - yr.mean()
A1 = np.hstack([D, tau[:, None], (tau**2)[:, None]])

def fit(v):
    cov = np.linalg.pinv((A1 * w[:, None]).T @ A1); c = cov @ (A1 * w[:, None]).T @ v
    return c[-1], np.sqrt(cov[-1, -1]), float(np.sum(w * (v - A1 @ c) ** 2))

c_obs, c_err, chi_obs = fit(y)
print(f"our data: {len(x)} epochs {yr.min():.1f}-{yr.max():.1f}; quadratic term {c_obs:+.4f} +/- {c_err:.4f} min/yr^2; chi2 after quadratic fit {chi_obs:.1f} (errors already scaled)")

def ltte(t, T):
    M = 2 * np.pi * ((t - T) / P3 % 1.0); E = M.copy()
    for _ in range(60):
        E = E - (E - ECC * np.sin(E) - M) / (1 - ECC * np.cos(E))
    return A * (np.sqrt(1 - ECC**2) * np.sin(E) * np.cos(OM) + (np.cos(E) - ECC) * np.sin(OM))   # Irwin form, constant dropped

res = []
for T in np.arange(2000.0, 2000.0 + P3, 0.05):
    v = ltte(yr, T); c_mod, _, chi_mod = fit(v)             # chi_mod: model structure a quadratic cannot absorb
    # chi2 of our data against (offsets + linear + this fixed LTTE curve)
    A0 = np.hstack([D, tau[:, None]]); yy = y - v
    cov = np.linalg.pinv((A0 * w[:, None]).T @ A0); c0 = cov @ (A0 * w[:, None]).T @ yy
    res.append((T, c_mod, float(np.sum(w * (yy - A0 @ c0) ** 2)), float(np.ptp(v))))
res = np.array(res)
A0 = np.hstack([D, tau[:, None]]); cov = np.linalg.pinv((A0 * w[:, None]).T @ A0); c0 = cov @ (A0 * w[:, None]).T @ y
chi_lin = float(np.sum(w * (y - A0 @ c0) ** 2)); dof = len(x) - np.linalg.matrix_rank(A0)
print(f"no third body (offsets + linear only): chi2 = {chi_lin:.1f} for {dof} dof")
print(f"published orbit, all periastron dates: chi2 ranges {res[:,2].min():.1f} to {res[:,2].max():.1f}; peak-to-peak model O-C inside our window ranges {res[:,3].min():.2f} to {res[:,3].max():.2f} min")
ok = res[res[:, 2] <= chi_lin + 9]
frac = len(ok) / len(res)
print(f"periastron dates (mod {P3} yr) not worse than the no-third-body fit by more than delta-chi2 = 9: {100 * frac:.0f}% of the cycle")
if len(ok):
    Ts = ok[:, 0]; print(f"   allowed periastron years (mod P3): {Ts.min():.1f} to {Ts.max():.1f} (and +/- {P3} yr), i.e. our window must avoid periastron")

import json
(ROOT / "etv/results/kvvel_check.json").write_text(json.dumps(dict(n_epochs=int(len(x)), year_min=float(yr.min()), year_max=float(yr.max()), quad_min_yr2=float(c_obs), quad_err=float(c_err),
    chi2_no_third_body=chi_lin, dof=int(dof), chi2_model_min=float(res[:, 2].min()), chi2_model_max=float(res[:, 2].max()), frac_periastron_allowed=float(frac),
    allowed_periastron_min=float(ok[:, 0].min()) if len(ok) else None, allowed_periastron_max=float(ok[:, 0].max()) if len(ok) else None, oc_rms_min=float(np.sqrt(np.mean((y - np.average(y, weights=w)) ** 2)))), indent=1))
