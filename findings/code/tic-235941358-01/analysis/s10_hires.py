"""Skydex entry, step 10: the archival Keck/HIRES spectra of TIC 235941358 = HIP 96780 = G 261-10 (1997 and 2000).

KOA holds four raw (level 0) frames and no pipeline-extracted spectra (the level-1 directory has only calibration lists).
This script downloads them with the same-night, same-setup calibrations and the other stars observed in the same setup
(used as radial-velocity references), and reduces them here:
  overscan subtraction -> order tracing on the quartz flat -> optimal extraction of the star with sky/scattered light
  from the slit ends -> ThAr extraction along the star's own trace -> 2-D wavelength solution (order number fixed by a
  grating-equation search against the KPNO ThAr atlas, lines from the Palmer & Engleman / Norlen list).
Measurements:
  - barycentric RV per exposure by cross-correlation with a PHOENIX model spectrum (Husser et al. 2013), order by order,
    with the instrumental zero point from telluric O2 lines (ESO SkyCalc transmission model) and checked against the
    other stars of the same night that have Gaia DR3 velocities;
  - line broadening: v sin i scan with the template broadened by rotation (+ optional radial-tangential macroturbulence)
    on top of the instrumental width measured from the telluric lines of the same exposure; SB2 search (second CCF
    peak with an injection test for 4500 K and 3600 K companions, CCF bisector span);
  - Teff/[M/H]/logg sanity: chi-square against a small PHOENIX grid;
  - combination with the Gaia DR4 and CfA RVs: K at the transit period and the s02 long-period companion grid, with the
    HIRES zero point free or tied to Gaia through the reference stars (0.10 km/s per-night systematic floor).
usage (from astro_tess, in this order; run before s06_export.py):
  python -I skydex/tic235941358/s10_hires.py reduce    -> downloads, out/skydex/hires/*.npz (extracted, wavelength-calibrated)
  python -I skydex/tic235941358/s10_hires.py analyse   -> out/skydex/hires.json, out/skydex/hires_rv.csv (about 1.5 h)
  python -I skydex/tic235941358/s10_hires.py combine   -> adds "combined" to out/skydex/hires.json
Downloads go to out/skydex/raw/hires (KOA) and out/skydex/raw/hires_ref (ThAr atlas, PHOENIX, telluric model).
"""
import functools, json, math, sys, time, urllib.request, urllib.parse
from pathlib import Path
import numpy as np
from astropy.io import fits

HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"
RAW = HERE / "raw" / "hires"; REF = HERE / "raw" / "hires_ref"; WORK = HERE / "hires"
for d in (RAW, REF, WORK): d.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "catalog-check-script/0.1"}
GAIN = 2.15          # e-/DN, measured from flat pairs (2.0-2.25 on both nights)
RON = 9.0            # DN, from bias-pair differences (2000)

NIGHTS = {
    "1997": dict(date="19971001", setup="C1 decker (0.86\" x 7.0\"), KV380 filter, red cross-disperser, ECHANGL -0.051, XDANGL -0.152",
                 target=["18609", "18998"], refs={"G92-19": ["17756", "18111"], "G204-49": ["16899", "17312"]},
                 arcs=["04015", "04125", "15907"], flats=["04408", "04514", "04619", "04725"], bias=[]),
    "2000": dict(date="20001130", setup="C2 decker (0.86\" x 14.0\"), OG530 filter, red cross-disperser, ECHANGL -0.106, XDANGL 1.803",
                 target=["16289", "16702"], refs={"G30-34": ["15092", "15453"], "G116-26": ["56454", "56848"], "G114-48": ["57472", "57866"]},
                 arcs=["13435", "13531", "02147", "02465", "58285", "58385"], flats=["02834", "02934", "03033", "03132", "03231"],
                 bias=["60321", "60417", "60513", "60610"]),
}


def koa_id(night, n): return f"HI.{NIGHTS[night]['date']}.{n}"


def download(night, n):
    k = koa_id(night, n); f = RAW / f"{k}.fits"
    if f.exists() and f.stat().st_size > 1e6: return f
    url = ("https://koa.ipac.caltech.edu/cgi-bin/getKOA/nph-getKOA?return_mode=json&filehand=" +
           urllib.parse.quote(f"/koadata4/HIRES/{NIGHTS[night]['date']}/lev0/{k}.fits"))
    for i in range(3):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300).read()
            if data[:6] == b"SIMPLE": f.write_bytes(data); return f
        except Exception as ex:
            print("download retry", k, ex); time.sleep(10)
    raise RuntimeError(f"cannot download {k}")


def load(night, n):
    f = download(night, n)
    with fits.open(f) as h:
        d = h[0].data.astype(float); hd = h[0].header
    os_ = np.nanmedian(d[:, 2080:2295], axis=1)                 # serial overscan, per row
    img = d[:, 21:2069] - os_[:, None]
    return np.nan_to_num(img), hd


# ------------------------------------------------------------------------------------------------ orders and extraction
NX, NY = 2048, 1024
XX = np.arange(NX)


@functools.lru_cache(None)
def master_flat(night):
    return np.median([load(night, n)[0] for n in NIGHTS[night]["flats"]], axis=0)


def order_centres(prof):
    """centres and half-widths of the illuminated slit images in one column profile (50% edges)."""
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    hi = maximum_filter1d(prof, 61); lo = minimum_filter1d(prof, 61)
    on = prof > lo + 0.5 * (hi - lo)
    edges = np.flatnonzero(np.diff(on.astype(int)))
    out = []
    for a, b in zip(edges[:-1], edges[1:]):
        if on[a + 1] and not on[a]:
            # sub-pixel 50% crossings
            def cross(i):
                y0, y1 = prof[i], prof[i + 1]; lev = lo[i] + 0.5 * (hi[i] - lo[i])
                return i + (lev - y0) / (y1 - y0) if y1 != y0 else i + 0.5
            ya, yb = cross(a), cross(b)
            if a > 1 and b < len(prof) - 3 and yb - ya > 6: out.append(((ya + yb) / 2, (yb - ya) / 2))
    return out


