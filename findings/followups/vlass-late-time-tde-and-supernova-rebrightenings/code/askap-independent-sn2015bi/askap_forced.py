"""Forced photometry of SN 2015bi in one ASKAP Stokes-I cutout (CASDA image cube 546857, RACS-mid2, 1367.49 MHz, 2024-12-05).

Not run by verify.py. It needs numpy, scipy and astropy, plus the FITS cutout, which is not redistributed here.
Get it from the CSIRO ASKAP Science Data Archive (CASDA) cutout service: image cube 546857, Stokes I,
5 arcmin radius around RA 218.06368, Dec +26.32540 (J2000). A free CASDA account is needed to request cutouts.

Method (the same estimator that produced askap_measurements.csv):
  * fixed-position fit: S * restoring_beam + constant, least squares over pixels within one BMAJ of the target;
  * sigma: robust (MAD) scatter of the same fit at up to 300 source-free positions 60-180 arcsec from the target
    (positions whose 29 x 29-pixel square, +/-int(2 BMAJ/pixel) = +/-14 pixels, holds any |pixel| above 4 x the scaled
    annulus MAD are skipped), so it includes correlated noise
    and confusion, not only thermal noise;
  * free fit (S, constant, x0, y0 within one BMAJ) for the centroid offset.
Point-source assumption: for an unresolved source the fitted peak in mJy/beam equals the flux density in mJy.
The noise positions are drawn with numpy seed 42. In the original run several cutouts were measured in sequence,
so a run on this cutout alone draws different positions and sigma can differ in the second decimal.

Usage: python3 askap_forced.py <cutout.fits>
"""
import sys
import numpy as np
from scipy.optimize import least_squares
from astropy.io import fits
from astropy.wcs import WCS

RA, DEC = 218.06368, 26.32540          # target position used in the original run (J2000, deg)
VLASS_3GHZ_MJY = 1.38                   # our own VLASS 3 GHz value (mean of epochs 3.1 and 4.1, rounded) used for the two-point index


def beam_kernel(h, dx, dy):
    """Unit-peak elliptical Gaussian restoring beam at pixel offsets (dx, dy); BPA east of north; +x west, +y north."""
    pix = abs(h["CDELT2"]) * 3600
    fa, fb, pa = h["BMAJ"] * 3600 / pix, h["BMIN"] * 3600 / pix, np.deg2rad(h["BPA"])
    sa, sb = fa / 2.3548, fb / 2.3548
    e, n = -dx, dy
    u = e * np.sin(pa) + n * np.cos(pa)
    v = e * np.cos(pa) - n * np.sin(pa)
    return np.exp(-0.5 * ((u / sa) ** 2 + (v / sb) ** 2))


def fit_fixed(img, h, x0, y0, R):
    yy, xx = np.mgrid[int(y0 - R) - 1:int(y0 + R) + 2, int(x0 - R) - 1:int(x0 + R) + 2]
    ok = (yy >= 0) & (xx >= 0) & (yy < img.shape[0]) & (xx < img.shape[1])
    yy, xx = yy[ok], xx[ok]
    m = np.hypot(xx - x0, yy - y0) <= R
    yy, xx = yy[m], xx[m]
    d = img[yy, xx]
    g = np.isfinite(d)
    if g.sum() < 10:
        return np.nan, np.nan
    A = np.c_[beam_kernel(h, xx[g] - x0, yy[g] - y0), np.ones(g.sum())]
    s, b = np.linalg.lstsq(A, d[g], rcond=None)[0]
    return s, b


def fit_free(img, h, x0, y0, R, lim):
    yy, xx = np.mgrid[int(y0 - R - lim) - 1:int(y0 + R + lim) + 2, int(x0 - R - lim) - 1:int(x0 + R + lim) + 2]
    ok = (yy >= 0) & (xx >= 0) & (yy < img.shape[0]) & (xx < img.shape[1])
    yy, xx = yy[ok], xx[ok]
    m = (np.hypot(xx - x0, yy - y0) <= R + lim) & np.isfinite(img[yy, xx])
    yy, xx = yy[m], xx[m]
    d = img[yy, xx]
    s0, b0 = fit_fixed(img, h, x0, y0, R)
    f = lambda p: (p[0] * beam_kernel(h, xx - p[2], yy - p[3]) + p[1] - d) * (np.hypot(xx - p[2], yy - p[3]) <= R)
    r = least_squares(f, [max(s0, 1e-5), b0, x0, y0], bounds=([-1, -1, x0 - lim, y0 - lim], [1, 1, x0 + lim, y0 + lim]))
    return r.x


def main(path):
    rng = np.random.default_rng(42)
    with fits.open(path) as hl:
        h = hl[0].header
        img = np.asarray(hl[0].data, float).squeeze()
    w = WCS(h).celestial
    x, y = map(float, w.world_to_pixel_values(RA, DEC))
    pix = abs(h["CDELT2"]) * 3600
    R = h["BMAJ"] * 3600 / pix
    yy, xx = np.mgrid[:img.shape[0], :img.shape[1]]
    rr = np.hypot(xx - x, yy - y) * pix
    ann = img[(rr > 60) & (rr < 180) & np.isfinite(img)]
    mad = 1.4826 * np.median(np.abs(ann - np.median(ann)))
    hot = np.abs(img) > 4 * mad
    cand = np.argwhere((rr > 60) & (rr < 180) & np.isfinite(img))
    S_r = []
    for k in rng.permutation(len(cand)):
        cy, cx = cand[k]
        sl = (slice(max(0, cy - int(2 * R)), cy + int(2 * R) + 1), slice(max(0, cx - int(2 * R)), cx + int(2 * R) + 1))
        if hot[sl].any() or not np.isfinite(img[sl]).all():
            continue
        S_r.append(fit_fixed(img, h, cx, cy, R)[0])
        if len(S_r) >= 300:
            break
    S_r = np.array(S_r)
    sig = 1.4826 * np.median(np.abs(S_r - np.median(S_r)))
    s, b = fit_fixed(img, h, x, y, R)
    sf, bf, xf, yf = fit_free(img, h, x, y, R, R)
    nu = h["CRVAL3"] / 1e6
    print(f"date {h['DATE-OBS']}  freq {nu:.2f} MHz  beam {h['BMAJ']*3600:.1f}x{h['BMIN']*3600:.1f} arcsec PA {h['BPA']:.2f}")
    print(f"S_fixed {s*1e3:.3f} mJy  sigma {sig*1e3:.3f} mJy (from {len(S_r)} empty positions)  S/N {s/sig:.1f}")
    print(f"annulus pixel rms (MAD) {mad*1e3:.3f} mJy/beam  fitted constant {b*1e3:.3f} mJy/beam")
    print(f"free fit S {sf*1e3:.3f} mJy  centroid offset {np.hypot(xf-x, yf-y)*pix:.2f} arcsec")
    print(f"two-point index vs VLASS 3 GHz {VLASS_3GHZ_MJY} mJy: {np.log(s*1e3/VLASS_3GHZ_MJY)/np.log(nu/3000):.3f}")


if __name__ == "__main__":
    main(sys.argv[1])
