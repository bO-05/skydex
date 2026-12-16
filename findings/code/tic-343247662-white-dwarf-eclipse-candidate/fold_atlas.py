"""Fold ATLAS forced photometry on a TESS eclipse ephemeris. MJD in the ATLAS file is UTC (topocentric, mid-exposure);
converted once to BJD_TDB at the geocentre (site term < 0.03 s)."""
import sys, numpy as np, pandas as pd
from astropy.time import Time
from astropy.utils import iers
iers.conf.auto_download = False
from astropy.coordinates import SkyCoord
import astropy.units as u
f, ra, dec, T0, P, dur_min = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
d = pd.read_csv(f) if f.endswith(".csv") else pd.read_csv(f, sep=r"\s+"); d.columns = [c.lstrip("#") for c in d.columns]
d["uJy"] = d["uJy"].astype(float); d["duJy"] = d["duJy"].astype(float)
ok = (d["err"] == 0) & (d["duJy"] > 0) & (d["duJy"] < 200) & (d["mag5sig"] > 18.0) & (d["chi/N"] < 1e4)
d = d[ok].copy()
t = Time(d["MJD"].values, format="mjd", scale="utc"); sc = SkyCoord(ra*u.deg, dec*u.deg)
from astropy.coordinates import EarthLocation
loc = EarthLocation.from_geocentric(0*u.m, 0*u.m, 0*u.m)  # geocentre; site term < 0.03 s
t = Time(d["MJD"].values, format="mjd", scale="utc", location=loc)
bjd = (t.tdb + t.light_travel_time(sc, kind="barycentric")).jd
ph = ((bjd - T0)/P + 0.5) % 1 - 0.5; d["phase"] = ph
half = dur_min/1440/P/2  # half eclipse width in phase
print("points after cuts:", len(d), " half-width (phase) %.4f" % half)
for filt in ["o", "c"]:
    s = d[d["F"] == filt]
    if len(s) < 20: continue
    # per-filter normalisation to out-of-eclipse weighted mean
    out = np.abs(s["phase"]) > 2*half; inn = np.abs(s["phase"]) < 0.6*half
    w = 1/s["duJy"]**2
    fo = np.average(s["uJy"][out], weights=w[out]); efo = 1/np.sqrt(w[out].sum())
    if inn.sum() == 0: print(filt, "no in-eclipse points"); continue
    fi = np.average(s["uJy"][inn], weights=w[inn]); efi = 1/np.sqrt(w[inn].sum())
    # Delete one core observation, refit weighted mean, keep estimated baseline fixed.
    depth = 1 - fi/fo
    wi = w[inn].to_numpy()
    yi = s["uJy"][inn].to_numpy()
    loo = 1 - ((wi @ yi)-wi*yi)/(wi.sum()-wi)/fo if len(wi)>1 else np.array([np.nan])
    se = np.sqrt((len(loo)-1)*np.mean((loo-loo.mean())**2))
    print(f"{filt}: core {len(wi)} shaded {(np.abs(s.phase)<half).sum()} Fout={fo:.3f} Fin={fi:.3f} +/- {efi:.3f} formal uJy, core chi2={sum(wi*(yi-fi)**2):.2f}/{len(wi)-1}, depth={depth:.5f} +/- {se:.5f} core jackknife")
    # 500 offsets, ordinary population SD of nonempty, overlapping trials. No Gaussian tail.
    rng = np.random.default_rng(0); nulls = []
    for _ in range(500):
        off = rng.uniform(4*half, 1-4*half); pp = ((s["phase"] + off + 0.5) % 1) - 0.5
        ii = np.abs(pp) < 0.6*half
        if ii.sum() == 0: continue
        nulls.append(1 - np.average(s["uJy"][ii], weights=w[ii])/fo)
    nulls = np.array(nulls)
    print("   null depths at random phases: mean %.3f, std %.3f, max %.3f -> observed depth z = %.1f, frac(null >= obs) = %.4f" % (
        nulls.mean(), nulls.std(), nulls.max(), (depth-nulls.mean())/nulls.std(), (nulls >= depth).mean()))
    print("   empirical counts", int((nulls>=depth).sum()), "/", len(nulls))
    # binned fold
    bins = np.linspace(-0.5, 0.5, 41); idx = np.digitize(s["phase"], bins)
    prof = [(0.5*(bins[k-1]+bins[k]), s["uJy"][idx == k].median()/fo, (idx == k).sum()) for k in range(1, len(bins)) if (idx == k).sum() > 3]
    print("   binned (phase, rel flux, n) near eclipse:", [(round(a, 3), round(b, 2), n) for a, b, n in prof if abs(a) < 0.08])
d.to_csv(f.rsplit(".", 1)[0] + "_folded.csv", index=False)

# Retain full-precision barycentric times for the revision export.
d["bjd_tdb"] = bjd
d.to_csv(f.rsplit(".",1)[0]+"_with_bjd.csv",index=False)