def trace_orders(flat, step=32, deg=3):
    xs = np.arange(step // 2, NX - step // 2, step)
    x0 = int(np.argmin(np.abs(xs - 1500)))                    # start right of the CCD blemish near x ~ 1000, y ~ 540
    prof = lambda x: np.median(flat[:, max(0, x - step // 2): x + step // 2], axis=1)
    c0 = order_centres(prof(xs[x0]))
    tr = [{xs[x0]: c} for c in c0]
    for direction in (1, -1):
        cur = [c[0] for c in c0]
        i = x0 + direction
        while 0 <= i < len(xs):
            cs = order_centres(prof(xs[i]))
            if cs:
                yc = np.array([c[0] for c in cs])
                for j, t in enumerate(tr):
                    if cur[j] is None: continue
                    k = int(np.argmin(np.abs(yc - cur[j])))
                    if abs(yc[k] - cur[j]) < 3: t[xs[i]] = cs[k]; cur[j] = yc[k]
            i += direction
    orders = []
    for t in tr:
        x = np.array(sorted(t)); y = np.array([t[v][0] for v in x]); w = np.array([t[v][1] for v in x])
        if len(x) < 0.8 * len(xs): continue
        p = np.polyfit(x, y, deg); res = y - np.polyval(p, x)
        good = np.abs(res) < 5 * np.std(res) + 0.1
        p = np.polyfit(x[good], y[good], deg)
        yc = np.polyval(p, XX); hw = float(np.median(w))
        if yc.min() - hw < 1 or yc.max() + hw > NY - 2: continue          # slit image falls off the chip somewhere
        orders.append(dict(poly=p, hw=hw, rms=float(np.std(y[good] - np.polyval(p, x[good])))))
    orders.sort(key=lambda o: np.polyval(o["poly"], NX // 2))
    return orders


def cutout(img, yc, hw, pad=0):
    """rows yc-hw-pad .. yc+hw+pad around a curved trace -> (ny, NX) array and the row offsets from yc."""
    n = int(np.ceil(hw + pad))
    off = np.arange(-n, n + 1)
    rows = np.round(yc).astype(int)[None, :] + off[:, None]
    frac = (yc - np.round(yc))[None, :]
    sub = np.take_along_axis(img, np.clip(rows, 0, NY - 1), axis=0)
    return sub, off[:, None] - frac        # offset of each pixel centre from the trace centre


def extract_star(img, orders, sky_min=None):
    """optimal (Horne 1986) extraction of a point source in each order; sky + scattered light = linear fit along the slit
    to the pixels away from the star. returns flux, variance, star offset (px from slit centre), FWHM (px), sky (DN/px)."""
    from scipy.ndimage import median_filter
    no = len(orders)
    F = np.zeros((no, NX)); V = np.zeros((no, NX)); OFF = np.zeros(no); FW = np.zeros(no); SKY = np.zeros((no, NX))
    for j, o in enumerate(orders):
        yc = np.polyval(o["poly"], XX); hw = o["hw"] - 1.0          # stay 1 px inside the slit edges
        sub, dy = cutout(img, yc, hw)
        inside = np.abs(dy) <= hw
        # star position and width along the slit from the collapsed profile (median over 128-column chunks)
        cen, wid, xc = [], [], []
        for a in range(0, NX, 128):
            pr = np.median(sub[:, a:a + 128], axis=1); d_ = np.median(dy[:, a:a + 128], axis=1)
            pr = pr - np.percentile(pr, 15)
            if pr.max() <= 0: continue
            m = pr > 0.3 * pr.max()
            c = (pr[m] * d_[m]).sum() / pr[m].sum()
            s2 = (pr[m] * (d_[m] - c) ** 2).sum() / pr[m].sum()
            cen.append(c); wid.append(math.sqrt(max(s2, 0.1))); xc.append(a + 64)
        cen, wid, xc = map(np.array, (cen, wid, xc))
        pc = np.polyfit(xc, cen, 2) if len(xc) > 5 else np.array([0, 0, np.median(cen)])
        sc = np.polyval(pc, XX)                                    # star centre offset vs x
        sig = 1.2 * float(np.median(wid))                          # Gaussian sigma (the 30%-cut second moment underestimates it)
        r = dy - sc[None, :]
        skym = inside & (np.abs(r) > max(3.0 * sig, 3.5))
        # sky: per column linear fit along the slit to the sky pixels, smoothed along x
        sky = np.zeros_like(sub)
        A0 = skym.sum(0); A1 = (skym * dy).sum(0); A2 = (skym * dy * dy).sum(0)
        B0 = (skym * sub).sum(0); B1 = (skym * sub * dy).sum(0)
        det = A0 * A2 - A1 ** 2
        ok = (A0 >= 3) & (det > 0)
        a0 = np.where(ok, (B0 * A2 - B1 * A1) / np.where(ok, det, 1), np.where(A0 > 0, B0 / np.maximum(A0, 1), 0))
        a1 = np.where(ok, (A0 * B1 - A1 * B0) / np.where(ok, det, 1), 0)
        a0 = median_filter(a0, 15, mode="nearest"); a1 = median_filter(a1, 15, mode="nearest")
        sky = a0[None, :] + a1[None, :] * dy
        D = sub - sky
        # spatial profile: empirical, sampled in 0.25-px bins of the distance r from the star centre, per 256-column chunk
        # (built in r, not in cutout rows, because the tilted orders cross pixel rows every ~40 columns)
        star = inside & (np.abs(r) <= max(3.0 * sig, 3.5))
        fbox = np.maximum((D * star).sum(0), 1e-9)
        rb = np.arange(-6, 6.01, 0.25); rc = (rb[:-1] + rb[1:]) / 2
        cx, prof = [], []
        for a in range(0, NX, 256):
            rr = r[:, a:a + 256].ravel(); vv = (D[:, a:a + 256] / fbox[None, a:a + 256]).ravel(); ss = star[:, a:a + 256].ravel()
            k = np.digitize(rr[ss], rb) - 1; ok_ = (k >= 0) & (k < rc.size)
            pr = np.array([np.median(vv[ss][ok_][k[ok_] == i]) if (k[ok_] == i).sum() > 5 else 0.0 for i in range(rc.size)])
            cx.append(a + 128); prof.append(np.clip(pr, 0, None))
        cx = np.array(cx); prof = np.array(prof)
        Pn = np.zeros_like(D)
        for i in range(NX):
            t = np.clip(np.interp(i, cx, np.arange(cx.size)), 0, cx.size - 1); i0 = int(t); i1 = min(i0 + 1, cx.size - 1); f_ = t - i0
            pr = (1 - f_) * prof[i0] + f_ * prof[i1]
            Pn[:, i] = np.interp(r[:, i], rc, pr, left=0, right=0)
        Pn = np.where(star, Pn, 0); Pn /= np.maximum(Pn.sum(0), 1e-9)
        var = np.clip(D + sky, 0, None) / GAIN + RON ** 2
        mask = star.copy()
        for it in range(3):
            w = mask * Pn / var
            f = (w * D).sum(0) / np.maximum((w * Pn).sum(0), 1e-12)
            var = np.clip(f[None, :] * Pn + sky, 0, None) / GAIN + RON ** 2
            bad = (D - f[None, :] * Pn) ** 2 > 25 * var                  # cosmic rays / bad pixels
            newmask = star & ~bad
            if (newmask == mask).all(): break
            mask = newmask
        w = mask * Pn / var
        F[j] = (w * D).sum(0) / np.maximum((w * Pn).sum(0), 1e-12)
        V[j] = (mask * Pn).sum(0) / np.maximum((w * Pn).sum(0), 1e-12)
        OFF[j] = float(np.median(sc)); FW[j] = 2.355 * sig; SKY[j] = a0
    return F, V, OFF, FW, SKY


def extract_box(img, orders, centre_off, half=3.0, sat=55000.0):
    """box sum of a lamp frame along each order at the star's offset from the slit centre (same rows as the star);
    columns with a saturated pixel (or a bleed trail from a saturated line in another order) are set to NaN."""
    no = len(orders); F = np.zeros((no, NX))
    for j, o in enumerate(orders):
        yc = np.polyval(o["poly"], XX) + centre_off[j]
        sub, dy = cutout(img, yc, half + 1)
        wgt = np.clip(half + 0.5 - np.abs(dy), 0, 1)
        F[j] = (wgt * sub).sum(0)
        bad = ((sub > sat) & (wgt > 0)).any(0)
        bad = np.convolve(bad, np.ones(7), "same") > 0                      # and +-3 columns around
        F[j][bad] = np.nan
    return F


# ------------------------------------------------------------------------------------------------ wavelength solution
C_KMS = 299792.458
REF_FILES = {"thar_atlas": ("https://raw.githubusercontent.com/ivh/PyReduce/master/pyreduce/instruments/defaults/atlas/thar.fits", "pyreduce_thar.fits"),
             "thar_full_list": ("https://raw.githubusercontent.com/ivh/PyReduce/master/pyreduce/instruments/defaults/atlas/thar_full_list.txt", "pyreduce_thar_full_list.txt"),
             "thar_list": ("https://raw.githubusercontent.com/ivh/PyReduce/master/pyreduce/instruments/defaults/atlas/thar_list.txt", "pyreduce_thar_list.txt")}


def ref_file(key):
    url, name = REF_FILES[key]; f = REF / name
    if not f.exists(): f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300).read())
    return f


@functools.lru_cache(None)
def thar_atlas():
    """KPNO ThAr atlas spectrum (air wavelengths, 0.02 A steps from 3004.86 A), as distributed with PyReduce."""
    with fits.open(ref_file("thar_atlas")) as h:
        y = h[0].data.astype(float); hd = h[0].header
    return hd["CRVAL1"] + hd["CDELT1"] * (np.arange(y.size) + 1 - hd["CRPIX1"]), y


@functools.lru_cache(None)
def thar_lines(full=False, iso_kms=8.0, nsig=10.0):
    """ThAr reference lines (air, A): Palmer & Engleman 1983 / Norlen 1973 wavelengths (PyReduce lists; full = all KPNO atlas
    lines) kept only where the KPNO atlas spectrum shows a clear, isolated peak (> nsig noise, no other peak above 10% of
    it within +-iso_kms): the list alone is so dense that random coincidences dominate the matching."""
    from scipy.signal import find_peaks
    from scipy.ndimage import median_filter
    out = []
    for l in open(ref_file("thar_full_list" if full else "thar_list"), encoding="utf-8", errors="replace"):
        t = l.split()
        if t and not l.startswith("#"):
            try: out.append(float(t[0]))
            except ValueError: pass
    lst = np.array(sorted(out))
    if iso_kms is None: return lst
    la, ya = thar_atlas()
    d = ya - median_filter(ya, 201, mode="nearest")
    noise = 1.4826 * np.median(np.abs(d - np.median(d)))
    pk, pr = find_peaks(d, height=3 * noise)
    lp, hp = la[pk], pr["peak_heights"]
    keep = []
    for w in lst:
        k = np.searchsorted(lp, w); c = np.arange(max(0, k - 30), min(lp.size, k + 30))
        if c.size == 0: continue
        i = c[np.argmin(np.abs(lp[c] - w))]
        if abs(lp[i] - w) > 0.03 or hp[i] < nsig * noise: continue
        near = c[(np.abs(lp[c] - w) / w * C_KMS < iso_kms) & (c != i)]
        if (hp[near] > 0.1 * hp[i]).any(): continue
        keep.append(w)
    return np.array(keep)


def lines_prep(y, w=101, nsig=5.0, width=1.2):
    """unit-height Gaussians at the local maxima that stand nsig above the continuum noise: line positions only, so that
    lamp-to-lamp intensity differences (argon lines, saturation) do not drive the correlation."""
    from scipy.ndimage import median_filter, gaussian_filter1d
    from scipy.signal import find_peaks
    bad = ~np.isfinite(y); y = np.where(bad, np.nanmedian(y), y)
    d = y - median_filter(y, w, mode="nearest")
    noise = 1.4826 * np.median(np.abs(d - np.median(d))) + 1e-9
    pk, _ = find_peaks(d, height=nsig * noise, distance=2)
    pk = pk[~bad[pk]]
    z = np.zeros_like(y); z[pk] = 1.0
    z = gaussian_filter1d(z, width)
    return z - z.mean()


def coarse_orders(arc, lam_range, vgrid=np.arange(0.8, 3.0, 0.006), xs=slice(512, 1536), atlas_nsig=20.0):
    """per-order central wavelength from a log-lambda cross-correlation with the ThAr atlas over a grid of km/s per pixel
    (an echelle order has a nearly constant velocity step per pixel). returns best (v_px, sign, lam_c per order, score)."""
    from scipy.ndimage import gaussian_filter1d
    la, ya = thar_atlas()
    s = (la > lam_range[0]) & (la < lam_range[1]); la, ya = la[s], ya[s]
    best = None
    for sign in (1, -1):
        for v in vgrid:
            step = v / C_KMS
            ln = np.arange(math.log(la[0]), math.log(la[-1]), step)
            at = np.interp(np.exp(ln), la, ya)
            at = gaussian_filter1d(at, 1.0)                     # atlas to ~HIRES resolution
            at = lines_prep(at, nsig=atlas_nsig)
            N = 1 << int(math.ceil(math.log2(at.size + 2048)))
            FA = np.fft.rfft(at, N)
            tot = 0; lc = []
            for j in range(arc.shape[0]):
                d = lines_prep(arc[j][xs][::sign])
                cc = np.fft.irfft(FA * np.conj(np.fft.rfft(d, N)), N)[: at.size - d.size]
                k = int(np.argmax(cc)); tot += cc[k]
                lc.append(math.exp(ln[0] + (k + d.size / 2) * step))
            if best is None or tot > best[3]: best = (v, sign, np.array(lc), tot)
    return best


def arc_peaks(y, nsig=8.0, sat=2.0e5):
    """Gaussian-fit centroids of the unsaturated, well-isolated emission lines of one extracted arc order."""
    from scipy.ndimage import median_filter
    from scipy.signal import find_peaks
    from scipy.optimize import curve_fit
    bad = ~np.isfinite(y); y = np.where(bad, np.nanmedian(y), y)
    d = y - median_filter(y, 101, mode="nearest")
    noise = 1.4826 * np.median(np.abs(d - np.median(d))) + 1e-9
    pk, pr = find_peaks(d, height=nsig * noise, distance=4)
    pk = np.array([p for p in pk if not bad[max(0, p - 6): p + 7].any()], int)
    out = []
    g = lambda x, a, mu, s, c: a * np.exp(-0.5 * ((x - mu) / s) ** 2) + c
    for p in pk:
        if p < 6 or p > NX - 7 or y[p] > sat: continue
        if ((pk != p) & (np.abs(pk - p) < 6)).any(): continue            # blended
        x = np.arange(p - 5, p + 6); yy = d[x]
        try:
            q, cov = curve_fit(g, x, yy, p0=(d[p], p, 1.3, 0), maxfev=2000)
        except Exception:
            continue
        if not (0.6 < abs(q[2]) < 3.5) or abs(q[1] - p) > 1.5 or not np.isfinite(cov[1, 1]): continue
        out.append((q[1], q[0], math.sqrt(cov[1, 1]), abs(q[2])))
    return np.array(out)


def legfit2(u, w, z, wt, nu, nw):
    from numpy.polynomial import legendre as L
    A = np.stack([L.legval(u, np.eye(nu + 1)[i]) * L.legval(w, np.eye(nw + 1)[k]) for i in range(nu + 1) for k in range(nw + 1)], axis=1)
    c = np.linalg.lstsq(A * wt[:, None], z * wt, rcond=None)[0]
    return c


def legval2(c, u, w, nu, nw):
    from numpy.polynomial import legendre as L
    return sum(c[i * (nw + 1) + k] * L.legval(u, np.eye(nu + 1)[i]) * L.legval(w, np.eye(nw + 1)[k]) for i in range(nu + 1) for k in range(nw + 1))


def wavecal(arc, m0, F0, vpx, nu=6, nw=4, full=False, nsig=6.0, iso=None, init=None, maxshift=0.0,
            stages=((0.35, 1.0, 2), (0.5, 0.6, 3), (0.65, 0.5, 4), (0.8, 0.4, 5), (0.9, 0.35, 6), (1.0, 0.3, 6), (1.0, 0.3, 6))):
    """2-D solution m*lambda = sum c_ik P_i(u) P_k(w) (u = pixel, w = order number, Legendre). Starts from a guess
    (constant velocity per pixel, or another night's law) that is only good near the order centres: a per-order shift is
    voted from the central lines, then the matched window grows outwards (|u| < umax) while the match tolerance (px)
    shrinks and the polynomial degree in u grows; a line is used only if exactly one list line lies within 2 tolerances."""
    no = arc.shape[0]; m = m0 - np.arange(no)
    lines = thar_lines(full, iso_kms=iso)
    pk = [arc_peaks(arc[j], nsig=nsig) for j in range(no)]
    u_of = lambda x: (x - NX / 2) / (NX / 2)
    w_of = lambda mm: (mm - m.mean()) / (0.5 * (m.max() - m.min()))
    lam0 = init or (lambda j, x: F0 * np.exp(vpx / C_KMS * (x - NX / 2)) / m[j])
    shifts = np.zeros(no)
    for j in range(no):
        if len(pk[j]) < 3: continue
        xc = pk[j][np.abs(u_of(pk[j][:, 0])) < 0.4, 0]
        if xc.size < 3: continue
        lp = lam0(j, xc); best = (-1, 0.0)
        for sft in np.arange(-maxshift, maxshift + 0.01, 0.2):
            ls = lp * (1 + sft * vpx / C_KMS)
            k = np.clip(np.searchsorted(lines, ls), 1, lines.size - 1)
            dd = np.minimum(np.abs(lines[k] - ls), np.abs(lines[k - 1] - ls)) / (ls * vpx / C_KMS)
            n = int((dd < 0.4).sum())
            if n > best[0]: best = (n, sft)
        shifts[j] = best[1]
    jj = np.arange(no); good = np.ones(no, bool)                  # shifts vary smoothly with order
    for _ in range(5):
        q = np.polyfit(jj[good], shifts[good], 2); dev = np.abs(shifts - np.polyval(q, jj))
        good = dev < max(3.0, 3 * 1.4826 * np.median(dev[good]))
    shifts = np.where(good, shifts, np.polyval(q, jj))
    cur = lambda j, x: lam0(j, x) * (1 + shifts[j] * vpx / C_KMS)
    for umax, tol, nus in stages:
        nws = min(nw, nus)
        U, W, Z, J = [], [], [], []
        for j in range(no):
            if len(pk[j]) == 0: continue
            x = pk[j][:, 0]; x = x[np.abs(u_of(x)) <= umax]
            lp = cur(j, x)
            for xi, li in zip(x, lp):
                dp = vpx / C_KMS * li
                k = np.searchsorted(lines, li); cand = lines[max(0, k - 3): k + 3]
                dd = np.abs(cand - li) / dp
                if (dd < tol).sum() == 1 and (dd < 2 * tol).sum() == 1:
                    U.append(u_of(xi)); W.append(w_of(m[j])); Z.append(m[j] * cand[np.argmin(dd)]); J.append(j)
        U, W, Z, J = map(np.array, (U, W, Z, J))
        keep = np.ones(U.size, bool)
        for _ in range(5):
            c = legfit2(U[keep], W[keep], Z[keep], np.ones(keep.sum()), nus, nws)
            res_px = (legval2(c, U, W, nus, nws) - Z) / (Z * vpx / C_KMS)
            sd = 1.4826 * np.median(np.abs(res_px[keep]))
            keep = np.abs(res_px) < max(3 * sd, 0.05)
        cur = (lambda c, nus, nws: (lambda j, x: legval2(c, u_of(np.asarray(x, float)), w_of(m[j]), nus, nws) / m[j]))(c, nus, nws)
    edge = np.abs(U[keep]) > 0.8
    info = dict(n_lines=int(keep.sum()), n_matched=int(U.size), rms_px=float(np.std(res_px[keep])), rms_kms=float(np.std(res_px[keep] * vpx)),
                n_edge_lines=int(edge.sum()), per_order_n=[int((keep & (J == j)).sum()) for j in range(no)], m=m.tolist(),
                vote_shifts=shifts.round(1).tolist(), _res=(U[keep], J[keep], res_px[keep]))
    return c, info, cur


# ------------------------------------------------------------------------------------------------ per-frame reduction
ARC_FOR = {("1997", "all"): ["15907", "04125"],                       # 15907: 04:25 UT, same echelle angle as the stars
           ("2000", "early"): ["13531", "13435"],                     # 03:44 UT, before the target and G30-34
           ("2000", "late"): ["58385", "58285"]}                      # 16:12 UT, after G116-26 and G114-48


def arcs_for(night, n):
    if night == "1997": return ARC_FOR[("1997", "all")]
    return ARC_FOR[("2000", "early" if int(n) < 40000 else "late")]


@functools.lru_cache(None)
def orders_of(night):
    return trace_orders(master_flat(night))


GUESS = {}


def wave_guess(night, arc):
    """initial guess for the 2-D solution. 1997: order number and grating constant from the coarse search (coarse_orders,
    cached); 2000: the 1997 dispersion law m*lambda(x) of the central order, per-order shift found by the vote in wavecal."""
    if night == "1997":
        f = WORK / "coarse_1997.json"
        if not f.exists():
            v, sign, lc, sc = coarse_orders(arc, (3900, 7200), atlas_nsig=10)
            best = None
            for m0 in range(60, 110):
                Fm = (m0 - np.arange(len(lc))) * lc; mad = float(np.median(np.abs(Fm - np.median(Fm))))
                if best is None or mad < best[1]: best = (m0, mad, float(np.median(Fm)))
            json.dump(dict(v_px_kms=float(v), sign=int(sign), m0=best[0], F0=best[2], mad=best[1], lam_c=lc.tolist()), open(f, "w"), indent=1)
        g = json.load(open(f))
        return dict(m0=g["m0"], F0=g["F0"], vpx=g["v_px_kms"], init=None, maxshift=10.0)
    if "1997" not in GUESS: GUESS["1997"] = json.load(open(WORK / "guess_1997.json"))
    c97 = GUESS["1997"]
    Fx = lambda xx: c97["m_mid"] * legval2(np.array(c97["c"]), (np.asarray(xx, float) - NX / 2) / (NX / 2), c97["w_mid"], 6, 4) / c97["m_mid"]
    m = 52 - np.arange(len(orders_of(night)))
    return dict(m0=52, F0=0, vpx=c97["vpx"], init=lambda j, x: Fx(x) / m[j], maxshift=100.0)


def reduce_frame(night, n):
    """extract one star frame, its flat and arcs along the star's own trace, and wavelength-calibrate it."""
    f = WORK / f"{koa_id(night, n)}.npz"
    if f.exists():
        z = np.load(f, allow_pickle=True); return {k: z[k] for k in z.files}
    orders = orders_of(night); img, hd = load(night, n)
    F, V, OFF, FW, SKY = extract_star(img, orders)
    flat = extract_box(master_flat(night), orders, OFF, half=2.5, sat=1e9)
    out = dict(F=F, V=V, OFF=OFF, FWHM=FW, SKY=SKY, FLAT=flat, hdr=np.array(repr(hd)))
    for k, a in enumerate(arcs_for(night, n)):
        arc = extract_box(load(night, a)[0], orders, OFF)
        g = wave_guess(night, arc)
        c, info, lam = wavecal(arc, g["m0"], g["F0"], g["vpx"], init=g["init"], maxshift=g["maxshift"])
        W = np.array([lam(j, XX) for j in range(len(orders))])
        out[f"WAVE{k}"] = W; out[f"ARC{k}"] = arc
        out[f"WINFO{k}"] = np.array(json.dumps(dict(arc=koa_id(night, a), **{q: v for q, v in info.items() if not q.startswith("_")})))
        if night == "1997" and "1997" not in GUESS:
            m = np.array(info["m"]); jm = len(m) // 2
            GUESS["1997"] = dict(c=c.tolist(), m_mid=float(m[jm]), w_mid=float((m[jm] - m.mean()) / (0.5 * (m.max() - m.min()))), vpx=g["vpx"])
            json.dump(GUESS["1997"], open(WORK / "guess_1997.json", "w"))
    np.savez(f, **out)
    return out


def all_frames():
    for night, N in NIGHTS.items():
        yield night, "G261-10", N["target"]
        for name, fr in N["refs"].items(): yield night, name, fr



# ------------------------------------------------------------------------------------------------ templates
PHX = "https://ftp.gwdg.de/pub/misc/phoenix/HiResFITS/"
LAM_LO, LAM_HI = 4150.0, 9300.0
DV = 0.25                                            # km/s: log-lambda grid step of the templates


def air(lv):
    s2 = (1e4 / lv) ** 2
    return lv / (1 + 0.0000834254 + 0.02406147 / (130 - s2) + 0.00015998 / (38.9 - s2))


def fetch(url, f):
    if not f.exists():
        for i in range(3):
            try:
                data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600).read()
                if data[:6] == b"SIMPLE": f.write_bytes(data); break
            except Exception as ex:
                print("retry", url, ex); time.sleep(10)
    return f


LOGGRID = np.exp(np.arange(math.log(LAM_LO), math.log(LAM_HI), DV / C_KMS))      # air wavelengths, uniform in velocity


@functools.lru_cache(None)
def phoenix(teff, logg, z, alpha=0.0):
    """PHOENIX-ACES-AGSS-COND-2011 model (Husser et al. 2013), continuum-normalised (running upper envelope), on LOGGRID (air)."""
    zs = f"{z:+.1f}".replace("+0.0", "-0.0") if z != 0 else "-0.0"
    sub = f"Z{zs}" + (f".Alpha={alpha:+.2f}" if alpha else "")
    name = f"lte{teff:05d}-{logg:.2f}{zs}" + (f".Alpha={alpha:+.2f}" if alpha else "") + ".PHOENIX-ACES-AGSS-COND-2011-HiRes.fits"
    cache = REF / ("phx_" + name.replace(".fits", ".npy"))
    if cache.exists(): return np.load(cache)
    wv = fetch(PHX + "WAVE_PHOENIX-ACES-AGSS-COND-2011.fits", REF / "WAVE_PHOENIX-ACES-AGSS-COND-2011.fits")
    f = fetch(PHX + f"PHOENIX-ACES-AGSS-COND-2011/{sub}/{name}", REF / name)
    lv = fits.getdata(wv).astype(float); fl = fits.getdata(f).astype(float)
    s = (lv > LAM_LO - 20) & (lv < LAM_HI + 20)
    la, fl = air(lv[s]), fl[s]
    y = np.interp(LOGGRID, la, fl)
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    # continuum: max in 2 A windows, then a running median of the maxima over 40 A, smoothed
    from scipy.ndimage import median_filter
    w1 = int(round(2.0 / 5500 * C_KMS / DV)); w2 = int(round(40.0 / 5500 * C_KMS / DV))
    env = maximum_filter1d(y, w1)
    env = uniform_filter1d(median_filter(env[::w1 // 4], max(3, w2 // (w1 // 4)) | 1, mode="nearest"), 5, mode="nearest")
    env = np.interp(np.arange(y.size), np.arange(0, y.size, w1 // 4)[: env.size], env)
    t = (y / env).astype(np.float32)
    np.save(cache, t)
    try: f.unlink()                                   # keep only the normalised, resampled copy
    except OSError: pass
    return t


def kernel_gauss(sig_kms):
    n = int(math.ceil(5 * sig_kms / DV)); v = np.arange(-n, n + 1) * DV
    k = np.exp(-0.5 * (v / max(sig_kms, 1e-3)) ** 2); return k / k.sum()


def kernel_rot(vsini, eps=0.6):
    if vsini < DV: return np.array([1.0])
    n = int(math.ceil(vsini / DV)); v = np.arange(-n, n + 1) * DV; x = np.clip(1 - (v / vsini) ** 2, 0, None)
    k = (2 * (1 - eps) * np.sqrt(x) + 0.5 * math.pi * eps * x); return k / k.sum()


def kernel_rt(zeta):
    """radial-tangential macroturbulence (Gray), isotropic 50/50."""
    if zeta < DV: return np.array([1.0])
    n = int(math.ceil(4 * zeta / DV)); v = np.abs(np.arange(-n, n + 1) * DV) + 1e-9
    from scipy.special import erfc
    u = v / zeta
    k = 2 / math.sqrt(math.pi) * (np.exp(-u ** 2) - math.sqrt(math.pi) * u * erfc(u)) / zeta
    return k / k.sum()


def broaden(t, sig_inst, vsini=0.0, zeta=0.0):
    from scipy.signal import fftconvolve
    k = kernel_gauss(sig_inst)
    for kk in (kernel_rot(vsini), kernel_rt(zeta)):
        if kk.size > 1: k = fftconvolve(k, kk)
    k /= k.sum()
    return 1 - fftconvolve(1 - t.astype(float), k, mode="same")


@functools.lru_cache(None)
def telluric():
    """ESO SkyCalc (Noll et al. 2012; Jones et al. 2013) molecular transmission at airmass 1, air wavelengths, R = 200000:
    optical depth of O2 (+ other dry species; PWV = 0.05 mm run) and of H2O (PWV = 2.5 mm minus the dry run), on LOGGRID."""
    base = dict(airmass=1.0, pwv_mode="pwv", season=0, time=0, msolflux=130.0, incl_moon="N", moon_sun_sep=90.0, moon_target_sep=45.0,
                moon_alt=45.0, moon_earth_dist=1.0, incl_starlight="N", incl_zodiacal="N", ecl_lon=135.0, ecl_lat=90.0, incl_loweratm="Y",
                incl_upperatm="Y", incl_airglow="N", incl_therm="N", therm_t1=0.0, therm_e1=0.0, therm_t2=0.0, therm_e2=0.0, therm_t3=0.0,
                therm_e3=0.0, vacair="air", wmin=LAM_LO / 10, wmax=LAM_HI / 10, wgrid_mode="fixed_spectral_resolution", wdelta=0.1, wres=200000,
                lsf_type="none", lsf_gauss_fwhm=5.0, lsf_boxcar_fwhm=5.0, observatory="paranal")
    tau = {}
    for pwv in (0.05, 2.5):
        f = REF / f"skycalc_am1.0_pwv{pwv}_air.fits"
        if not f.exists():
            srv = "https://etimecalret-002.eso.org"
            req = urllib.request.Request(srv + "/observing/etc/api/skycalc", data=json.dumps(dict(base, pwv=pwv)).encode(),
                                         headers=dict(UA, **{"Content-Type": "application/json"}))
            r = json.loads(urllib.request.urlopen(req, timeout=600).read())
            if r.get("status") != "success": raise RuntimeError(str(r))
            fetch(srv + f"/observing/etc/tmp/{r['tmpdir']}/skytable.fits", f)
        d = fits.getdata(f, 1)
        tau[pwv] = -np.log(np.clip(np.interp(LOGGRID, d["lam"] * 10, d["trans_ma"]), 1e-6, 1))
    return tau[0.05], np.clip(tau[2.5] - tau[0.05], 0, None)



# ------------------------------------------------------------------------------------------------ spectrum fitting
def spectrum(r, k=0):
    """flat-fielded spectrum, error and mask of one reduced frame; wavelengths from arc solution k."""
    from scipy.ndimage import median_filter
    F, V, FL, W = r["F"], r["V"], r["FLAT"], r[f"WAVE{k}"]
    med = np.median(FL, axis=1, keepdims=True)
    ratio = FL / np.maximum(median_filter(FL, size=(1, 31), mode="nearest"), 1)
    bad = (FL < 0.25 * med) | (V <= 0) | ~np.isfinite(F) | (np.abs(ratio - 1) > 0.08)
    bad = median_filter(bad.astype(float), size=(1, 5)) > 0
    bad[:, :20] = True; bad[:, -20:] = True
    y = F / np.maximum(FL, 1); e = np.sqrt(np.clip(V, 1e-9, None)) / np.maximum(FL, 1)
    for j in range(y.shape[0]):                                       # rough normalisation per order (fit refines it)
        ok = ~bad[j]
        if ok.sum() > 100:
            q = np.percentile(y[j][ok], 95); y[j] /= q; e[j] /= q
    return W, y, e, ~bad


def leg(x, deg):
    from numpy.polynomial import legendre as L
    u = (x - x.mean()) / (0.5 * np.ptp(x) + 1e-9)
    return np.stack([L.legval(u, np.eye(deg + 1)[i]) for i in range(deg + 1)], axis=1)


def chunk_model(lam, base_fn, y, e, deg=2):
    """variable projection: given the multiplicative base model, solve the continuum polynomial; return residuals and model."""
    B = base_fn(lam)
    A = leg(lam, deg) * B[:, None]
    w = 1 / e
    c = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)[0]
    m = A @ c
    return (y - m) / e, m


def fit_chunk(lam, y, e, star_t, tel=None, v0=0.0, fit_tel=False, sig_inst=None, deg=2, extra_sig=False):
    """least-squares fit of one chunk. star_t: broadened template on LOGGRID. Parameters: v (km/s) [, sig_extra (km/s)]
    [, vt (km/s), a_O2, a_H2O, sig_inst (km/s)]. Returns dict with best values, 1-sigma errors scaled by sqrt(chi2_red)."""
    from scipy.optimize import least_squares
    lo = np.searchsorted(LOGGRID, lam.min() * (1 - 0.003)); hi = np.searchsorted(LOGGRID, lam.max() * (1 + 0.003))
    G = LOGGRID[lo:hi]; S = star_t[lo:hi].astype(float)
    t1, t2 = (tel[0][lo:hi], tel[1][lo:hi]) if tel is not None else (None, None)

    def base(p):
        v = p[0]; k = 1
        Ss = S
        if extra_sig:
            Ss = 1 - np.convolve(1 - S, kernel_gauss(abs(p[k])), mode="same"); k += 1
        st = np.interp(lam / (1 + v / C_KMS), G, Ss)
        if fit_tel:
            vt, a1, a2, si = p[k], p[k + 1], p[k + 2], p[k + 3]
            T = np.exp(-(abs(a1) * t1 + abs(a2) * t2))
            T = 1 - np.convolve(1 - T, kernel_gauss(abs(si)), mode="same")
            st = st * np.interp(lam / (1 + vt / C_KMS), G, T)
        elif tel is not None and tel[2] is not None:
            st = st * np.interp(lam, G, tel[2][lo:hi])
        return st
    p0 = [v0] + ([4.0] if extra_sig else []) + ([0.0, 1.0, 1.0, sig_inst or 2.5] if fit_tel else [])
    fun = lambda p: chunk_model(lam, lambda l: base(p), y, e, deg)[0]
    try:
        res = least_squares(fun, p0, x_scale="jac", diff_step=1e-4, max_nfev=200)
    except Exception:
        return None
    J = res.jac; chi2 = float((res.fun ** 2).sum()); dof = max(1, y.size - len(p0) - deg - 1)
    cov = np.linalg.pinv(J.T @ J) * max(1.0, chi2 / dof)          # pinv: an unconstrained depth (no O2 lines) must not kill the fit
    return dict(p=res.x, err=np.sqrt(np.diag(cov)), chi2=chi2, dof=dof, n=int(y.size), model=chunk_model(lam, lambda l: base(res.x), y, e, deg)[1])


def chunks(W, msk, nchunk=4, minpix=250):
    for j in range(W.shape[0]):
        edges = np.linspace(20, NX - 20, nchunk + 1).astype(int)
        for a, b in zip(edges[:-1], edges[1:]):
            s = np.zeros(NX, bool); s[a:b] = True; s &= msk[j]
            if s.sum() >= minpix: yield j, s


def wmean(v, e, clip=4.0):
    v, e = np.asarray(v, float), np.asarray(e, float)
    keep = np.isfinite(v) & np.isfinite(e) & (e > 0)
    for _ in range(5):
        w = 1 / e[keep] ** 2; m = float((w * v[keep]).sum() / w.sum())
        chi = (v - m) / e; new = keep & (np.abs(chi) < clip * max(1.0, 1.4826 * np.median(np.abs(chi[keep]))))
        if (new == keep).all(): break
        keep = new
    w = 1 / e[keep] ** 2; m = float((w * v[keep]).sum() / w.sum())
    chi2 = float((w * (v[keep] - m) ** 2).sum()); n = int(keep.sum())
    err = float(1 / math.sqrt(w.sum()) * max(1.0, math.sqrt(chi2 / max(1, n - 1))))
    return m, err, n, chi2



# ------------------------------------------------------------------------------------------------ per-frame measurements
KECK = dict(lon=-155.47833, lat=19.82833, height=4160.0)
TARGET = dict(ra=295.08039928179, dec=79.72024374697855, epoch=2017.5, pmra=191.398, pmdec=188.865, plx=12.0695, rv=-29.5)


def header(r):
    return fits.Header.fromstring(str(r["hdr"]), sep="\n")


def bary(hd, star):
    """mid-exposure BJD_TDB and barycentric velocity correction (km/s) for the Keck I site."""
    import astropy.units as u
    from astropy.time import Time
    from astropy.coordinates import SkyCoord, EarthLocation
    loc = EarthLocation.from_geodetic(KECK["lon"] * u.deg, KECK["lat"] * u.deg, KECK["height"] * u.m)
    t = Time(f"{hd['DATE-OBS']}T{hd['UT']}", scale="utc") + float(hd["EXPTIME"]) / 2 * u.s
    if star.get("pmra") is not None:
        c = SkyCoord(ra=star["ra"] * u.deg, dec=star["dec"] * u.deg, pm_ra_cosdec=star["pmra"] * u.mas / u.yr, pm_dec=star["pmdec"] * u.mas / u.yr,
                     distance=(1000 / star["plx"]) * u.pc, radial_velocity=star["rv"] * u.km / u.s, obstime=Time(star["epoch"], format="jyear"))
        c = c.apply_space_motion(new_obstime=t)
        c = SkyCoord(ra=c.ra, dec=c.dec)
    else:
        c = SkyCoord(ra=star["ra"] * u.deg, dec=star["dec"] * u.deg)
    bc = c.radial_velocity_correction(kind="barycentric", obstime=t, location=loc).to(u.km / u.s).value
    bjd = (t.tdb + t.light_travel_time(c, kind="barycentric", location=loc)).jd
    return float(bjd), float(bc), t.isot


def tel_at(airmass, sig):
    t1, t2 = telluric()
    T = np.exp(-(t1 + t2) * airmass)
    return 1 - np.convolve(1 - T, kernel_gauss(sig), mode="same")


def ccf(W, y, msk, tmpl, vgrid, keep_orders=None, tel=None):
    """cross-correlation of (1 - flux) with (1 - template) summed over orders (telluric pixels and bad pixels masked)."""
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    out = np.zeros(vgrid.size)
    for j in range(W.shape[0]):
        if keep_orders is not None and j not in keep_orders: continue
        m = msk[j].copy()
        if tel is not None: m &= np.interp(W[j], LOGGRID, tel) > 0.98
        if m.sum() < 500: continue
        yy = np.where(m, y[j], np.nan)
        env = uniform_filter1d(maximum_filter1d(np.nan_to_num(yy, nan=0), 41), 101)       # upper envelope as continuum
        d = np.where(m, 1 - yy / np.maximum(env, 1e-6), 0); d -= d[m].mean(); d[~m] = 0
        for i, v in enumerate(vgrid):
            t = 1 - np.interp(W[j] / (1 + v / C_KMS), LOGGRID, tmpl)
            t = np.where(m, t - t[m].mean(), 0)
            out[i] += (d * t).sum() / math.sqrt((d * d).sum() * (t * t).sum() + 1e-30)
    return out


def bisector_span(vg, c, v0, half=25.0):
    """CCF bisector inverse slope (Queloz et al. 2001): mean bisector at 10-40% minus at 60-90% of the peak height."""
    s = np.abs(vg - v0) < half; v, y = vg[s], c[s]
    y = (y - y.min()) / (y.max() - y.min())
    k = int(np.argmax(y)); L, R = v[: k + 1], v[k:]; yl, yr = y[: k + 1], y[k:]
    def bis(level):
        xl = np.interp(level, yl, L); xr = np.interp(level, yr[::-1], R[::-1]); return 0.5 * (xl + xr)
    top = np.mean([bis(l) for l in np.linspace(0.6, 0.9, 7)]); bot = np.mean([bis(l) for l in np.linspace(0.1, 0.4, 7)])
    return float(bot - top)


def measure_frame(night, n, star, tmpl_key=(5400, 4.5, -1.0, 0.0), arc_k=0):
    """RV (raw w.r.t. ThAr, telluric offset, corrected, barycentric), broadening, CCF for one exposure."""
    r = reduce_frame(night, n); hd = header(r)
    W, y, e, msk = spectrum(r, arc_k)
    X = float(hd["AIRMASS"]) if "AIRMASS" in hd else 1.0
    T0 = phoenix(*tmpl_key)
    # 1. coarse velocity from a wide CCF with a moderately broadened template
    tb = broaden(T0, 3.0)
    vg = np.arange(-400, 400.1, 2.0)
    telm = tel_at(X, 3.0)
    c0 = ccf(W, y, msk, tb, vg, tel=telm)
    v0 = float(vg[np.argmax(c0)])
    # 2. stellar fit with free extra broadening, then fixed broadening (pixels with telluric depth > 2% masked)
    clean = msk & np.array([np.interp(W[j], LOGGRID, telm) > 0.98 for j in range(W.shape[0])])
    res_b = []
    for j, s in chunks(W, clean):
        f = fit_chunk(W[j][s], y[j][s], e[j][s], T0, v0=v0, extra_sig=True)
        if f is not None: res_b.append((j, f["p"][0], f["err"][0], abs(f["p"][1]), f["err"][1], f["chi2"] / f["dof"]))
    res_b = np.array(res_b)
    sig_b = float(np.median(res_b[:, 3]))
    tbb = broaden(T0, sig_b)
    rv_ch = []
    for j, s in chunks(W, clean):
        f = fit_chunk(W[j][s], y[j][s], e[j][s], tbb, v0=v0)
        if f is not None: rv_ch.append((j, int(np.flatnonzero(s).mean()), f["p"][0], f["err"][0], f["chi2"] / f["dof"]))
    rv_ch = np.array(rv_ch)
    v_raw, v_raw_err, n_used, chi2 = wmean(rv_ch[:, 2], rv_ch[:, 3])
    # 3. telluric lines: chunks where the model transmission at this airmass dips below 0.95 (O2 B, A and gamma bands, H2O);
    #    star and telluric velocities, O2 and H2O depths and the telluric line width are fitted together
    tl = []
    for j, s in chunks(W, msk, nchunk=4, minpix=200):
        tm = np.interp(W[j][s], LOGGRID, telm)
        if tm.min() > 0.95 or (tm < 0.98).sum() < 15: continue
        f = fit_chunk(W[j][s], y[j][s], e[j][s], tbb, tel=(telluric()[0] * X, telluric()[1] * X, None), v0=v_raw, fit_tel=True, sig_inst=2.5)
        if f is not None and f["err"][1] < 2.0:
            tl.append((j, int(np.flatnonzero(s).mean()), f["p"][1], f["err"][1], abs(f["p"][4]), f["err"][4], abs(f["p"][2]), abs(f["p"][3]), float(tm.min()), f["chi2"] / f["dof"]))
    tl = np.array(tl) if tl else np.zeros((0, 10))
    if len(tl) >= 2:
        vt, vt_err, nt, chit = wmean(tl[:, 2], tl[:, 3]); sig_inst = float(np.median(tl[:, 4]))
    else:
        vt, vt_err, nt, chit, sig_inst = float("nan"), float("nan"), 0, float("nan"), float("nan")
    bjd, bc, tiso = bary(hd, star)
    # ThAr line width (Gaussian sigma, km/s) of the arc used: the slit-filling lamp, an upper bound to the stellar LSF
    sig_thar = float(np.median(np.concatenate([arc_peaks(r[f"ARC{arc_k}"][j], nsig=10)[:, 3] for j in range(W.shape[0]) if len(arc_peaks(r[f"ARC{arc_k}"][j], nsig=10))])) * 2.12)
    snr = np.nanmedian(r["F"] / np.sqrt(np.where(r["V"] > 0, r["V"], np.nan)), axis=1)
    return dict(night=night, koaid=koa_id(night, n), utc_mid=tiso, bjd_tdb=bjd, bc_kms=bc, airmass=X, exptime=float(hd["EXPTIME"]),
                deck=hd.get("DECKNAME"), filter=hd.get("FIL1NAME"), iodine_in=bool(hd.get("IODIN", False)), echangl=float(hd["ECHANGL"]), xdangl=float(hd["XDANGL"]),
                snr_px_median=float(np.median(snr)), snr_px_range=[float(snr.min()), float(snr.max())],
                lam_range=[float(W.min()), float(W.max())], n_orders=int(W.shape[0]), wave=json.loads(str(r[f"WINFO{arc_k}"])),
                v_ccf_coarse=v0, sig_broad_gauss=sig_b, sig_broad_spread=float(1.4826 * np.median(np.abs(res_b[:, 3] - sig_b))),
                v_raw=v_raw, v_raw_err=v_raw_err, n_chunks=n_used, n_chunks_all=int(len(rv_ch)), chi2_chunks=chi2,
                v_tel=vt, v_tel_err=vt_err, n_tel_chunks=nt, chi2_tel=chit, sig_inst_tel=sig_inst, sig_inst_thar=sig_thar,
                tel_chunks=tl.tolist(), rv_chunks=rv_ch.tolist(),
                ccf=dict(v=vg.tolist(), c=c0.tolist()))



def vsini_scan(night, n, v, sig_inst, zeta, tmpl_key=(5400, 4.5, -1.0, 0.0), grid=np.arange(0.0, 20.01, 0.5), arc_k=0, X=1.0):
    """chi-square of every telluric-free chunk against the template broadened by the instrument (Gaussian sig_inst),
    radial-tangential macroturbulence zeta and rotation vsini (limb darkening 0.6), velocity and continuum free per chunk.
    returns the grid, the summed chi2 curve and the per-chunk best vsini."""
    r = reduce_frame(night, n); W, y, e, msk = spectrum(r, arc_k)
    telm = tel_at(X, sig_inst)
    clean = msk & np.array([np.interp(W[j], LOGGRID, telm) > 0.98 for j in range(W.shape[0])])
    T0 = phoenix(*tmpl_key)
    cs = list(chunks(W, clean))
    chi = np.zeros((len(grid), len(cs)))
    for i, vs in enumerate(grid):
        tb = broaden(T0, sig_inst, vs, zeta)
        for k, (j, s) in enumerate(cs):
            f = fit_chunk(W[j][s], y[j][s], e[j][s], tb, v0=v)
            chi[i, k] = f["chi2"] if f is not None else np.nan
    ok = np.isfinite(chi).all(0)
    chi = chi[:, ok]
    best = []
    for k in range(chi.shape[1]):
        i = int(np.argmin(chi[:, k]))
        if 0 < i < len(grid) - 1:
            a, b, c = chi[i - 1, k], chi[i, k], chi[i + 1, k]; d = a - 2 * b + c
            best.append(grid[i] + 0.5 * (grid[1] - grid[0]) * (a - c) / d if d > 0 else grid[i])
        else:
            best.append(grid[i])
    tot = chi.sum(1); dof = sum(int(s.sum()) for _, s in cs) - 4 * len(cs)
    return dict(grid=grid.tolist(), chi2=tot.tolist(), chi2_red_min=float(tot.min() / dof), per_chunk=np.array(best).tolist(), n_chunks=int(chi.shape[1]))


def summarize_vsini(sc):
    g, c = np.array(sc["grid"]), np.array(sc["chi2"])
    dc = (c - c.min()) / sc["chi2_red_min"]                 # chi2 rescaled so that the best fit has chi2_red = 1
    i = int(np.argmin(c)); best = float(g[i])
    up = lambda lev: float(np.interp(lev, dc[i:], g[i:])) if dc[-1] > lev else float("nan")
    pc = np.array(sc["per_chunk"])
    return dict(best=best, upper_1sigma=up(1.0), upper_3sigma=up(9.0), chunk_median=float(np.median(pc)),
                chunk_spread=float(1.4826 * np.median(np.abs(pc - np.median(pc)))), n_chunks=sc["n_chunks"], chi2_red_min=sc["chi2_red_min"])



def sb2_search(night, n, v1, sig, comps=((4500, 4.5, -1.0, 0.0), (3600, 4.5, -1.0, 0.0)),
               dvs=(-150, -80, -40, -20, 20, 40, 80, 150), ratios=(0.005, 0.01, 0.02, 0.03, 0.05, 0.1, 0.2, 0.3), arc_k=0, X=1.0):
    """second-peak search in the CCF (+-400 km/s) and an injection test. A PHOENIX companion (continuum flux ratio f in this
    wavelength range) is added at v1 + dv; it counts as recovered when the CCF has a peak within 3 km/s of its velocity whose
    prominence exceeds that of every peak of the observed CCF more than 15 km/s from the primary. Returns the observed CCF
    statistics and the smallest recovered flux ratio per (companion, dv)."""
    from scipy.signal import find_peaks
    r = reduce_frame(night, n); W, y, e, msk = spectrum(r, arc_k)
    tb = broaden(phoenix(5400, 4.5, -1.0, 0.0), sig)
    telm = tel_at(X, sig)
    vg = np.arange(-400, 400.01, 1.0)
    c = ccf(W, y, msk, tb, vg, tel=telm)
    k = int(np.argmax(c)); vpk = float(vg[k])
    pk, pr = find_peaks(c, prominence=0)
    far = np.abs(vg[pk] - vpk) > 15
    thr = float(pr["prominences"][far].max()); v_thr = float(vg[pk][far][np.argmax(pr["prominences"][far])])
    out_ = np.abs(vg - vpk) > 30
    res = dict(v_peak=vpk, peak=float(c[k]), peak_prominence=float(pr["prominences"][pk == k][0]) if (pk == k).any() else float(c[k]),
               max_other_prominence=thr, v_max_other=v_thr, ratio_other_to_primary=thr / float(c[k]),
               rms_outside_30=float(np.std(c[out_])), bisector_span=bisector_span(vg, c, vpk), ccf_v=vg[::2].tolist(), ccf=c[::2].tolist(), limits={})
    vgi = np.arange(vpk - 200, vpk + 200.01, 1.0)
    for comp in comps:
        tc = broaden(phoenix(*comp), sig)
        lim = {}
        for dv in dvs:
            det = None
            for f in ratios:
                yi = np.array([(y[j] + f * np.interp(W[j] / (1 + (vpk + dv) / C_KMS), LOGGRID, tc)) / (1 + f) for j in range(W.shape[0])])
                ci = ccf(W, yi, msk, tb, vgi, tel=telm)
                pki, pri = find_peaks(ci, prominence=0)
                hit = np.abs(vgi[pki] - (vpk + dv)) <= 3
                if hit.any() and pri["prominences"][hit].max() > thr: det = f; break
            lim[str(dv)] = det
        res["limits"][f"{comp[0]}K"] = lim
    return res


def teff_grid(night, n, v, sig, arc_k=0, X=1.0):
    """summed chunk chi-square (velocity and continuum free) against the PHOENIX grid, for a sanity check of Teff/logg/[M/H]."""
    r = reduce_frame(night, n); W, y, e, msk = spectrum(r, arc_k)
    telm = tel_at(X, sig)
    clean = msk & np.array([np.interp(W[j], LOGGRID, telm) > 0.98 for j in range(W.shape[0])])
    cs = list(chunks(W, clean))
    grid = [(t, g, z, 0.0) for t in (5000, 5200, 5400, 5600, 5800, 6000) for g in (4.0, 4.5) for z in (-1.5, -1.0, -0.5, 0.0)] + \
           [(t, 4.5, -1.0, 0.4) for t in (5200, 5400, 5600)]
    out = []
    for key in grid:
        tb = broaden(phoenix(*key), sig)
        chi = 0.0
        for j, s in cs:
            f = fit_chunk(W[j][s], y[j][s], e[j][s], tb, v0=v)
            chi += f["chi2"] if f is not None else 1e12
        out.append(dict(teff=key[0], logg=key[1], mh=key[2], alpha=key[3], chi2=float(chi)))
    out.sort(key=lambda d: d["chi2"])
    best = out[0]["chi2"]; dof = sum(int(s.sum()) for _, s in cs)
    for d in out: d["dchi2_scaled"] = (d["chi2"] - best) / (best / dof)
    return out



# ------------------------------------------------------------------------------------------------ reference stars (Gaia DR3)
def gaia_refs():
    """Gaia DR3 sources brighter than G = 14 within 72" of each reference star's KOA pointing (the pointings are 10-35"
    off for these high-proper-motion stars); the counterpart is picked later as the one whose RV matches ours."""
    import csv, io
    f = WORK / "gaia_refs.json"
    if f.exists(): return json.load(open(f))
    import pyvo
    koa = pyvo.dal.TAPService("https://koa.ipac.caltech.edu/TAP")
    out = {}
    for night, N in NIGHTS.items():
        for name, fr in N["refs"].items():
            t = koa.search(f"SELECT ra, dec FROM koa_hires WHERE koaid = '{koa_id(night, fr[0])}.fits'").to_table()
            ra, dec = float(t["ra"][0]), float(t["dec"][0])
            q = ("SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, radial_velocity, radial_velocity_error, rv_nb_transits, rv_chisq_pvalue, "
                 "vbroad, vbroad_error, teff_gspphot, logg_gspphot, mh_gspphot, ruwe, non_single_star, "
                 f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra}, {dec})) * 3600 AS sep FROM gaiadr3.gaia_source "
                 f"WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, 0.02)) AND phot_g_mean_mag < 14 AND radial_velocity IS NOT NULL")
            url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q))
            rows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read().decode())))
            out[name] = dict(night=night, koa_ra=ra, koa_dec=dec, candidates=rows)
    json.dump(out, open(f, "w"), indent=1)
    return out


