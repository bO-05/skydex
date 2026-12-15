"""Light-curve shape and colour diagnostics at the Tier A period, for candidates and benchmarks.

shape = second-harmonic value at the extrema / first-harmonic amplitude (Gaia G, magnitudes).
  shape < 0 : peaked maximum, flat minimum (what heating of a companion by a hot star gives)
  shape > 0 : flat maximum, sharp minimum (what eclipses / contact binaries give when folded on half the orbit)
sub = amplitude of the f/2 term / first-harmonic amplitude (unequal alternate minima => true period is 2P).
ratio_rg = ZTF r / ZTF g semi-amplitude.

Usage: uv run python -I scripts/17_shape.py results/targets_tierA_annot.csv data/gaia_epoch data/ztf results/shape.csv
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, pandas as pd
import pnlib

a = pd.read_csv(sys.argv[1], dtype={"source_id": "int64"})
gdir, zdir = Path(sys.argv[2]), Path(sys.argv[3])

def fit(t, m, e, freqs):
    w = 1 / e**2
    cols = [np.ones_like(t)]
    for f in freqs:
        cols += [np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
    A = np.c_[tuple(cols)]
    cov = np.linalg.inv((A * w[:, None]).T @ A)
    c = cov @ (A * w[:, None]).T @ m
    chi = np.sum(w * (m - A @ c) ** 2)
    return c, cov * chi / max(1, len(t) - len(c)), chi

rows = []
for r in a.itertuples():
    if not r.tierA:
        continue
    f = r.f_gaia
    t, m, e = pnlib.load_gaia(gdir / f"{r.source_id}.csv", "g")
    c, cov, chi = fit(t, m, e, [f, 2 * f])
    a1 = np.hypot(c[1], c[2]); th = np.arctan2(-c[2], -c[1])  # phase angle of maximum light
    h2 = c[3] * np.cos(2 * th) + c[4] * np.sin(2 * th)
    # error on h2 by propagating (a2,b2) only
    v = np.array([np.cos(2 * th), np.sin(2 * th)]); h2e = float(np.sqrt(v @ cov[3:5, 3:5] @ v))
    c3, cov3, _ = fit(t, m, e, [f, 2 * f, f / 2])
    sub = np.hypot(c3[5], c3[6]); sube = float(np.sqrt((cov3[5, 5] + cov3[6, 6]) / 2))
    row = dict(Name=r.Name, known=r.known_tables if isinstance(r.known_tables, str) else "NEW", P=1 / f, G=r.phot_g_mean_mag,
               bp_rp=r.bp_rp, amp_G=a1, shape=h2 / a1, shape_err=h2e / a1, sub=sub / a1, sub_err=sube / a1)
    z = pnlib.load_ztf(zdir / f"{r.source_id}.csv")
    for b in ("g", "r"):
        if b in z and len(z[b][0]) >= 50:
            cz, covz, _ = fit(*z[b], [f])
            row[f"amp_{b}"] = np.hypot(cz[1], cz[2]); row[f"amp_{b}_err"] = float(np.sqrt((covz[1, 1] + covz[2, 2]) / 2))
    if "amp_g" in row and "amp_r" in row:
        row["ratio_rg"] = row["amp_r"] / row["amp_g"]
        row["ratio_rg_err"] = row["ratio_rg"] * np.hypot(row["amp_g_err"] / row["amp_g"], row["amp_r_err"] / row["amp_r"])
    rows.append(row)
out = pd.DataFrame(rows)
out.to_csv(sys.argv[4], index=False)
pd.set_option("display.width", 250)
print(out[["Name", "known", "P", "G", "bp_rp", "amp_G", "shape", "shape_err", "sub", "sub_err", "amp_g", "amp_r", "ratio_rg", "ratio_rg_err"]].round(3).sort_values("shape").to_string(index=False))
