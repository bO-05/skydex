"""Ephemeris for a linked star: mid-times of each TESS eclipse from a mirror-symmetry fit, linear fit, Gaia dips as a check.
Usage: uv run --project ../pn-binaries python -I scripts/o08_ephemeris.py <source_id> <out json>
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sid = int(sys.argv[1])
a = pd.read_csv(ROOT / "results/stage5.csv", dtype={"source_id": "int64"}); r = a[a.source_id == sid].iloc[0]
P, t0, dur = float(r.period_linked), float(r.t0_btjd), float(r.duration)
T, Y = [], []
for fn in sorted((ROOT / "data/tess").glob(f"{sid}_s*.txt")):
    d = np.loadtxt(fn); T.append(d[:, 0]); Y.append(d[:, 1] - np.median(d[:, 1]))
t, y = np.concatenate(T), np.concatenate(Y)

def midtimes(center_phase, halfwin):
    out = []
    cyc = np.unique(np.round((t - t0) / P - center_phase))
    for n in cyc:
        tc = t0 + (n + center_phase) * P
        k = np.abs(t - tc) < halfwin
        if k.sum() < 30 or (t[k].max() - t[k].min()) < 1.2 * halfwin:
            continue
        tt, yy = t[k], y[k]
        if yy.min() > -0.3 * abs(np.percentile(y, 0.5)) and center_phase == 0:
            continue
        # centre of symmetry: minimise the mismatch between the curve and its mirror image
        best = None
        for c in np.arange(tc - 0.08, tc + 0.08, 0.0005):
            dt = np.abs(tt - c); o = np.argsort(dt); res = np.diff(yy[o]); s = float(np.sum(res**2))
            if best is None or s < best[0]:
                best = (s, c)
        out.append((int(n), best[1]))
    return out

prim = midtimes(0.0, 0.25)
n = np.array([p[0] for p in prim]); tm = np.array([p[1] for p in prim])
A = np.c_[np.ones_like(n, float), n]; c, res, *_ = np.linalg.lstsq(A, tm, rcond=None)
resid = tm - A @ c; sig = float(np.std(resid, ddof=2)) if len(n) > 2 else float("nan")
cov = np.linalg.inv(A.T @ A) * sig**2
T0, Pfit = float(c[0]), float(c[1]); T0e, Pe = float(np.sqrt(cov[0, 0])), float(np.sqrt(cov[1, 1]))
print(f"primary eclipses timed: {len(n)}; scatter {sig * 1440:.1f} min; T0 = BTJD {T0:.5f} +/- {T0e:.5f}; P = {Pfit:.6f} +/- {Pe:.6f} d")
sec = midtimes(0.508, 0.25)
ph_sec = [float(((s[1] - T0) / Pfit) % 1.0) for s in sec]
print("secondary eclipse phases:", np.round(ph_sec, 4).tolist())
d = pd.read_csv(ROOT / "results/dips" / f"{sid}.csv")
ph = ((d.t_btjd - T0) / Pfit + 0.5) % 1.0 - 0.5
print("Gaia dips: phase (hours from predicted mid-eclipse), depth:", [(round(float(p * Pfit * 24), 1), round(float(m - d.mag.median()), 3)) for p, m in zip(ph[d.dip], d.mag[d.dip])])
prim_depth = float(-np.percentile(y[np.abs(((t - T0) / Pfit + 0.5) % 1.0 - 0.5) < 0.03 / Pfit], 5))
json.dump(dict(source_id=str(sid), T0_btjd=T0, T0_err=T0e, period=Pfit, period_err=Pe, n_primary=int(len(n)), scatter_min=sig * 1440, cycles=n.tolist(), times=tm.tolist(),
               secondary_phases=ph_sec, tess_primary_depth=prim_depth, gaia_dip_hours=[float(p * Pfit * 24) for p in ph[d.dip]], gaia_dip_depths=[float(m - d.mag.median()) for m in d.mag[d.dip]]),
          open(sys.argv[2], "w"), indent=1)