def fnum(x):
    try: return float(x)
    except (TypeError, ValueError): return float("nan")


def final_rv(m):
    """telluric-corrected barycentric RV (km/s) and its internal error for one measure_frame result."""
    vt, evt = (m["v_tel"], m["v_tel_err"]) if np.isfinite(m["v_tel"]) else (0.0, float("nan"))
    vtop = m["v_raw"] - vt
    return vtop + m["bc_kms"] + vtop * m["bc_kms"] / C_KMS, math.hypot(m["v_raw_err"], evt)


def analyse():
    import warnings; warnings.filterwarnings("ignore")
    refs = gaia_refs()
    M = []
    for night, name, fr in all_frames():
        for n in fr:
            if name == "G261-10": star = TARGET
            else: star = dict(ra=refs[name]["koa_ra"], dec=refs[name]["koa_dec"])        # 10-35" pointing error: < 0.01 km/s in the barycentric correction
            for k in (0, 1):
                m = measure_frame(night, n, star, arc_k=k); m["name"] = name; m["arc_k"] = k
                m["rv"], m["rv_err"] = final_rv(m)
                M.append(m)
                print(f"{night} {name:8s} {n} arc{k}: raw {m['v_raw']:8.3f} +- {m['v_raw_err']:.3f}  telluric {m['v_tel']:+.3f} +- {m['v_tel_err']:.3f} "
                      f"({m['n_tel_chunks']} chunks)  bc {m['bc_kms']:+.3f}  RV {m['rv']:8.3f} +- {m['rv_err']:.3f}  sig_b {m['sig_broad_gauss']:.2f} sig_tel {m['sig_inst_tel']:.2f}", flush=True)
    prim = [m for m in M if m["arc_k"] == 0]; alt = {m["koaid"]: m for m in M if m["arc_k"] == 1}
    # reference stars against Gaia DR3
    cmp_ = []
    for name, R in refs.items():
        ms = [m for m in prim if m["name"] == name]
        v = float(np.mean([m["rv"] for m in ms])); ev = float(np.sqrt(np.mean([m["rv_err"] ** 2 for m in ms]) / len(ms)))
        cands = sorted(R["candidates"], key=lambda c: abs(fnum(c["radial_velocity"]) - v))
        c = cands[0]
        cmp_.append(dict(name=name, night=R["night"], hires_rv=v, hires_err=ev, gaia_dr3=c["source_id"], gaia_rv=fnum(c["radial_velocity"]), gaia_err=fnum(c["radial_velocity_error"]),
                         gaia_G=fnum(c["phot_g_mean_mag"]), gaia_bp_rp=fnum(c["bp_rp"]), gaia_vbroad=fnum(c["vbroad"]), gaia_teff=fnum(c["teff_gspphot"]), gaia_mh=fnum(c["mh_gspphot"]),
                         sep_from_koa_pointing=fnum(c["sep"]), next_candidate_dv=(abs(fnum(cands[1]["radial_velocity"]) - v) if len(cands) > 1 else None),
                         airmass=float(np.mean([m["airmass"] for m in ms])), telluric_shift=float(np.nanmean([m["v_tel"] for m in ms])),
                         rv_without_telluric=float(np.mean([m["v_raw"] + m["bc_kms"] for m in ms])),
                         rv_arc2=float(np.mean([alt[m["koaid"]]["rv"] for m in ms]))))
        cmp_[-1]["diff"] = cmp_[-1]["hires_rv"] - cmp_[-1]["gaia_rv"]; cmp_[-1]["diff_err"] = math.hypot(ev, cmp_[-1]["gaia_err"])
    d = np.array([c["diff"] for c in cmp_]); ed = np.array([c["diff_err"] for c in cmp_])
    w = 1 / ed ** 2; mu = float((w * d).sum() / w.sum()); smu = float(1 / math.sqrt(w.sum())); chi = float((w * (d - mu) ** 2).sum())
    # extra scatter needed for chi2/dof = 1 (zero if none)
    from scipy.optimize import brentq
    f_ = lambda s2: float(((d - mu) ** 2 / (ed ** 2 + s2 ** 2)).sum()) - (len(d) - 1)
    sig_sys = float(brentq(f_, 0, 5)) if f_(0) > 0 else 0.0
    zp = dict(per_star=cmp_, mean_offset=mu, mean_offset_err=smu, chi2=chi, dof=len(d) - 1, extra_scatter=sig_sys,
              note="HIRES (telluric-corrected) minus Gaia DR3 for the other stars of the same nights and setups")
    # the target, per exposure and per night
    tgt = [m for m in prim if m["name"] == "G261-10"]
    nights = {}
    for night in NIGHTS:
        ms = [m for m in tgt if m["night"] == night]
        v = np.array([m["rv"] for m in ms]); e = np.array([m["rv_err"] for m in ms])
        vm, em = float(np.mean(v)), float(np.sqrt((e ** 2).sum()) / len(e))
        em_tot = math.sqrt(em ** 2 + max(float(np.std(v, ddof=1)) / math.sqrt(len(v)), 0) ** 2 + sig_sys ** 2 + smu ** 2)
        nights[night] = dict(bjd_tdb=float(np.mean([m["bjd_tdb"] for m in ms])), rv=vm, rv_err_internal=em, rv_err=em_tot,
                             exposure_rvs=v.tolist(), exposure_errs=e.tolist(), rv_arc2=float(np.mean([alt[m["koaid"]]["rv"] for m in ms])),
                             telluric_shift=float(np.mean([m["v_tel"] for m in ms])), airmass=float(np.mean([m["airmass"] for m in ms])))
    # line broadening: vsini scans (instrumental width from the telluric lines of the same exposure; also the narrowest
    # telluric width of the night as a conservative choice) and the same for one exposure of each reference star
    vs = {}
    for m in prim:
        if m["name"] != "G261-10" and m["koaid"] not in [koa_id(R["night"], NIGHTS[R["night"]]["refs"][nm][0]) for nm, R in refs.items()]: continue
        night, n = m["night"], m["koaid"].split(".")[-1]
        sig_n = [x["sig_inst_tel"] for x in prim if x["night"] == night and np.isfinite(x["sig_inst_tel"])]      # narrowest of the night (conservative: includes poorly measured 2-chunk widths)
        for label, si, z in (("own_tel_width_zeta2.4", m["sig_inst_tel"], 2.4), ("own_tel_width_zeta0", m["sig_inst_tel"], 0.0),
                             ("narrowest_tel_width_of_night_zeta0", min(sig_n), 0.0)):
            if m["name"] != "G261-10" and label != "own_tel_width_zeta2.4": continue
            sc = vsini_scan(night, n, m["v_raw"], si, z, X=m["airmass"])
            vs.setdefault(m["koaid"], dict(name=m["name"], sig_inst=m["sig_inst_tel"], sig_broad_gauss=m["sig_broad_gauss"]))[label] = dict(sig_inst=si, zeta=z, **summarize_vsini(sc))
            print("vsini", m["name"], m["koaid"], label, vs[m["koaid"]][label], flush=True)
    sb2 = {}
    for m in tgt:
        sb2[m["koaid"]] = sb2_search(m["night"], m["koaid"].split(".")[-1], m["v_raw"], m["sig_broad_gauss"], X=m["airmass"])
        print("sb2", m["koaid"], {k: v for k, v in sb2[m["koaid"]].items() if not k.startswith("ccf")}, flush=True)
    tg = {}
    for m in prim:
        if m["koaid"] in tg or m["koaid"].split(".")[-1] not in [fr[0] for _, _, fr in all_frames()]: continue
        tg[m["koaid"]] = dict(name=m["name"], grid=teff_grid(m["night"], m["koaid"].split(".")[-1], m["v_raw"], m["sig_broad_gauss"], X=m["airmass"])[:6])
        print("grid", m["name"], tg[m["koaid"]]["grid"][:3], flush=True)
    res = dict(date=time.strftime("%Y-%m-%d"), koa_products="KOA level-1 for these frames holds only calibration lists and a QA file (no extracted spectra); reduced here from level 0",
               nights={k: dict(date=v["date"], setup=v["setup"], target=[koa_id(k, n) for n in v["target"]], refs={a: [koa_id(k, n) for n in b] for a, b in v["refs"].items()},
                               arcs=[koa_id(k, n) for n in v["arcs"]], flats=[koa_id(k, n) for n in v["flats"]]) for k, v in NIGHTS.items()},
               exposures=[{q: v for q, v in m.items() if q not in ("ccf", "rv_chunks", "tel_chunks")} for m in M],
               zero_point=zp, target=nights, vsini=vs, sb2=sb2, template_grid=tg)
    json.dump(res, open(HERE / "hires.json", "w"), indent=1, default=float)
    with open(HERE / "hires_rv.csv", "w") as fh:
        fh.write("koaid,bjd_tdb,rv_kms,rv_err_internal_kms,telluric_shift_kms,bc_kms,airmass,snr_px_median\n")
        for m in tgt: fh.write(f"{m['koaid']},{m['bjd_tdb']:.5f},{m['rv']:.3f},{m['rv_err']:.3f},{m['v_tel']:+.3f},{m['bc_kms']:+.3f},{m['airmass']:.2f},{m['snr_px_median']:.0f}\n")
    return res


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "reduce":
    import warnings; warnings.filterwarnings("ignore")
    for night, name, fr in all_frames():
        for n in fr:
            t = time.time(); r = reduce_frame(night, n)
            wi = [json.loads(str(r[k])) for k in r if k.startswith("WINFO")]
            print(night, name, n, f"{time.time() - t:.0f}s", "S/N", np.round(np.nanmedian(r["F"] / np.sqrt(np.where(r["V"] > 0, r["V"], np.nan)), axis=1)[[0, -1]]).tolist(),
                  [(w["arc"], w["n_lines"], round(w["rms_px"], 3)) for w in wi], flush=True)



