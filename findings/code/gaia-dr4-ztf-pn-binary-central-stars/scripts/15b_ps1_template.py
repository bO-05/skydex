"""Third-survey test: do Pan-STARRS1 DR2 detections follow the Gaia light-curve shape at the Gaia period?

The Gaia G two-harmonic shape is fitted at each trial frequency near the best one; Pan-STARRS1 points in each filter
are then fitted with only an offset and a non-negative scale of that shape. Reports chi2 at the Gaia-best frequency
and the fraction of trial frequencies that do as well.

Usage: uv run python -I scripts/15b_ps1_template.py <source_id> <ps1 csv> <ra> <dec> <freq> [out json]
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import astropy.units as u, numpy as np, pandas as pd
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
import pnlib

sid, path, ra, dec, f0 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
d = pd.read_csv(path); d = d[(d.psfFlux > 0) & (d.psfFluxErr > 0)].copy()
HALE = EarthLocation.from_geodetic(-156.2571 * u.deg, 20.7083 * u.deg, 3048 * u.m)
tt = Time(d.obsTime.to_numpy(float), format="mjd", scale="utc", location=HALE)
d["t"] = (tt.tdb + tt.light_travel_time(SkyCoord(ra * u.deg, dec * u.deg))).jd - pnlib.GAIA_T0
d["mag"] = -2.5 * np.log10(d.psfFlux) + 8.9
d["err"] = np.hypot(1.0857 * d.psfFluxErr / d.psfFlux, 0.03)
d = d[d.err < 0.3]
root = Path(__file__).resolve().parent.parent
tg, mg, eg = pnlib.load_gaia(root / "data/gaia_epoch" / f"{sid}.csv", "g")
out = []
for f in np.arange(f0 - 0.0012, f0 + 0.0012, 2e-6):
    w = 1 / eg**2
    A = np.c_[np.ones_like(tg), np.cos(2*np.pi*f*tg), np.sin(2*np.pi*f*tg), np.cos(4*np.pi*f*tg), np.sin(4*np.pi*f*tg)]
    c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], mg * np.sqrt(w), rcond=None)
    chig = np.sum(w * (mg - A @ c) ** 2); chip = 0.0; n = 0
    for fid in (1, 2, 3, 4):
        b = d[d.filterID == fid]
        if len(b) < 5:
            continue
        t, m, e = b.t.to_numpy(), b.mag.to_numpy(), b.err.to_numpy()
        tpl = c[1]*np.cos(2*np.pi*f*t) + c[2]*np.sin(2*np.pi*f*t) + c[3]*np.cos(4*np.pi*f*t) + c[4]*np.sin(4*np.pi*f*t)
        ww = 1 / e**2; B = np.c_[np.ones_like(t), tpl]
        cc, *_ = np.linalg.lstsq(B * np.sqrt(ww)[:, None], m * np.sqrt(ww), rcond=None)
        if cc[1] < 0:
            cc = np.array([np.sum(ww * m) / ww.sum(), 0.0])
        chip += np.sum(ww * (m - B @ cc) ** 2); n += len(b)
    out.append((f, chig, chip, n))
o = np.array(out)
const = 0.0
for fid in (1, 2, 3, 4):
    b = d[d.filterID == fid]
    if len(b) >= 5:
        ww = 1 / b.err.to_numpy() ** 2; m = b.mag.to_numpy(); const += np.sum(ww * (m - np.sum(ww * m) / ww.sum()) ** 2)
ig = int(np.argmin(o[:, 1])); ip = int(np.argmin(o[:, 2]))
res = dict(source_id=sid, n_ps1=int(o[0, 3]), chi2_const=float(const), f_gaia_best=float(o[ig, 0]), chi2_ps1_at_gaia_best=float(o[ig, 2]),
           f_ps1_best=float(o[ip, 0]), chi2_ps1_best=float(o[ip, 2]), frac_trial_freq_as_good=float(np.mean(o[:, 2] <= o[ig, 2])))
print(json.dumps(res))
if len(sys.argv) > 6:
    Path(sys.argv[6]).write_text(json.dumps(res, indent=1))
