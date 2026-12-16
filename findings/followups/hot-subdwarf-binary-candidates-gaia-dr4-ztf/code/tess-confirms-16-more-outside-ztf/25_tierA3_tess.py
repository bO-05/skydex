"""Amendment 3: test Gaia-only (Tier B) periods in TESS full-frame images.

Usage: uv run python -I scripts/25_tierA3_tess.py results/targets_tierB_annot.csv data/gaia_epoch data/tess_tierB results/tierA3_tess.csv [threads]
Light curves are cached as <source_id>_s<sector>.txt (BTJD, relative flux), so the run can be resumed.
"""
import sys, warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import astropy.units as u, numpy as np, pandas as pd
from astropy.coordinates import SkyCoord
from astropy.timeseries import LombScargle
from astroquery.mast import Tesscut
from scipy.ndimage import median_filter
import pnlib

src, gdir, tdir, dst = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
threads = int(sys.argv[5]) if len(sys.argv) > 5 else 3
ADAPTIVE = len(sys.argv) > 6 and sys.argv[6] == "adaptive"   # Amendment 4: window scales with period, periods up to 4 d
tdir.mkdir(parents=True, exist_ok=True)
tb = pd.read_csv(src, dtype={"source_id": "int64"})
tb = tb[(1 / tb.f_gaia) < (4.0 if ADAPTIVE else 1.2)].reset_index(drop=True)
print("stars to test:", len(tb), flush=True)

def lightcurve(hd, win_days=2.0):
    d = hd[1].data
    t, fl, q = d["TIME"], d["FLUX"], d["QUALITY"]
    ok = (q == 0) & np.isfinite(t) & np.isfinite(fl).all(axis=(1, 2))
    t, fl = t[ok], fl[ok]
    if len(t) < 200:
        return None
    bkg = np.percentile(fl.reshape(len(t), -1), 20, axis=1)
    ap = fl[:, 5:8, 5:8].sum(axis=(1, 2)) - 9 * bkg
    cad = np.median(np.diff(t))
    win = int(round(win_days / cad)) | 1
    trend = median_filter(ap, size=win, mode="nearest")
    with np.errstate(divide="ignore", invalid="ignore"):
        r = ap / trend - 1
    k = np.isfinite(r)
    t, r = t[k], r[k]
    mad = 1.4826 * np.median(np.abs(r - np.median(r)))
    k = np.abs(r - np.median(r)) < 5 * mad
    for g in np.r_[t[0], t[1:][np.diff(t) > 0.5]]:
        k &= ~((t >= g) & (t < g + 0.5))
    return t[k], r[k]

def fetch(r):
    done = tdir / f"{r.source_id}.done"
    if done.exists():
        return
    c = SkyCoord(r.ra * u.deg, r.dec * u.deg)
    try:
        secs = [int(s) for s in Tesscut.get_sectors(coordinates=c)["sector"]][:4]
    except Exception as e:  # noqa: BLE001
        (tdir / f"{r.source_id}.err").write_text(str(e)[:200]); return
    got = 0
    for s in secs:
        fn = tdir / f"{r.source_id}_s{s:03d}.txt"
        if fn.exists():
            got += 1; continue
        for k in range(2):
            try:
                hd = Tesscut.get_cutouts(coordinates=c, size=13, sector=s)[0]
                per = 1 / r.f_gaia
                lc = lightcurve(hd, 2.0 if (not ADAPTIVE or per < 0.8) else 2.5 * per)
                if lc is not None:
                    np.savetxt(fn, np.c_[lc[0], lc[1]], fmt="%.6f %.6e")
                got += 1
                break
            except Exception:  # noqa: BLE001
                continue
    done.write_text(f"{len(secs)} sectors, {got} fetched")
    print("fetched", r.Name, secs, flush=True)

with ThreadPoolExecutor(threads) as ex:
    list(ex.map(fetch, tb.itertuples()))