# ------------------------------------------------------------------------------------------------ combination with Gaia DR4 and CfA
def combine():
    """K at the transit period and the long-period companion grid of s02_gaia.py, redone with the two HIRES epochs.
    HIRES zero point: free, or tied to the Gaia scale through the reference stars (prior = their mean offset and its error);
    night-to-night HIRES systematic = the extra scatter of the reference stars about Gaia DR3."""
    R = json.load(open(HERE / "hires.json")); fit = json.load(open(HERE / "fit_rho.json")); ga = json.load(open(HERE / "gaia.json"))
    P, T0 = fit["P_d"][1], fit["T0_btjd"][1]
    g = np.loadtxt(HERE / "gaia_epoch_rv.csv", delimiter=",", skiprows=1); c = np.loadtxt(HERE / "cfa_rv.csv", delimiter=",", skiprows=1)
    zp = R["zero_point"]
    # night-to-night systematic: the comparison stars show no excess scatter (Gaia DR3 errors 0.16-0.34 km/s), so they cannot
    # test below ~0.1 km/s, and the nightly means calibrated with the other arc move by up to 0.09 km/s: adopt a 0.10 km/s floor
    SYS_FLOOR = 0.10
    sys_ = max(zp["extra_scatter"], SYS_FLOOR)
    th, vh, eh = [], [], []
    for night, N in R["target"].items():
        v = np.array(N["exposure_rvs"]); sc = float(np.std(v, ddof=1)) / math.sqrt(len(v))
        th.append(N["bjd_tdb"]); vh.append(N["rv"]); eh.append(math.sqrt(N["rv_err_internal"] ** 2 + sc ** 2 + sys_ ** 2))
    th, vh, eh = map(np.array, (th, vh, eh))
    out = dict(sys_per_night=sys_, hires_epochs=[dict(bjd_tdb=float(a), rv=float(b), err=float(e_)) for a, b, e_ in zip(th, vh, eh)],
               hires_offset_prior=dict(mean=zp["mean_offset"], sigma=math.sqrt(zp["mean_offset_err"] ** 2)))
    vh_g = vh - zp["mean_offset"]                                          # on the Gaia DR3 scale
    sh_g = math.sqrt(zp["mean_offset_err"] ** 2)
    out["hires_on_gaia_scale"] = [dict(rv=float(a), err=float(math.hypot(b, sh_g))) for a, b in zip(vh_g, eh)]
    out["gaia_mean"] = ga["rv"]["gaia_mean"]; out["cfa_mean"] = ga["rv"]["cfa_mean"]
    out["hires_minus_gaia"] = [float(a - ga["rv"]["gaia_mean"]) for a in vh_g]
    out["hires_1997_minus_2000"] = float(vh[0] - vh[1]); out["hires_1997_minus_2000_err"] = float(math.hypot(eh[0], eh[1]))
    # K at the transit period (circular, phase from the transit ephemeris); one zero point per data set
    t = np.r_[g[:, 0], c[:, 0], th]; v = np.r_[g[:, 1], c[:, 1], vh]; e = np.r_[g[:, 2], c[:, 2], eh]
    ds = np.r_[np.zeros(len(g)), np.ones(len(c)), 2 * np.ones(len(th))]
    ph = ((t - 2457000 - T0) / P) % 1
    sig_phase_1997 = abs((th[0] - 2457000 - T0) / P) * fit["sigma_P_s"] / 86400 / P
    def kfit(sel, prior_h=None):
        cols = [(ds == k).astype(float) for k in (0, 1, 2) if (ds[sel] == k).any()]
        A = np.c_[np.array(cols).T, -np.sin(2 * np.pi * ph)][sel]; w = 1 / e[sel] ** 2; y = v[sel]
        M = A.T @ (A * w[:, None]); b = A.T @ (w * y)
        if prior_h is not None:                                            # Gaussian prior on (HIRES - Gaia) zero point
            ig, ih = 0, len(cols) - 1
            M[ig, ig] += 1 / prior_h[1] ** 2; M[ih, ih] += 1 / prior_h[1] ** 2; M[ig, ih] -= 1 / prior_h[1] ** 2; M[ih, ig] -= 1 / prior_h[1] ** 2
            b[ih] += prior_h[0] / prior_h[1] ** 2; b[ig] -= prior_h[0] / prior_h[1] ** 2
        cov = np.linalg.inv(M); beta = cov @ b
        chi = float((w * (y - A @ beta) ** 2).sum()); dof = max(1, sel.sum() - A.shape[1])
        sK = math.sqrt(cov[-1, -1]) * max(1.0, math.sqrt(chi / dof))
        return dict(K=float(beta[-1]), K_err=sK, K_3sigma=abs(float(beta[-1])) + 3 * sK, Mp_max_mjup_3sigma=(abs(float(beta[-1])) + 3 * sK) / ga["rv"]["kms_per_mjup"], chi2=chi, dof=int(dof))
    out["K_gaia_only"] = kfit(ds == 0)
    out["K_all_free_offsets"] = kfit(np.ones(ds.size, bool))
    out["K_all_hires_tied"] = kfit(np.ones(ds.size, bool), prior_h=(zp["mean_offset"], sh_g))
    out["hires_phases"] = [float(x) for x in ph[ds == 2]]; out["hires_phase_sigma_1997"] = float(sig_phase_1997)
    # long-period companions: exactly the s02 grid (same random orbits), with and without the HIRES epochs
    MSTAR = ga["rv"]["mstar_assumed"]
    masses = [0.08, 0.15, 0.3, 0.5]; seps = [0.5, 1, 2, 5, 10, 20, 50, 100]
    def grid(with_h, prior_h):
        rng = np.random.default_rng(7)
        tc, tg = c[:, 0], g[:, 0]
        t_all = np.r_[tc, tg] if not with_h else np.r_[tc, tg, th]
        e_all = np.r_[c[:, 2], g[:, 2]] if not with_h else np.r_[c[:, 2], g[:, 2], eh]
        grp = np.r_[np.zeros(tc.size), np.ones(tg.size)] if not with_h else np.r_[np.zeros(tc.size), np.ones(tg.size), 2 * np.ones(th.size)]
        X = np.array([(grp == k).astype(float) for k in range(3 if with_h else 2)]).T
        Wt = 1 / e_all ** 2
        Pr = np.zeros((X.shape[1], X.shape[1])); Pr[[0, 1], [0, 1]] += 1 / 0.3 ** 2; Pr[0, 1] -= 1 / 0.3 ** 2; Pr[1, 0] -= 1 / 0.3 ** 2
        if with_h:
            Pr[1, 1] += 1 / prior_h ** 2; Pr[2, 2] += 1 / prior_h ** 2; Pr[1, 2] -= 1 / prior_h ** 2; Pr[2, 1] -= 1 / prior_h ** 2
        Mx = X.T @ (X * Wt[:, None]) + Pr
        res = {}
        for m in masses:
            for a in seps:
                Pyr = math.sqrt(a ** 3 / (MSTAR + m)); Kc = 29.78 * m / math.sqrt((MSTAR + m) * a)
                det = 0
                for _ in range(400):
                    inc = math.acos(rng.uniform(0, 1)); phi = rng.uniform(0, 2 * math.pi)
                    vv = Kc * math.sin(inc) * np.sin(2 * np.pi * t_all / (Pyr * 365.25) + phi)
                    cc = np.linalg.solve(Mx, X.T @ (Wt * vv))
                    d2 = float((Wt * (vv - X @ cc) ** 2).sum() + cc @ Pr @ cc)
                    det += d2 > 25
                res[f"{m}Msun@{a}au"] = det / 400
        return res
    out["grid_rule"] = "fraction of 400 random circular orbits (same draws as s02) with chi2 excess > 25 over a constant; CfA-Gaia offset prior 0.3 km/s as in s02"
    out["grid_without_hires"] = grid(False, None)
    out["grid_hires_tied"] = grid(True, sh_g if sh_g > 0 else 0.1)
    out["grid_hires_free"] = grid(True, 100.0)
    out["grid_reproduces_s02"] = all(abs(out["grid_without_hires"][k] - ga["companion_grid"]["frac_detected"][k]) < 1e-9 for k in out["grid_without_hires"])
    out["masses_msun"] = masses; out["seps_au"] = seps
    R["combined"] = out
    json.dump(R, open(HERE / "hires.json", "w"), indent=1, default=float)
    for k in ("K_gaia_only", "K_all_free_offsets", "K_all_hires_tied"): print(k, out[k])
    print("HIRES on Gaia scale", out["hires_on_gaia_scale"], "minus Gaia mean", out["hires_minus_gaia"], "grid reproduces s02:", out["grid_reproduces_s02"])
    for lab in ("grid_without_hires", "grid_hires_tied", "grid_hires_free"):
        print(lab); [print(f"  {m:4.2f} Msun: " + "  ".join(f"{a}au {out[lab][f'{m}Msun@{a}au']:.2f}" for a in seps)) for m in masses]
    return out


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "analyse":
    analyse()


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "combine":
    combine()
