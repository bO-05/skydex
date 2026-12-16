"""Observation-ready eclipse ephemeris for a WD eclipser (cluster; astropy).
1) Global fold of all sectors at the input (P, T0): fit a cadence-integrated trapezoid (depth, T14, T23).
2) Per-sector mid-eclipse time: template fixed, depth + baseline free, chi2 scan of the time shift (+-6 min, 2-s
   step) with chi2 rescaled to reduced chi2 = 1; 1-sigma from delta-chi2 = 1.
3) Weighted linear ephemeris T_n = T0 + n P with T0 referred to the weighted-mean epoch (P and T0 uncorrelated),
   reduced chi2 and residuals; if chi2_r > 1 the errors are scaled up by sqrt(chi2_r).
4) Predicted eclipses in [start, end] (UTC) with 1-sigma timing error, target altitude and Sun altitude at
   Cerro Pachon (SOAR/Gemini-S) and a 'good' flag (target alt > 30 deg, Sun < -12 deg). Times are BJD_TDB; UTC is the
   barycentric time converted back to the site (light-travel correction applied).
Usage: dossier_ephem.py <tic> <P_d> <T0_btjd> <ra> <dec> <out_prefix> [start=2026-12-14] [end=2027-06-30]"""
import glob
import json
import sys

import astropy.units as u
import numpy as np
import pandas as pd
from astropy.coordinates import AltAz, EarthLocation, SkyCoord, get_sun
from astropy.time import Time
from scipy.ndimage import median_filter
from scipy.optimize import least_squares

tic, P0, T00, ra, dec, outp = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), \
    float(sys.argv[5]), sys.argv[6]
start = sys.argv[7] if len(sys.argv) > 7 else "2026-12-14"
end = sys.argv[8] if len(sys.argv) > 8 else "2027-06-30"


def load():
    out = []
    bysec = {}
    for fn in sorted(glob.glob(f"data/lc_wd/tic{tic}/tic{tic}_s*_*.npz")):
        s = int(fn.split("_s")[-1].split("_")[0])
        if s not in bysec or fn.endswith("_20s.npz"):
            bysec[s] = fn
    for s, fn in sorted(bysec.items()):
        z = np.load(fn)
        t, y, e = z["t"].astype(float), z["f"].astype(float), z["e"].astype(float)
        ok = np.isfinite(t) & np.isfinite(y) & np.isfinite(e) & (e > 0)
        t, y, e = t[ok], y[ok], e[ok]
        o = np.argsort(t); t, y, e = t[o], y[o], e[o]
        med = np.median(y); y, e = y / med, e / med
        ph = ((t - T00) / P0 + 0.5) % 1 - 0.5
        oot = np.abs(ph * P0 * 1440) > 15
        k = max(5, int(0.25 / np.median(np.diff(t))) | 1)
        tr = np.interp(t, t[oot], median_filter(y[oot], size=k, mode="nearest"))
        y, e = y / tr, e / tr
        cad = 20 if fn.endswith("_20s.npz") else 120
        out.append((s, cad, t, y, e))
    return out


def trap(dt_min, depth, t14, t23, cad_s):
    """Trapezoid (fractional flux) vs time from mid-eclipse (min), integrated over the cadence (7 sub-samples)."""
    sub = (np.arange(7) - 3) / 7 * cad_s / 60
    x = np.abs(dt_min[:, None] + sub[None, :])
    t23 = min(max(t23, 0.0), t14 - 1e-3)
    ing = (t14 - t23) / 2
    m = np.where(x <= t23 / 2, 1.0, np.where(x >= t14 / 2, 0.0, (t14 / 2 - x) / max(ing, 1e-3)))
    return 1 - depth * m.mean(axis=1)


S = load()
# 1) global template
dts, ys, es, cads = [], [], [], []
for s, cad, t, y, e in S:
    dt = (((t - T00) / P0 + 0.5) % 1 - 0.5) * P0 * 1440
    w = np.abs(dt) < 20
    dts.append(dt[w]); ys.append(y[w]); es.append(e[w]); cads.append(np.full(w.sum(), cad))
dt, y, e, cad = map(np.concatenate, (dts, ys, es, cads))


def resid_g(p):
    out = np.empty_like(y)
    for c in np.unique(cad):
        m = cad == c
        out[m] = (y[m] - p[3] * trap(dt[m] - p[4], p[0], p[1], p[2], c)) / e[m]
    return out


g = least_squares(resid_g, [0.7, 4.0, 1.0, 1.0, 0.0], bounds=([0, 0.3, 0, 0.9, -5], [1.2, 30, 29, 1.1, 5]))
depth, t14, t23, base, dshift = g.x
print(f"template: depth {depth:.3f}  T14 {t14:.2f} min  T23 {t23:.2f} min  shift {dshift * 60:+.1f} s")

