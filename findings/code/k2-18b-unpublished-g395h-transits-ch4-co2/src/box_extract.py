"""Tool 2 (independent of Eureka!): box extraction straight from MAST rateints.

Steps (FROZEN.md, tool 2):
  1. read SCI/DQ per integration and mid-integration BJD_TDB from INT_TIMES;
  2. mask DO_NOT_USE pixels and 5-sigma temporal outliers (replaced by the per-pixel time median);
  3. per-column background = median of rows >= BG_HW px from the trace, subtracted per integration (1/f);
  4. trace centre per column from the median frame, smoothed with a cubic in x;
  5. box sum within +-HW px with fractional edge pixels;
  6. bin columns into the same 0.02 um channels as tool 1.
The only thing shared with tool 1 is the column->wavelength map (from jwst assign_wcs via Eureka S3).

Usage: python src/box_extract.py <visit> <det> <wave_map.npy> [--hw 4] [--bghw 7]
Writes runs/<visit>/<det>/box_hw<hw>/lc.npz with time, wave_lo/hi, flux[nch, nint], err, white.
"""
import argparse, glob, os
import numpy as np
from astropy.io import fits

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHANNELS = {"nrs1": (2.87, 3.71), "nrs2": (3.82, 5.17)}
BIN = 0.02


def load(visit, det):
    files = sorted(glob.glob(os.path.join(ROOT, "data", visit, det, "*_rateints.fits")))
    sci, dq, err, t = [], [], [], []
    for f in files:
        with fits.open(f) as h:
            sci.append(h["SCI"].data.astype(np.float32))
            dq.append(h["DQ"].data)
            err.append(h["ERR"].data.astype(np.float32))
            it = h["INT_TIMES"].data
            n0 = h[0].header["INTSTART"]; n1 = h[0].header["INTEND"]
            sel = (it["integration_number"] >= n0) & (it["integration_number"] <= n1)
            t.append(it["int_mid_BJD_TDB"][sel])
    return np.concatenate(sci), np.concatenate(dq), np.concatenate(err), np.concatenate(t)


def clean(sci, dq):
    bad = (dq & 1).astype(bool) | ~np.isfinite(sci)
    s = np.where(bad, np.nan, sci)
    med = np.nanmedian(s, axis=0)
    mad = 1.4826 * np.nanmedian(np.abs(s - med), axis=0)
    out = np.abs(s - med) > 5 * mad
    bad |= out
    s = np.where(bad, med[None], s)
    return s, bad


def trace(medframe, x0, x1):
    ny, nx = medframe.shape
    y = np.arange(ny)
    xs = np.arange(x0, x1)
    cen = []
    for x in xs:
        c = np.clip(medframe[:, x], 0, None)
        cen.append(np.sum(c * y) / max(np.sum(c), 1e-9))
    cen = np.array(cen)
    good = np.isfinite(cen)
    p = np.polyfit(xs[good], cen[good], 3)
    for _ in range(3):  # iterative clip
        r = cen - np.polyval(p, xs)
        good &= np.abs(r) < 3 * np.nanstd(r[good])
        p = np.polyfit(xs[good], cen[good], 3)
    return np.polyval(p, np.arange(nx))


def extract(s, yc, hw, bghw):
    nint, ny, nx = s.shape
    y = np.arange(ny)[:, None]
    dist = np.abs(y - yc[None, :])                       # (ny, nx)
    bgmask = dist >= bghw
    bg = np.nanmedian(np.where(bgmask[None], s, np.nan), axis=1)   # (nint, nx)
    s = s - bg[:, None, :]
    w = np.clip(hw + 0.5 - dist, 0, 1)                    # fractional box weights
    flux = np.nansum(s * w[None], axis=1)                 # (nint, nx)
    return flux, bg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("visit"); ap.add_argument("det"); ap.add_argument("wave_map")
    ap.add_argument("--hw", type=float, default=4); ap.add_argument("--bghw", type=float, default=7)
    a = ap.parse_args()
    sci, dq, err, t = load(a.visit, a.det)
    s, bad = clean(sci, dq)
    wave = np.load(a.wave_map)                            # per-column wavelength (um), nan where none
    lo, hi = CHANNELS[a.det]
    cols = np.where(np.isfinite(wave) & (wave >= lo) & (wave <= hi))[0]
    yc = trace(np.nanmedian(s, axis=0), cols.min(), cols.max() + 1)
    flux, bg = extract(s, yc, a.hw, a.bghw)
    nch = int(round((hi - lo) / BIN))
    edges = np.linspace(lo, hi, nch + 1)
    F = np.full((nch, len(t)), np.nan); E = np.full_like(F, np.nan)
    for i in range(nch):
        c = cols[(wave[cols] >= edges[i]) & (wave[cols] < edges[i + 1])]
        if len(c) == 0:
            continue
        f = np.nansum(flux[:, c], axis=1)
        F[i] = f / np.nanmedian(f)
        # empirical point-to-point scatter as the per-point error
        E[i] = np.nanstd(np.diff(F[i])) / np.sqrt(2)
    white = np.nansum(flux[:, cols], axis=1)
    white /= np.nanmedian(white)
    out = os.path.join(ROOT, "runs", a.visit, a.det, f"box_hw{a.hw:g}")
    os.makedirs(out, exist_ok=True)
    np.savez(os.path.join(out, "lc.npz"), time=t, wave_lo=edges[:-1], wave_hi=edges[1:],
             flux=F, err=E, white=white, trace=yc, frac_bad=bad.mean())
    print("wrote", out, "nint", len(t), "nch", nch, "bad frac", round(float(bad.mean()), 4))


if __name__ == "__main__":
    main()
