"""Empirical null for the TESS test (Amendments 3 and 4): each star's TESS light curves are tested with the
Gaia frequency and ephemeris of a different star of similar period. Any pass is a false pass.
Stars are sorted by Gaia frequency; star i gets the ephemeris of star i+k (k = 1..K, cyclic). A pairing is skipped
when the two frequencies differ by less than the test's own exclusion width or sit near a 2:1 ratio.
The statistic, control frequencies, p-value and phase rule are those of 25_tierA3_tess.py.
Usage: uv run --project ../pn-binaries python -I scripts/h14_a3_null.py results/tierA3_tess.csv data/gaia_epoch data/tess results/a3_null.csv [K]
"""
import sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "pn-binaries/scripts"))
import numpy as np, pandas as pd
from astropy.timeseries import LombScargle
import pnlib

GDIR, TDIR = None, None

def ephem(sid, fb):
    t, m, e = pnlib.load_gaia(GDIR / f"{sid}.csv", "g")
    w = 1 / e**2
    A = np.c_[np.ones_like(t), np.cos(2*np.pi*fb*t), np.sin(2*np.pi*fb*t)]
    c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None)
    phi = (np.arctan2(-c[2], -c[1]) / (2*np.pi)) % 1.0
    tmid = np.median(t)
    return (np.round(tmid * fb - phi) + phi) / fb + pnlib.GAIA_T0 - 2457000.0

def test(a):
    lc_sid, eph_sid, fb, ferr, T0 = a
    rng = np.random.default_rng(int(eph_sid % 2**32))
    lo, hi, excl = (0.7 * fb, 1.3 * fb, 0.1) if fb > 0.5 else (0.5 * fb, 2.0 * fb, 0.04)
    ctrl = []
    while len(ctrl) < 1000:
        f = rng.uniform(lo, hi)
        if abs(f - fb) >= excl:
            ctrl.append(f)
    ctrl = np.array(ctrl); npass = nsec = np5 = 0
    for fn in sorted(TDIR.glob(f"{lc_sid}_s*.txt")):
        t, x = np.loadtxt(fn, unpack=True)
        if len(t) < 200:
            continue
        ls = LombScargle(t, x)
        real = float(ls.power(np.array([fb]))[0])
        p = (1 + int(np.sum(ls.power(ctrl) >= real))) / 1001
        A = np.c_[np.ones_like(t), np.cos(2*np.pi*fb*(t - T0)), np.sin(2*np.pi*fb*(t - T0))]
        c, *_ = np.linalg.lstsq(A, x, rcond=None)
        amp = float(np.hypot(c[1], c[2])); ph = float(np.arctan2(c[2], c[1]) / (2*np.pi)); off = ((ph + 0.5) % 1) - 0.5
        perr = float(np.std(x - A @ c) / max(amp, 1e-9) * np.sqrt(2 / len(t)) / (2*np.pi))
        drift = float(ferr * abs(np.median(t) - T0))
        nsec += 1; np5 += int(p <= 0.005)
        npass += int((p <= 0.005) and (abs(off) <= 0.1 + 3 * np.hypot(perr, drift)))
    return dict(lc=lc_sid, eph=eph_sid, f=fb, n_sectors=nsec, n_p_only=np5, n_pass=npass)

def init(g, t):
    global GDIR, TDIR
    GDIR, TDIR = Path(g), Path(t)

if __name__ == "__main__":
    a = pd.read_csv(sys.argv[1], dtype={"source_id": "int64"})
    a = a[a.n_sectors.notna()].sort_values("f_gaia_fit").reset_index(drop=True)
    init(sys.argv[2], sys.argv[3])
    K = int(sys.argv[5]) if len(sys.argv) > 5 else 10
    a["T0"] = [ephem(int(r.source_id), float(r.f_gaia_fit)) for r in a.itertuples()]
    jobs = [(int(r.source_id), int(r.source_id), float(r.f_gaia_fit), float(r.f_err), float(r.T0)) for r in a.itertuples()]
    kind = ["real"] * len(jobs)
    n = len(a)
    for k in range(1, K + 1):
        for i in range(n):
            r, s = a.iloc[i], a.iloc[(i + k) % n]
            fi, fj = r.f_gaia_fit, s.f_gaia_fit
            excl = 0.1 if fj > 0.5 else 0.04
            ratio = fj / fi
            if abs(fj - fi) < excl or min(abs(ratio - x) / x for x in (0.5, 2.0)) < 0.02:
                continue
            jobs.append((int(r.source_id), int(s.source_id), float(fj), float(s.f_err), float(s.T0))); kind.append(f"null{k}")
    with Pool(12, initializer=init, initargs=(sys.argv[2], sys.argv[3])) as pool:
        res = pool.map(test, jobs, chunksize=20)
    out = pd.DataFrame(res); out["kind"] = kind
    out.to_csv(sys.argv[4], index=False)
    real = out[out.kind == "real"]; nul = out[out.kind != "real"]
    print("real pairing: tested", len(real), "| pass (>=2 sectors):", int((real.n_pass >= 2).sum()))
    print("null pairings: tested", len(nul), "| pass (>=2 sectors):", int((nul.n_pass >= 2).sum()), "| p-rule only, >=2 sectors:", int((nul.n_p_only >= 2).sum()),
          "| >=1 sector passing:", int((nul.n_pass >= 1).sum()))
    print(nul.groupby("kind").agg(n=("n_pass", "size"), passes=("n_pass", lambda x: int((x >= 2).sum()))).T.to_string())
    print(nul[nul.n_pass >= 2].to_string(index=False))
