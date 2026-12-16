"""Per-epoch timing for every sample system (rules in etv/PREREGISTRATION_ETV.md).

Usage: uv run python -I etv/scripts/e03_timing.py [sample csv] [out prefix] [nproc]
Optional environment-free injection: pass a 4th argument "inject:<c>" where c is a quadratic O-C
coefficient in cycles/day^2; time stamps are then warped before the pipeline runs (used by e05).

Outputs <prefix>_epochs.csv and <prefix>_periods.csv. Times are BTJD (BJD_TDB - 2457000).
"""
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import pnlib  # noqa: E402

L_B = 1.550519768e-8
DGRID = np.arange(-0.25, 0.25001, 0.0005)
INJECT = 0.0
TREF = 1500.0  # BTJD reference for injected drifts (2019.0)


def load_series(sid, period):
    """Return {survey_band: (t_btjd, y, err)}."""
    out = {}
    gp = ROOT / "data/gaia_epoch" / f"{sid}.csv"
    if gp.exists():
        t, m, e = pnlib.load_gaia(gp, "g")
        jd = t + pnlib.GAIA_T0
        jd_tdb = jd - L_B * (jd - 2443144.5003725) - 6.55e-5 / 86400.0   # TCB -> TDB
        out["gaia_g"] = (jd_tdb - 2457000.0, m, e)
    zp = ROOT / "data/ztf" / f"{sid}.csv"
    if zp.exists():
        for b, (t, m, e) in pnlib.load_ztf(zp).items():
            out[f"ztf_{b}"] = (t + pnlib.GAIA_T0 - 2457000.0, m, e)
    ts, ys, secs = [], [], []
    for fn in sorted((ROOT / "data/tess_etv").glob(f"{sid}_s*.txt")):
        d = np.loadtxt(fn)
        if d.ndim == 2 and len(d) >= 300:
            ts.append(d[:, 0]); ys.append(d[:, 1]); secs.append(np.full(len(d), int(fn.stem[-3:])))
    if ts:
        out["tess"] = (np.concatenate(ts), np.concatenate(ys), None, np.concatenate(secs))
    return out


def warp(t):
    """Injected quadratic O-C: events arrive later by c*(t-TREF)^2 cycles -> shift observation times."""
    return t


def chunks(name, series):
    if name == "tess":
        t, y, _, sec = series
        for s in np.unique(sec):
            k = sec == s
            if k.sum() >= 300:
                err = np.full(k.sum(), 1.4826 * np.median(np.abs(y[k] - np.median(y[k]))) + 1e-9)
                yield f"S{s}", t[k], y[k], err
    elif name == "gaia_g":
        t, y, e = series
        n = min(4, len(t) // 15)
        if n >= 1:
            for i, idx in enumerate(np.array_split(np.arange(len(t)), n)):
                yield f"G{i + 1}", t[idx], y[idx], e[idx]
    else:
        t, y, e = series
        cuts = np.r_[0, np.where(np.diff(t) > 60)[0] + 1, len(t)]
        for i in range(len(cuts) - 1):
            sl = slice(cuts[i], cuts[i + 1])
            if cuts[i + 1] - cuts[i] >= 25:
                yield f"Z{i + 1}", t[sl], y[sl], e[sl]


def template(t, y, e, f):
    w = np.ones_like(t) if e is None else 1 / e**2
    ph = 2 * np.pi * f * t
    A = np.c_[np.ones_like(t), np.cos(ph), np.sin(ph), np.cos(2 * ph), np.sin(2 * ph)]
    c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)
    return c[1:]


def tval(coef, f, t, delta):
    ph = 2 * np.pi * (f * t + delta)
    return coef[0] * np.cos(ph) + coef[1] * np.sin(ph) + coef[2] * np.cos(2 * ph) + coef[3] * np.sin(2 * ph)


