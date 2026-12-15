"""Joint ephemeris for one candidate from Gaia G + ZTF g/r, and a phase check against Pan-STARRS1.

One common frequency; each data set gets its own mean, amplitude and phase (linear fit at each trial
frequency). Errors are rescaled per data set so that the best fit has reduced chi2 = 1, then the
1-sigma frequency error comes from delta chi2 = 1.

Usage: uv run python -I scripts/16_ephemeris.py <name> <source_id> <freq guess> <gaia dir> <ztf dir> <ps1 csv or -> <out png> <out json>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import astropy.units as u  # noqa: E402
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from astropy.coordinates import EarthLocation, SkyCoord  # noqa: E402
from astropy.time import Time  # noqa: E402

import pnlib  # noqa: E402

name, sid, f0 = sys.argv[1], sys.argv[2], float(sys.argv[3])
gdir, zdir, ps1, outpng, outjson = Path(sys.argv[4]), Path(sys.argv[5]), sys.argv[6], sys.argv[7], sys.argv[8]

sets = {"Gaia G": pnlib.load_gaia(gdir / f"{sid}.csv", "g")}
if (zdir / f"{sid}.csv").exists():
    for b, v in pnlib.load_ztf(zdir / f"{sid}.csv").items():
        if len(v[0]) >= pnlib.MIN_ZTF:
            sets[f"ZTF {b}"] = v


def sinfit(t, m, e, f):
    w = 1 / e**2
    A = np.c_[np.ones_like(t), np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
    coef, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None)
    chi = float(np.sum(w * (m - A @ coef) ** 2))
    return coef, chi


# error rescaling at the guess frequency
scale = {}
for k, (t, m, e) in sets.items():
    _, chi = sinfit(t, m, e, f0)
    scale[k] = max(1.0, np.sqrt(chi / (len(t) - 3)))
tspan = max(v[0].max() for v in sets.values()) - min(v[0].min() for v in sets.values())
grid = f0 + np.linspace(-0.6, 0.6, 4001) / tspan
chi = np.zeros_like(grid)
for k, (t, m, e) in sets.items():
    chi += np.array([sinfit(t, m, e * scale[k], f)[1] for f in grid])
ib = int(np.argmin(chi))
fbest = float(grid[ib])
inside = grid[chi <= chi[ib] + 1.0]
ferr = float((inside.max() - inside.min()) / 2)
P, Perr = 1 / fbest, ferr / fbest**2

res = dict(name=name, source_id=sid, freq=fbest, freq_err=ferr, period_d=P, period_err_d=Perr, datasets={})
t0_ref = None
for k, (t, m, e) in sets.items():
    coef, c1 = sinfit(t, m, e * scale[k], fbest)
    w = 1 / (e * scale[k]) ** 2
    c0 = float(np.sum(w * (m - np.sum(w * m) / w.sum()) ** 2))
    amp = float(np.hypot(coef[1], coef[2]))
    # model m = c + a cos + b sin ; brightest (minimum magnitude) where a cos + b sin = -amp
    phi_max = (np.arctan2(-coef[2], -coef[1]) / (2 * np.pi)) % 1.0
    tmid = float(np.median(t))
    ncyc = np.round((tmid * fbest) - phi_max)
    tmax = (ncyc + phi_max) / fbest  # time of maximum light nearest the middle of the data set
    res["datasets"][k] = dict(n=len(t), semi_amp_mag=amp, phase_of_max=float(phi_max), t_max_bjd=float(tmax + pnlib.GAIA_T0),
                              err_scale=float(scale[k]), chi2_const=c0, chi2_sin=c1)
    if k == "Gaia G":
        t0_ref = float(tmax)
res["T0_max_light_bjd"] = t0_ref + pnlib.GAIA_T0

# Pan-STARRS1 (not used in the fit)
psets = {}
if ps1 != "-" and Path(ps1).exists():
    d = pd.read_csv(ps1)
    d = d[(d.psfFlux > 0) & (d.psfFluxErr > 0)]
    HALE = EarthLocation.from_geodetic(-156.2571 * u.deg, 20.7083 * u.deg, 3048 * u.m)
    ra, dec = float(d.ra.median()), float(d.dec.median())
    tt = Time(d.obsTime.to_numpy(float), format="mjd", scale="utc", location=HALE)
    d["t"] = (tt.tdb + tt.light_travel_time(SkyCoord(ra * u.deg, dec * u.deg))).jd - pnlib.GAIA_T0
    d["mag"] = -2.5 * np.log10(d.psfFlux) + 8.90
    d["err"] = 1.0857 * d.psfFluxErr / d.psfFlux
    for fid, band in ((1, "g"), (2, "r"), (3, "i"), (4, "z"), (5, "y")):
        b = d[(d.filterID == fid) & (d.err < 0.3)]
        if len(b) >= 8:
            psets[f"PS1 {band}"] = (b.t.to_numpy(), b.mag.to_numpy(), b.err.to_numpy())
    for k, (t, m, e) in psets.items():
        coef, c1 = sinfit(t, m, e, fbest)
        w = 1 / e**2
        c0 = float(np.sum(w * (m - np.sum(w * m) / w.sum()) ** 2))
        phi_max = (np.arctan2(-coef[2], -coef[1]) / (2 * np.pi)) % 1.0
        dt = abs(np.median(t) - t0_ref)
        res["datasets"][k] = dict(n=len(t), semi_amp_mag=float(np.hypot(coef[1], coef[2])), phase_of_max=float(phi_max),
                                  chi2_const=c0, chi2_sin=c1, phase_drift_1sigma=float(ferr * dt))

ref_phase = res["datasets"]["Gaia G"]["phase_of_max"]
for k, v in res["datasets"].items():
    v["phase_offset_vs_gaia"] = float(((v["phase_of_max"] - ref_phase + 0.5) % 1.0) - 0.5)
Path(outjson).write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))

allsets = {**sets, **psets}
n = len(allsets)
fig, ax = plt.subplots(1, n, figsize=(3.6 * n, 3.4), squeeze=False)
for a, (k, (t, m, e)) in zip(ax[0], allsets.items()):
    ph = ((t - t0_ref) * fbest) % 1.0
    a.errorbar(np.r_[ph, ph + 1], np.r_[m, m], np.r_[e, e], fmt=".", ms=4, lw=0.5, color="#1f3b73", alpha=0.7)
    a.invert_yaxis()
    a.set_title(f"{k} (N={len(t)})", fontsize=10)
    a.set_xlabel("phase (0 = Gaia maximum light)")
    a.set_ylabel("mag" if k.startswith(("Gaia", "PS1")) else "mag - median")
fig.suptitle(f"{name}: P = {P:.7f} +/- {Perr:.7f} d", fontsize=11)
fig.tight_layout()
fig.savefig(outpng, dpi=110)
