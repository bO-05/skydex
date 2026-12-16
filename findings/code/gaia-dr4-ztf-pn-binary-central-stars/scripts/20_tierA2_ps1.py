"""Amendment 2: test Gaia-only (Tier B) periods in Pan-STARRS1 DR2 detections.

Usage: uv run python -I scripts/20_tierA2_ps1.py results/targets_tierB_annot.csv data/gaia_epoch data/ps1_tierB results/tierA2_ps1.csv
"""
import io, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import astropy.units as u, numpy as np, pandas as pd, requests
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
import pnlib

src, gdir, pdir, dst = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
pdir.mkdir(parents=True, exist_ok=True)
tb = pd.read_csv(src, dtype={"source_id": "int64"})
tb = tb[tb.dec > -30].reset_index(drop=True)
URL = "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv"
HALE = EarthLocation.from_geodetic(-156.2571 * u.deg, 20.7083 * u.deg, 3048 * u.m)

def fetch(r):
    fn = pdir / f"{r.source_id}.csv"
    if fn.exists():
        return
    for k in range(3):
        try:
            q = requests.get(URL, params={"ra": r.ra, "dec": r.dec, "radius": 1.0 / 3600, "nDetections.gte": 1, "pagesize": 5000}, timeout=300)
            if q.status_code == 200:
                fn.write_text(q.text if q.text.strip() else "objID\n")
                return
        except Exception:  # noqa: BLE001
            pass
    fn.with_suffix(".err").write_text("failed")

with ThreadPoolExecutor(4) as ex:
    list(ex.map(fetch, tb.itertuples()))

def load_ps1(fn, ra, dec):
    try:
        d = pd.read_csv(fn)
    except Exception:  # noqa: BLE001
        return None
    if len(d) == 0 or "psfFlux" not in d:
        return None
    d = d[(d.psfFlux > 0) & (d.psfFluxErr > 0)].copy()
    if len(d) == 0:
        return None
    tt = Time(d.obsTime.to_numpy(float), format="mjd", scale="utc", location=HALE)
    d["t"] = (tt.tdb + tt.light_travel_time(SkyCoord(ra * u.deg, dec * u.deg))).jd - pnlib.GAIA_T0
    d["mag"] = -2.5 * np.log10(d.psfFlux) + 8.90
    d["err"] = np.hypot(1.0857 * d.psfFluxErr / d.psfFlux, 0.03)
    d = d[d.err < 0.3]
    keep = [f for f, n in d.filterID.value_counts().items() if n >= 5]
    return d[d.filterID.isin(keep)]

def stat(d, f0, half_width, nstep=9):
    """min chi2 over f in [f0-hw, f0+hw] of per-filter means + one common sinusoid."""
    t, m, w = d.t.to_numpy(), d.mag.to_numpy(), 1 / d.err.to_numpy() ** 2
    filt = d.filterID.to_numpy(); fs = np.unique(filt)
    D = np.stack([(filt == x).astype(float) for x in fs], axis=1)
    best = np.inf
    for f in np.linspace(f0 - half_width, f0 + half_width, nstep):
        A = np.c_[D, np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
        c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None)
        best = min(best, float(np.sum(w * (m - A @ c) ** 2)))
    return best

rows = []
for r in tb.itertuples():
    row = dict(source_id=r.source_id, Name=r.Name, status=r.status, P_gaia=1 / r.f_gaia, fap_gaia=r.fap_gaia, G=r.phot_g_mean_mag, Rel=r.Rel)
    fn = pdir / f"{r.source_id}.csv"
    if not fn.exists():
        row["note"] = "PS1 query failed"; rows.append(row); continue
    d = load_ps1(fn, r.ra, r.dec)
    if d is None or len(d) < 20:
        row["note"] = "too few PS1 points"; row["n_ps1"] = 0 if d is None else len(d); rows.append(row); continue
    tg, mg, eg = pnlib.load_gaia(gdir / f"{r.source_id}.csv", "g")
    hw = 1.0 / (tg.max() - tg.min())
    # frequency step must resolve the PS1 baseline
    nstep = int(np.clip(np.ceil(2 * hw * (d.t.max() - d.t.min()) * 10), 9, 201))
    real = stat(d, r.f_gaia, hw, nstep)
    rng = np.random.default_rng(int(r.source_id % 2**32))
    ctrl = []
    bad = [r.f_gaia * k + a for k in (0.5, 1, 2) for a in (-2, -1, 0, 1, 2)]
    while len(ctrl) < 2000:
        f = rng.uniform(pnlib.FMIN, pnlib.FMAX)
        if min(abs(f - b) for b in bad) < 0.02:
            continue
        ctrl.append(stat(d, f, hw, nstep))
    ctrl = np.array(ctrl)
    w = 1 / d.err.to_numpy() ** 2; m = d.mag.to_numpy()
    c0 = sum(float(np.sum(w[(d.filterID == x).to_numpy()] * (m[(d.filterID == x).to_numpy()] - np.average(m[(d.filterID == x).to_numpy()], weights=w[(d.filterID == x).to_numpy()])) ** 2)) for x in d.filterID.unique())
    row.update(n_ps1=len(d), n_filters=d.filterID.nunique(), chi2_const=c0, chi2_real=real, chi2_ctrl_median=float(np.median(ctrl)),
               p=(1 + int(np.sum(ctrl <= real))) / 2001)
    rows.append(row)
    print(row, flush=True)
out = pd.DataFrame(rows)
out.to_csv(dst, index=False)
print("tested", out.p.notna().sum(), "| p<=0.002:", (out.p <= 0.002).sum())