# 2) per-sector times
rows = []
for s, c, t, y_, e_ in S:
    n_mid = np.round((np.median(t) - T00) / P0)
    tc0 = T00 + n_mid * P0 + dshift / 1440
    dtm = (((t - tc0) / P0 + 0.5) % 1 - 0.5) * P0 * 1440
    w = np.abs(dtm) < 20
    shifts = np.arange(-6, 6.0001, 2 / 60)
    chi = []
    for sh in shifts:
        m = trap(dtm[w] - sh, 1, t14, t23, c)            # 1 - shape
        X = np.vstack([np.ones(w.sum()), m - 1]).T / e_[w][:, None]
        coef, *_ = np.linalg.lstsq(X, y_[w] / e_[w], rcond=None)
        chi.append(np.sum((y_[w] / e_[w] - X @ coef) ** 2))
    chi = np.array(chi); i = np.argmin(chi)
    chir = chi[i] / (w.sum() - 3)
    cs = (chi - chi[i]) / chir
    inside = shifts[cs <= 1]
    sig = (inside.max() - inside.min()) / 2 if len(inside) > 1 else 2 / 60
    rows.append(dict(sector=s, cad=c, n_cycle=int(n_mid), tc_btjd=tc0 + shifts[i] / 1440, sig_min=max(sig, 1 / 60),
                     chi2r=chir, n_in=int(np.sum(np.abs(dtm) < t14 / 2))))
R = pd.DataFrame(rows)
# 3) linear ephemeris
n = R.n_cycle.values.astype(float); T = R.tc_btjd.values; sg = R.sig_min.values / 1440
W = 1 / sg ** 2; nbar = np.sum(W * n) / W.sum()
A = np.vstack([np.ones_like(n), n - nbar]).T
cov = np.linalg.inv(A.T @ (A * W[:, None])); p = cov @ (A.T @ (W * T))
res = T - A @ p; chi2r = float(np.sum(W * res ** 2) / max(len(T) - 2, 1))
scale = max(1.0, np.sqrt(chi2r)); cov = cov * scale ** 2
Tref, P = p; sT, sP = np.sqrt(np.diag(cov))
n_ref = int(round(nbar)); Tref_int = Tref + (n_ref - nbar) * P
sT_int = np.sqrt(sT ** 2 + ((n_ref - nbar) * sP) ** 2)
R["o_minus_c_s"] = res * 86400
print(R.round(6).to_string(index=False))
print(f"ephemeris: T0 = BTJD {Tref_int:.6f} +- {sT_int * 86400:.1f} s (cycle {n_ref} of input), "
      f"P = {P:.10f} +- {sP:.10f} d ({P * 24:.6f} h), chi2_r = {chi2r:.2f}")
# 4) predictions
site = EarthLocation.from_geodetic(-70.7366 * u.deg, -30.2407 * u.deg, 2722 * u.m)   # Cerro Pachon
coo = SkyCoord(ra * u.deg, dec * u.deg)
t0u = Time(start, scale="utc"); t1u = Time(end, scale="utc")
b0 = t0u.tdb.jd - 2457000; b1 = t1u.tdb.jd - 2457000
k = np.arange(np.ceil((b0 - Tref_int) / P), np.floor((b1 - Tref_int) / P) + 1)
tb = Tref_int + k * P
st = np.sqrt(sT_int ** 2 + (k * sP) ** 2) * 1440
tt = Time(tb + 2457000, format="jd", scale="tdb", location=site)
ltt = tt.light_travel_time(coo, kind="barycentric", location=site)
tu = (tt - ltt).utc
frame = AltAz(obstime=tu, location=site)
alt = coo.transform_to(frame).alt.deg
sun = get_sun(tu).transform_to(frame).alt.deg
pred = pd.DataFrame(dict(cycle=(k + 0).astype(int), bjd_tdb=tb + 2457000, utc=tu.isot, sigma_min=st, alt_pachon=alt,
                         sun_alt=sun, good=(alt > 30) & (sun < -12)))
pred.to_csv(f"{outp}_eclipses.csv", index=False, float_format="%.6f")
print(f"{len(pred)} eclipses {start}..{end}; {int(pred.good.sum())} observable from Cerro Pachon "
      f"(alt>30, Sun<-12); max sigma {st.max():.2f} min")
json.dump(dict(tic=tic, P_d=P, sP_d=sP, T0_btjd=Tref_int, sT0_s=sT_int * 86400, chi2r=chi2r, depth=depth,
               T14_min=t14, T23_min=t23, sectors=R.to_dict("records")), open(f"{outp}_ephem.json", "w"), indent=1,
          default=float)