def gaia_ephem(sid, f0):
    t, m, e = pnlib.load_gaia(gdir / f"{sid}.csv", "g")
    span = t.max() - t.min()
    def fit(f):
        w = 1 / e**2
        A = np.c_[np.ones_like(t), np.cos(2*np.pi*f*t), np.sin(2*np.pi*f*t)]
        c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None)
        return c, float(np.sum(w * (m - A @ c) ** 2))
    grid = f0 + np.linspace(-0.6, 0.6, 2401) / span
    chi = np.array([fit(f)[1] for f in grid])
    i = int(np.argmin(chi)); fb = grid[i]
    scale = max(1.0, chi[i] / (len(t) - 3))
    inside = grid[chi <= chi[i] + scale]
    ferr = (inside.max() - inside.min()) / 2
    c, _ = fit(fb)
    phi = (np.arctan2(-c[2], -c[1]) / (2*np.pi)) % 1.0          # phase of max light at t=0 (Gaia time zero)
    tmid = np.median(t); t0 = (np.round(tmid * fb - phi) + phi) / fb
    return fb, ferr, t0 + pnlib.GAIA_T0                          # BJD of a maximum near mid-baseline

rows = []
for r in tb.itertuples():
    row = dict(source_id=r.source_id, Name=r.Name, status=r.status, P_gaia=1 / r.f_gaia, G=r.phot_g_mean_mag, Rel=r.Rel, dec=r.dec)
    files = sorted(tdir.glob(f"{r.source_id}_s*.txt"))
    if not files:
        row["note"] = "no TESS light curve"; rows.append(row); continue
    fb, ferr, t0 = gaia_ephem(r.source_id, r.f_gaia)
    T0 = t0 - 2457000.0
    rng = np.random.default_rng(int(r.source_id % 2**32))
    ctrl_f = []
    lo, hi, excl = (0.7 * fb, 1.3 * fb, 0.1) if fb > 0.5 else (0.5 * fb, 2.0 * fb, 0.04)   # see Amendment 4, correction
    while len(ctrl_f) < 1000:
        f = rng.uniform(lo, hi)
        if abs(f - fb) >= excl:
            ctrl_f.append(f)
    ctrl_f = np.array(ctrl_f)
    npass = 0; det = []
    for fn in files:
        t, x = np.loadtxt(fn, unpack=True)
        if len(t) < 200:
            continue
        ls = LombScargle(t, x)
        real = float(ls.power(np.array([fb]))[0])
        p = (1 + int(np.sum(ls.power(ctrl_f) >= real))) / 1001
        A = np.c_[np.ones_like(t), np.cos(2*np.pi*fb*(t - T0)), np.sin(2*np.pi*fb*(t - T0))]
        c, *_ = np.linalg.lstsq(A, x, rcond=None)
        amp = float(np.hypot(c[1], c[2])); ph = float(np.arctan2(c[2], c[1]) / (2*np.pi)); off = ((ph + 0.5) % 1) - 0.5
        perr = float(np.std(x - A @ c) / max(amp, 1e-9) * np.sqrt(2 / len(t)) / (2*np.pi))
        drift = float(ferr * abs(np.median(t) - T0))
        okp = (p <= 0.005) and (abs(off) <= 0.1 + 3 * np.hypot(perr, drift))
        npass += int(okp)
        det.append(f"S{fn.stem[-3:]}:p={p:.3f},amp={1e3*amp:.2f}ppt,dphi={off:+.3f}+/-{np.hypot(perr, drift):.3f}")
    row.update(n_sectors=len(det), n_sectors_pass=npass, f_gaia_fit=fb, f_err=ferr, sectors="; ".join(det), tierA3=npass >= 2)
    rows.append(row)
out = pd.DataFrame(rows)
out.to_csv(dst, index=False)
print("tested", int(out.n_sectors.notna().sum()), "| pass:", int(out.tierA3.fillna(False).sum()))
