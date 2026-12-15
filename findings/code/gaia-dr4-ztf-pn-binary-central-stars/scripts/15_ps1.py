"""Third-survey check: Pan-STARRS1 DR2 detections folded at the candidate frequency.
Usage: uv run python -I scripts/15_ps1.py <name> <ra> <dec> <freq> <outdir>
Prints, per filter, n and the weighted sinusoid fit at the fixed frequency (amplitude, phase of maximum light, chi2 drop).
"""
import io, sys
from pathlib import Path
import astropy.units as u, numpy as np, pandas as pd, requests
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
name, ra, dec, f0, outdir = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), Path(sys.argv[5])
outdir.mkdir(parents=True, exist_ok=True)
url = "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv"
r = requests.get(url, params={"ra": ra, "dec": dec, "radius": 1.0 / 3600, "nDetections.gte": 1, "pagesize": 5000}, timeout=300)
if r.status_code != 200 or len(r.text) < 50:
    print(name, "PS1 query failed or empty", r.status_code, r.text[:200]); raise SystemExit
d = pd.read_csv(io.StringIO(r.text))
d.to_csv(outdir / f"{name.replace(' ', '_')}_ps1.csv", index=False)
print(name, "PS1 detections:", len(d), "objIDs:", d.objID.nunique())
d = d[(d.psfFlux > 0) & (d.psfFluxErr > 0)]
HALE = EarthLocation.from_geodetic(-156.2571 * u.deg, 20.7083 * u.deg, 3048 * u.m)
tt = Time(d.obsTime.to_numpy(float), format="mjd", scale="utc", location=HALE)
bjd = (tt.tdb + tt.light_travel_time(SkyCoord(ra * u.deg, dec * u.deg))).jd
d["t"] = bjd - 2455197.5
d["mag"] = -2.5 * np.log10(d.psfFlux) + 8.90
d["err"] = 1.0857 * d.psfFluxErr / d.psfFlux
for fid, band in ((1, "g"), (2, "r"), (3, "i"), (4, "z"), (5, "y")):
    b = d[(d.filterID == fid) & (d.err < 0.3)]
    if len(b) < 6:
        print(f"  {band}: n={len(b)} (too few)"); continue
    t, m, e = b.t.to_numpy(), b.mag.to_numpy(), b.err.to_numpy()
    w = 1 / e**2
    A = np.c_[np.ones_like(t), np.cos(2 * np.pi * f0 * t), np.sin(2 * np.pi * f0 * t)]
    coef, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None)
    chi0 = np.sum(w * (m - np.sum(w * m) / w.sum()) ** 2); chi1 = np.sum(w * (m - A @ coef) ** 2)
    amp = np.hypot(coef[1], coef[2]); ph_max = (np.arctan2(-coef[2], -coef[1]) / (2 * np.pi)) % 1  # phase of minimum magnitude
    print(f"  {band}: n={len(b)} mean={coef[0]:.2f} semi-amp={amp:.3f} mag phase_of_max_light={ph_max:.2f} chi2 {chi0:.0f}->{chi1:.0f} (dof {len(b)-3})")
