"""Amendment 2, DECam part: test Gaia-only (Tier B) periods in NOIRLab Source Catalog DR2 single-epoch measurements.

Same statistic, null and pass rule as 20_tierA2_ps1.py. Box queries are used because the NOIRLab TAP service
rejected cone-search syntax on 2026-12-15.

Usage: uv run python -I scripts/28_tierA2_nsc.py results/targets_tierB_annot.csv data/gaia_epoch data/nsc_tierB results/tierA2_nsc.csv
"""
import io, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import astropy.units as u, numpy as np, pandas as pd, requests
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
import pnlib

src, gdir, ndir, dst = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
ndir.mkdir(parents=True, exist_ok=True)
tb = pd.read_csv(src, dtype={"source_id": "int64"})
TAP = "https://datalab.noirlab.edu/tap/sync"
CTIO = EarthLocation.from_geodetic(-70.8065 * u.deg, -30.1690 * u.deg, 2207 * u.m)


def tap(q):
    for k in range(3):
        try:
            r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=180)
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return r.text
        except Exception:  # noqa: BLE001
            pass
        time.sleep(5)
    return None


def fetch(r):
    fn = ndir / f"{r.source_id}.csv"
    if fn.exists() or (ndir / f"{r.source_id}.none").exists():
        return
    h = 1.0 / 3600; hr = h / max(np.cos(np.deg2rad(r.dec)), 0.05)
    t = tap(f"SELECT id, ra, dec, ndet FROM nsc_dr2.object WHERE ra BETWEEN {r.ra - hr} AND {r.ra + hr} AND dec BETWEEN {r.dec - h} AND {r.dec + h}")
    if t is None:
        (ndir / f"{r.source_id}.err").write_text("object query failed"); return
    o = pd.read_csv(io.StringIO(t))
    if len(o) == 0:
        (ndir / f"{r.source_id}.none").write_text(""); return
    o["sep"] = np.hypot((o.ra - r.ra) * np.cos(np.deg2rad(r.dec)), o.dec - r.dec) * 3600
    o = o.sort_values("sep").iloc[0]
    if o.sep > 1.0:
        (ndir / f"{r.source_id}.none").write_text(""); return
    m = tap(f"SELECT mjd, filter, mag_aper2, magerr_aper2, mag_auto, magerr_auto, flags, fwhm FROM nsc_dr2.meas WHERE objectid='{o.id}'")
    if m is None:
        (ndir / f"{r.source_id}.err").write_text("meas query failed"); return
    fn.write_text(m)


with ThreadPoolExecutor(4) as ex:
    list(ex.map(fetch, tb.itertuples()))


def load(fn, ra, dec):
    try:
        d = pd.read_csv(fn)
    except Exception:  # noqa: BLE001
        return None
    d = d[(d.mag_aper2 < 50) & (d.magerr_aper2 > 0) & (d["flags"] < 4)].copy()
    if len(d) == 0:
        return None
    tt = Time(d.mjd.to_numpy(float), format="mjd", scale="utc", location=CTIO)
    d["t"] = (tt.tdb + tt.light_travel_time(SkyCoord(ra * u.deg, dec * u.deg))).jd - pnlib.GAIA_T0
    d["mag"] = d.mag_aper2; d["err"] = np.hypot(d.magerr_aper2, 0.03)
    d = d[d.err < 0.3]
    keep = [f for f, n in d["filter"].value_counts().items() if n >= 5]
    return d[d["filter"].isin(keep)]


def stat(d, f0, hw, nstep):
    t, m, w = d.t.to_numpy(), d.mag.to_numpy(), 1 / d.err.to_numpy() ** 2
    filt = d["filter"].to_numpy(); D = np.stack([(filt == x).astype(float) for x in np.unique(filt)], axis=1)
    best = np.inf
    for f in np.linspace(f0 - hw, f0 + hw, nstep):
        A = np.c_[D, np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
        c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None)
        best = min(best, float(np.sum(w * (m - A @ c) ** 2)))
    return best


rows = []
for r in tb.itertuples():
    row = dict(source_id=r.source_id, Name=r.Name, status=r.status, P_gaia=1 / r.f_gaia, fap_gaia=r.fap_gaia, G=r.phot_g_mean_mag, Rel=r.Rel, dec=r.dec)
    fn = ndir / f"{r.source_id}.csv"
    if not fn.exists():
        row["note"] = "no DECam object" if (ndir / f"{r.source_id}.none").exists() else "query failed"; rows.append(row); continue
    d = load(fn, r.ra, r.dec)
    if d is None or len(d) < 20:
        row["note"] = "too few DECam points"; row["n_nsc"] = 0 if d is None else len(d); rows.append(row); continue
    tg, mg, eg = pnlib.load_gaia(gdir / f"{r.source_id}.csv", "g")
    hw = 1.0 / (tg.max() - tg.min())
    nstep = int(np.clip(np.ceil(2 * hw * (d.t.max() - d.t.min()) * 10), 9, 201))
    real = stat(d, r.f_gaia, hw, nstep)
    rng = np.random.default_rng(int(r.source_id % 2**32))
    bad = [r.f_gaia * k + a for k in (0.5, 1, 2) for a in (-2, -1, 0, 1, 2)]
    ctrl = []
    while len(ctrl) < 2000:
        f = rng.uniform(pnlib.FMIN, pnlib.FMAX)
        if min(abs(f - b) for b in bad) >= 0.02:
            ctrl.append(stat(d, f, hw, nstep))
    ctrl = np.array(ctrl)
    row.update(n_nsc=len(d), n_filters=d["filter"].nunique(), span_d=float(d.t.max() - d.t.min()), chi2_real=real, chi2_ctrl_median=float(np.median(ctrl)), p=(1 + int(np.sum(ctrl <= real))) / 2001)
    rows.append(row)
    print(row["Name"], row["status"], row["n_nsc"], round(row["p"], 4), flush=True)
out = pd.DataFrame(rows)
out.to_csv(dst, index=False)
print(out.note.value_counts(dropna=False).to_dict())
print("tested", int(out.p.notna().sum()), "| p<=0.002:", int((out.p <= 0.002).sum()))
