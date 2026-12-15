"""Shared code: load light curves, clean them, find periodogram peaks, apply the frozen match rule.

All numbers here implement PREREGISTRATION.md. Do not tune them after looking at results.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle

FMIN = 1.0 / 30.0  # cycles/day
FMAX = 24.0
OVERSAMPLE = 10
NPEAK = 3
PEAK_SEP = 0.01  # cycles/day
MIN_GAIA = 30
MIN_ZTF = 50
MIN_ZTF_OID = 20
TOL = 0.001  # cycles/day
FAP_BOTH = 1e-2
FAP_ONE = 1e-4
GAIA_T0 = 2455197.5  # Gaia obs_time zero point (BJD, TCB)


def clip(t, m, e, nsig=5.0):
    med = np.median(m)
    mad = 1.4826 * np.median(np.abs(m - med))
    if mad <= 0:
        return t, m, e
    k = np.abs(m - med) < nsig * mad
    return t[k], m[k], e[k]


def load_gaia(path, band="g", do_clip=True):
    """Return t (days since GAIA_T0), mag, mag error for one Gaia band."""
    d = pd.read_csv(path)
    f = d[f"{band}_flux"].to_numpy(float)
    fe = d[f"{band}_flux_error"].to_numpy(float)
    t = d[f"{band}_obs_time"].to_numpy(float)
    m = d[f"{band}_mag"].to_numpy(float)
    ok = np.isfinite(f) & np.isfinite(fe) & np.isfinite(t) & np.isfinite(m) & (fe > 0)
    ok &= np.where(ok, f / np.where(fe > 0, fe, 1), 0) >= 5
    t, m, e = t[ok], m[ok], 1.0857 * fe[ok] / f[ok]
    o = np.argsort(t)
    t, m, e = t[o], m[o], e[o]
    if do_clip and len(t):
        t, m, e = clip(t, m, e)
    return t, m, e


def load_ztf(path, do_clip=True):
    """Return {band: (t, mag, err)} with t in days since GAIA_T0 (HJD based)."""
    d = pd.read_csv(path)
    d = d[d["catflags"] == 0]
    out = {}
    for band, code in (("g", "zg"), ("r", "zr")):
        b = d[d["filtercode"] == code]
        ts, ms, es = [], [], []
        for _, o in b.groupby("oid"):
            if len(o) < MIN_ZTF_OID:
                continue
            mm = o["mag"].to_numpy(float)
            ts.append(o["hjd"].to_numpy(float) - GAIA_T0)
            ms.append(mm - np.median(mm))
            es.append(o["magerr"].to_numpy(float))
        if not ts:
            continue
        t, m, e = np.concatenate(ts), np.concatenate(ms), np.concatenate(es)
        ok = np.isfinite(t) & np.isfinite(m) & np.isfinite(e) & (e > 0)
        t, m, e = t[ok], m[ok], e[ok]
        o = np.argsort(t)
        t, m, e = t[o], m[o], e[o]
        if do_clip and len(t):
            t, m, e = clip(t, m, e)
        out[band] = (t, m, e)
    return out


def freq_grid(t):
    span = t.max() - t.min()
    df = 1.0 / (OVERSAMPLE * span)
    return np.arange(FMIN, FMAX, df)


def gls_power(t, m, e, freq, eps=1e-9, nthreads=0):
    """Generalised Lomb-Scargle power (floating mean, weighted) on a regular grid.

    Same quantity as astropy LombScargle(fit_mean=True).power(method="fast")
    (checked to 1e-10), computed with non-uniform FFTs so shuffles are cheap.
    """
    import finufft

    nf = len(freq) + (len(freq) % 2)  # even number of modes; any extra one is dropped
    df = float(freq[1] - freq[0])
    fc = float(freq[0]) + (nf // 2) * df  # centre frequency: modes run -nf/2 .. nf/2-1
    w = 1.0 / e**2
    w = w / w.sum()
    y = m - np.sum(w * m)
    tt = t - t.min()
    x = 2 * np.pi * df * tt

    def tsum(c, scale):
        xx = (scale * x) % (2 * np.pi)
        cj = (c * np.exp(2j * np.pi * scale * fc * tt)).astype(np.complex128)
        return finufft.nufft1d1(xx, cj, nf, isign=1, eps=eps, nthreads=nthreads)

    s1 = tsum(w, 1)
    y1 = tsum(w * y, 1)
    s2 = tsum(w, 2)
    c, sn = s1.real, s1.imag
    yc, ys = y1.real, y1.imag
    yy = np.sum(w * y * y)
    cc = 0.5 * (1 + s2.real) - c * c
    ss = 0.5 * (1 - s2.real) - sn * sn
    cs = 0.5 * s2.imag - c * sn
    d = cc * ss - cs * cs
    with np.errstate(divide="ignore", invalid="ignore"):
        p = (ss * yc**2 + cc * ys**2 - 2 * cs * yc * ys) / (yy * d)
    return p[: len(freq)]


def periodogram(t, m, e, freq=None):
    ls = LombScargle(t, m, e, fit_mean=True, center_data=True)  # used for the Baluev formula only
    if freq is None:
        freq = freq_grid(t)
    p = gls_power(t, m, e, freq)
    return ls, freq, p


def top_peaks(t, m, e, npeak=NPEAK):
    """Top peaks as list of (freq, power, baluev_fap)."""
    ls, freq, p = periodogram(t, m, e)
    p = np.nan_to_num(p, nan=0.0, posinf=0.0, neginf=0.0)
    p[(p < 0) | (p >= 1.0)] = 0.0  # numerical junk where the design matrix is singular
    work = p.copy()
    out = []
    for _ in range(npeak):
        i = int(np.argmax(work))
        pw = float(p[i])
        if pw <= 0:
            break
        fap = float(
            ls.false_alarm_probability(
                min(pw, 0.999999), method="baluev", minimum_frequency=FMIN, maximum_frequency=FMAX
            )
        )
        out.append((float(freq[i]), pw, fap))
        work[np.abs(freq - freq[i]) < PEAK_SEP] = 0.0
    return out


def max_power(t, m, e, freq, eps=1e-6, nthreads=1):
    p = gls_power(t, m, e, freq, eps=eps, nthreads=nthreads)
    p = p[np.isfinite(p) & (p < 1.0)]
    return float(p.max())


def permutation_fap(t, m, e, nperm=1000, seed=0, stop_after=20):
    """Fraction of shuffles whose highest peak beats the real one (full frequency range).

    (magnitude, error) pairs are shuffled together over the fixed time stamps.
    Stops early once `stop_after` shuffles have beaten the real peak: the FAP is
    then already above 1e-2 for nperm = 1000.
    """
    rng = np.random.default_rng(seed)
    freq = freq_grid(t)
    real = max_power(t, m, e, freq)
    n = 0
    done = 0
    for _ in range(nperm):
        k = rng.permutation(len(m))
        done += 1
        if max_power(t, m[k], e[k], freq) >= real:
            n += 1
            if n >= stop_after:
                break
    return (n + 1) / (done + 1)


def match_peaks(gaia_peaks, ztf_peaks):
    """Apply rules 1-3. Returns list of dicts for every passing pair."""
    hits = []
    for fg, pg, ag in gaia_peaks:
        for fz, pz, az in ztf_peaks:
            for k in (1.0, 2.0, 0.5):
                if abs(fg - k * fz) < TOL * max(1.0, k):
                    if ag < FAP_BOTH and az < FAP_BOTH and min(ag, az) < FAP_ONE:
                        hits.append(
                            dict(f_gaia=fg, f_ztf=fz, k=k, pow_gaia=pg, pow_ztf=pz, fap_gaia=ag, fap_ztf=az)
                        )
    return hits
