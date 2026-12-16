"""Two-component fit of the ASKAP image around SN 2015bi: one restoring beam at the radio (VLASS) position plus one
at a second position (the host nucleus, or a neighbouring galaxy), plus a constant, fitted by linear least squares
to the pixels within one BMAJ (14.6 arcsec) of the VLASS position. Point sources are assumed (peak in mJy/beam = flux
in mJy). Errors and the correlation between the two amplitudes come from the same fit with the same pair geometry
translated to up to 300 source-free positions 60-180 arcsec away (MAD-scaled). Also prints the residual rms of
single-component fits at each position. Not run by verify.py; needs numpy, astropy and the CASDA cutout (cube 546857).
Usage: python3 two_component_fit.py <cutout.fits>"""
import sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

VLASS = (218.06368076967928, 26.325481469074376)
SECOND = {"VV 839 nucleus proxy (NED preferred; WISE position)": (218.0631366, 26.3263715),
          "VV 839 nucleus proxy (our host query centre)": (218.063108, 26.326498),
          "SDSS J143215.49+261927.0 (galaxy)": (218.064549, 26.324193)}


def beam(h, dx, dy):
    pix = abs(h["CDELT2"]) * 3600
    sa, sb, pa = h["BMAJ"] * 3600 / pix / 2.3548, h["BMIN"] * 3600 / pix / 2.3548, np.deg2rad(h["BPA"])
    e, n = -dx, dy
    u = e * np.sin(pa) + n * np.cos(pa)
    v = e * np.cos(pa) - n * np.sin(pa)
    return np.exp(-0.5 * ((u / sa) ** 2 + (v / sb) ** 2))


def fit(img, h, centres, x0, y0, R):
    yy, xx = np.mgrid[int(y0 - R) - 1:int(y0 + R) + 2, int(x0 - R) - 1:int(x0 + R) + 2]
    m = np.hypot(xx - x0, yy - y0) <= R
    yy, xx = yy[m], xx[m]
    d = img[yy, xx]
    A = np.c_[[beam(h, xx - cx, yy - cy) for cx, cy in centres] + [np.ones(len(d))]].T
    p, *_ = np.linalg.lstsq(A, d, rcond=None)
    return p, np.sqrt(np.mean((d - A @ p) ** 2))


def main(path):
    with fits.open(path) as hl:
        h = hl[0].header
        img = np.asarray(hl[0].data, float).squeeze()
    w = WCS(h).celestial
    pix = abs(h["CDELT2"]) * 3600
    R = h["BMAJ"] * 3600 / pix
    xv, yv = map(float, w.world_to_pixel_values(*VLASS))
    yy, xx = np.mgrid[:img.shape[0], :img.shape[1]]
    rr = np.hypot(xx - xv, yy - yv) * pix
    ann = img[(rr > 60) & (rr < 180)]
    mad = 1.4826 * np.median(np.abs(ann - np.median(ann)))
    hot = np.abs(img) > 4 * mad
    cand = np.argwhere((rr > 60) & (rr < 180))
    p1, r1 = fit(img, h, [(xv, yv)], xv, yv, R)
    print(f"single beam at VLASS position: S {p1[0]*1e3:.3f} mJy, const {p1[1]*1e3:.3f}, residual rms {r1*1e3:.3f} mJy/beam")
    print("label,S_vlass_mJy,err_vlass_mJy,S_second_mJy,err_second_mJy,corr,const_mJy_beam,resid_rms_two,resid_rms_second_only,sep_arcsec,n_noise")
    for lab, (ra, dec) in SECOND.items():
        xs, ys = map(float, w.world_to_pixel_values(ra, dec))
        p, r2 = fit(img, h, [(xv, yv), (xs, ys)], xv, yv, R)
        pn, rn = fit(img, h, [(xs, ys)], xv, yv, R)
        rng = np.random.default_rng(42)
        dxs, dys = xs - xv, ys - yv
        pad = int(2 * R + max(abs(dxs), abs(dys))) + 1
        draws = []
        for k in rng.permutation(len(cand)):
            cy, cx = cand[k]
            if cy - pad < 0 or cx - pad < 0 or cy + pad >= img.shape[0] or cx + pad >= img.shape[1]:
                continue
            if hot[cy - pad:cy + pad + 1, cx - pad:cx + pad + 1].any():
                continue
            q, _ = fit(img, h, [(cx, cy), (cx + dxs, cy + dys)], cx, cy, R)
            draws.append(q[:2])
            if len(draws) >= 300:
                break
        D = np.array(draws)
        e1 = 1.4826 * np.median(np.abs(D[:, 0] - np.median(D[:, 0])))
        e2 = 1.4826 * np.median(np.abs(D[:, 1] - np.median(D[:, 1])))
        corr = np.corrcoef(D[:, 0], D[:, 1])[0, 1]
        sep = np.hypot(dxs, dys) * pix
        print(f"{lab},{p[0]*1e3:.3f},{e1*1e3:.3f},{p[1]*1e3:.3f},{e2*1e3:.3f},{corr:.2f},{p[2]*1e3:.3f},{r2*1e3:.3f},{rn*1e3:.3f},{sep:.2f},{len(D)}")


if __name__ == "__main__":
    main(sys.argv[1])