def fit_epoch(coef, f, t, y, e):
    w = 1 / e**2
    sw, swy = w.sum(), (w * y).sum()
    chi = np.empty(len(DGRID)); sc = np.empty(len(DGRID))
    for i, d in enumerate(DGRID):
        T = tval(coef, f, t, d)
        swT, swTT, swTy = (w * T).sum(), (w * T * T).sum(), (w * T * y).sum()
        det = sw * swTT - swT**2
        s = (sw * swTy - swT * swy) / det
        c = (swy - s * swT) / sw
        chi[i] = np.sum(w * (y - c - s * T) ** 2); sc[i] = s
    i = int(np.argmin(chi))
    if i == 0 or i == len(DGRID) - 1:
        return None
    # parabola refinement
    y0, y1, y2 = chi[i - 1], chi[i], chi[i + 1]
    den = y0 - 2 * y1 + y2
    d_best = DGRID[i] + 0.5 * (y0 - y2) / den * (DGRID[1] - DGRID[0]) if den > 0 else DGRID[i]
    red = max(chi[i] / max(1, len(t) - 3), 1e-12)
    inside = DGRID[chi <= chi[i] + red]
    err = max((inside.max() - inside.min()) / 2, (DGRID[1] - DGRID[0]) / 2)
    return d_best, err, float(sc[i]), float(red)


def one(args):
    sid, name, f0, period, inject = args
    series = load_series(sid, period)
    if inject != 0.0:
        # an event that should happen at t happens at t + c*(t-TREF)^2/f : shift time stamps the same way
        for k, v in list(series.items()):
            t = v[0]
            series[k] = (t + inject * (t - TREF) ** 2 / f0,) + tuple(v[1:])
    f = f0
    rows = []
    for it in range(2):
        rows = []
        for sb, ser in series.items():
            t, y = ser[0], ser[1]
            e = ser[2]
            if len(t) < 15:
                continue
            coef = template(t, y, e, f)
            for label, tc, yc, ec in chunks(sb, ser):
                r = fit_epoch(coef, f, tc, yc, ec)
                if r is None:
                    continue
                d, err, s, red = r
                w = 1 / ec**2
                rows.append(dict(source_id=sid, Name=name, survey=sb, epoch=label, t_mid=float(np.sum(w * tc) / w.sum()), n=len(tc),
                                 oc_cycles=-d, err_cycles=err, scale=s, red_chi2=red, kept=bool(err < 0.03 and 0.3 < s < 3)))
        k = [r for r in rows if r["kept"]]
        if it == 0 and len(k) >= 3:
            d = pd.DataFrame(k)
            D = pd.get_dummies(d.survey).to_numpy(float)
            tau = d.t_mid.to_numpy() - d.t_mid.mean()
            A = np.c_[D, tau]; w = 1 / d.err_cycles.to_numpy() ** 2
            c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], d.oc_cycles.to_numpy() * np.sqrt(w), rcond=None)
            if (d.t_mid.max() - d.t_mid.min()) > 365:
                f = f - c[-1]          # O-C slope b (cycles/day): f_true = f - b
    return rows, dict(source_id=sid, Name=name, f_start=f0, f_final=f, period_final=1 / f)


if __name__ == "__main__":
    sample = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "etv/sample.csv")
    prefix = sys.argv[2] if len(sys.argv) > 2 else str(ROOT / "etv/results/timing")
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    inj = float(sys.argv[4].split(":")[1]) if len(sys.argv) > 4 else 0.0
    s = pd.read_csv(sample, dtype={"source_id": "int64"})
    jobs = [(int(r.source_id), r.Name, float(r.freq), float(r.period), inj) for r in s.itertuples()]
    with Pool(nproc) as pool:
        res = pool.map(one, jobs)
    ep = pd.DataFrame([x for r, _ in res for x in r])
    ep.to_csv(prefix + "_epochs.csv", index=False)
    pd.DataFrame([p for _, p in res]).to_csv(prefix + "_periods.csv", index=False)
    print("systems", len(res), "| epochs", len(ep), "| kept", int(ep.kept.sum()))
