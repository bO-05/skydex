"""Skydex entry, step 3: archival-plate check for a background star at the TESS-epoch position (audit action 6).

TIC 235941358 moves 269 mas/yr.  On the 1953 POSS-I plates it sits ~18" from where it was during TESS (2019-2024),
so the plates show the sky at the TESS-epoch position without the target on top of it.
For each DSS plate (STScI DSS cutouts, 4'x4'):
  1. propagate Gaia DR3 stars (G < 21) to the plate epoch, refine the plate WCS with an affine fit to their centroids;
  2. subtract the target's own azimuthal profile (median in annuli around its plate-epoch centroid);
  3. measure the aperture sum at the TESS-epoch positions (2019.6, 2022.0, 2024.9) and compare with the scatter of the
     same aperture around the same ring (empirical noise including the target's halo);
  4. calibrate aperture sums to Gaia G with isolated field stars, convert the 3-sigma (and 5-sigma) noise to a G limit;
  5. positive control: inject a copy of a real field star of G ~ 18 at the TESS-epoch position and re-measure.
usage: python skydex/tic235941358/s03_archival.py   (downloads into out/skydex/raw/, writes archival.json + archival_<plate>.png)
"""
import csv, io, json, math, urllib.parse, urllib.request, warnings
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; HERE.mkdir(parents=True, exist_ok=True)
RAW = HERE / "raw"; RAW.mkdir(exist_ok=True)
GAIA_ID = 2294770622181866496
PLATES = ["poss1_red", "poss1_blue", "poss2ukstu_red", "poss2ukstu_blue", "poss2ukstu_ir"]
TESS_EPOCHS = [2019.6, 2022.0, 2024.95]
UA = {"User-Agent": "catalog-check-script/0.1"}


def gaia_field():
    fn = RAW / "gaia_dr3_field.csv"
    if not fn.exists():
        adql = ("SELECT source_id, ra, dec, pmra, pmdec, parallax, phot_g_mean_mag, bp_rp FROM gaiadr3.gaia_source WHERE "
                "1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 295.0799, 79.7202, 0.045)) AND phot_g_mean_mag < 21")
        url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql})
        fn.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read())
    rows = list(csv.DictReader(open(fn)))
    f = lambda r, k: float(r[k]) if r[k] not in ("", None) else 0.0
    return [dict(id=int(r["source_id"]), ra=f(r, "ra"), dec=f(r, "dec"), pmra=f(r, "pmra"), pmdec=f(r, "pmdec"), g=f(r, "phot_g_mean_mag")) for r in rows]


def at_epoch(s, year):
    dt = year - 2016.0
    return s["ra"] + s["pmra"] * dt / 3.6e6 / math.cos(math.radians(s["dec"])), s["dec"] + s["pmdec"] * dt / 3.6e6


def plate(v):
    fn = RAW / f"dss_{v}.fits"
    if not fn.exists():
        url = f"https://archive.stsci.edu/cgi-bin/dss_search?v={v}&r=295.0780&d=79.7197&e=J2000&h=4&w=4&f=fits&c=none"
        fn.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read())
    h = fits.open(fn)[0]
    d = h.data.astype(float)
    date = h.header["DATE-OBS"][:10]
    return d, h.header, Time(date).decimalyear


def centroid(img, x, y, r=3):
    xi, yi = int(round(x)), int(round(y))
    if xi - r < 0 or yi - r < 0 or xi + r >= img.shape[1] or yi + r >= img.shape[0]: return None
    cut = img[yi - r:yi + r + 1, xi - r:xi + r + 1]
    cut = cut - np.median(img[max(0, yi - 4 * r):yi + 4 * r, max(0, xi - 4 * r):xi + 4 * r])
    cut = np.clip(cut, 0, None)
    if cut.sum() <= 0: return None
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    return xi + (xx * cut).sum() / cut.sum(), yi + (yy * cut).sum() / cut.sum()


def aperture(img, x, y, r_ap, r_in, r_out):
    yy, xx = np.indices(img.shape)
    rr = np.hypot(xx - x, yy - y)
    ap = rr < r_ap; an = (rr > r_in) & (rr < r_out)
    return float((img[ap] - np.median(img[an])).sum()), int(ap.sum())


stars = gaia_field()
tgt = [s for s in stars if s["id"] == GAIA_ID][0]
result = dict(target_gaia_dr3=str(GAIA_ID), tess_epochs=TESS_EPOCHS, plates={})
for v in PLATES:
    img, hdr, year = plate(v)
    w = WCS(hdr)
    scale = float(np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600)
    # 1. refine WCS: affine map predicted -> measured pixel for unblended Gaia stars G 11-17
    pred, meas = [], []
    for s in stars:
        if not (11 < s["g"] < 17) or s["id"] == GAIA_ID: continue
        ra, de = at_epoch(s, year)
        x, y = w.all_world2pix(ra, de, 0)
        others = [o for o in stars if o is not s and o["g"] < s["g"] + 2 and math.hypot((o["ra"] - s["ra"]) * math.cos(math.radians(s["dec"])), o["dec"] - s["dec"]) * 3600 < 12]
        if others: continue
        c = centroid(img, float(x), float(y), r=max(2, int(round(4 / scale))))
        if c and math.hypot(c[0] - x, c[1] - y) < 8 / scale: pred.append((float(x), float(y))); meas.append(c)
    pred, meas = np.array(pred), np.array(meas)
    A = np.c_[pred, np.ones(len(pred))]
    cx, *_ = np.linalg.lstsq(A, meas[:, 0], rcond=None); cy, *_ = np.linalg.lstsq(A, meas[:, 1], rcond=None)
    res = np.hypot(A @ cx - meas[:, 0], A @ cy - meas[:, 1]) * scale
    def to_pix(ra, de):
        x, y = w.all_world2pix(ra, de, 0); return float(np.r_[x, y, 1][:3] @ cx), float(np.r_[x, y, 1][:3] @ cy)
    # 2. target profile subtraction around its plate-epoch centroid
    tx0, ty0 = to_pix(*at_epoch(tgt, year))
    c = centroid(img, tx0, ty0, r=max(3, int(round(6 / scale)))) or (tx0, ty0)
    tx, ty = c
    yy, xx = np.indices(img.shape)
    rr = np.hypot(xx - tx, yy - ty); th = np.arctan2(yy - ty, xx - tx)
    mask_other = np.zeros(img.shape, bool)
    for s in stars:
        if s["id"] == GAIA_ID or s["g"] > 20.5: continue
        sx, sy = to_pix(*at_epoch(s, year))
        mask_other |= np.hypot(xx - sx, yy - sy) < max(2.5, (5 if s["g"] < 15 else 3) / scale)
    prof = np.zeros(img.shape)
    edges = np.arange(0, 60 / scale, 0.5)
    for a, b in zip(edges[:-1], edges[1:]):
        m = (rr >= a) & (rr < b)
        mm = m & ~mask_other
        if mm.sum() >= 5: prof[m] = np.median(img[mm])
    far = rr >= edges[-1]
    prof[far] = np.median(img[far & ~mask_other])
    resid = img - prof
    r_ap = max(1.5, 2.5 / scale)
    # 4. calibration with isolated field stars: aperture sum on the ORIGINAL image with local annulus
    cal = []
    for s in stars:
        if s["id"] == GAIA_ID or not (14 < s["g"] < 20.6): continue
        if math.hypot((s["ra"] - tgt["ra"]) * math.cos(math.radians(tgt["dec"])), s["dec"] - tgt["dec"]) * 3600 < 30: continue
        if any(o is not s and math.hypot((o["ra"] - s["ra"]) * math.cos(math.radians(s["dec"])), o["dec"] - s["dec"]) * 3600 < 10 and o["g"] < s["g"] + 3 for o in stars): continue
        sx, sy = to_pix(*at_epoch(s, year))
        if not (10 < sx < img.shape[1] - 10 and 10 < sy < img.shape[0] - 10): continue
        fl, _ = aperture(img, sx, sy, r_ap, r_ap + 3, r_ap + 8)
        cal.append((s["g"], fl, sx, sy))
    cal = np.array(cal)
    okc = cal[:, 1] > 0
    gfit = np.polyfit(np.log10(cal[okc, 1]), cal[okc, 0], 2)
    g_of = lambda fl: float(np.polyval(gfit, math.log10(fl))) if fl > 0 else 99.0
    cal_rms = float(np.std(cal[okc, 0] - np.polyval(gfit, np.log10(cal[okc, 1]))))
    # 3. measurement at the TESS-epoch positions, noise from the same ring
    meas_rows = []
    for ep in TESS_EPOCHS:
        px, py = to_pix(*at_epoch(tgt, ep))
        R = math.hypot(px - tx, py - ty); ang0 = math.atan2(py - ty, px - tx)
        fl, n = aperture(resid, px, py, r_ap, r_ap + 3, r_ap + 8)
        ring = []
        for k in range(24):
            a = ang0 + 2 * math.pi * (k + 0.5) / 24
            qx, qy = tx + R * math.cos(a), ty + R * math.sin(a)
            if np.hypot(qx - px, qy - py) < 3 * r_ap: continue
            if mask_other[int(round(qy)), int(round(qx))]: continue
            ring.append(aperture(resid, qx, qy, r_ap, r_ap + 3, r_ap + 8)[0])
        sd = float(1.4826 * np.median(np.abs(np.array(ring) - np.median(ring))))
        meas_rows.append(dict(epoch=ep, sep_from_plate_image_arcsec=R * scale, flux=fl, ring_sd=sd, snr=fl / sd if sd > 0 else None,
                              n_ring=len(ring), G_limit_3sigma=g_of(3 * sd), G_limit_5sigma=g_of(5 * sd)))
    # 5. positive control: inject a real G~18 star (nearest isolated one) at the 2022.0 position
    inj = None
    cands = cal[(cal[:, 0] > 17.5) & (cal[:, 0] < 18.5)]
    if len(cands):
        gI, flI, sx, sy = cands[np.argmin(np.abs(cands[:, 0] - 18.0))]
        r = int(round(4 * r_ap)); xi, yi = int(round(sx)), int(round(sy))
        stamp = img[yi - r:yi + r + 1, xi - r:xi + r + 1] - np.median(img[yi - 3 * r:yi + 3 * r, xi - 3 * r:xi + 3 * r])
        px, py = to_pix(*at_epoch(tgt, 2022.0)); pxi, pyi = int(round(px)), int(round(py))
        res2 = resid.copy(); res2[pyi - r:pyi + r + 1, pxi - r:pxi + r + 1] += stamp
        fl2, _ = aperture(res2, px, py, r_ap, r_ap + 3, r_ap + 8)
        m22 = [m for m in meas_rows if m["epoch"] == 2022.0][0]
        inj = dict(injected_star_G=float(gI), recovered_snr=(fl2 - m22["flux"]) / m22["ring_sd"] if m22["ring_sd"] > 0 else None,
                   total_snr_with_injection=fl2 / m22["ring_sd"] if m22["ring_sd"] > 0 else None)
    result["plates"][v] = dict(survey=hdr.get("SURVEY"), plate_id=hdr.get("PLATEID"), emulsion=hdr.get("EMULSION"), date=hdr["DATE-OBS"][:10],
                               epoch=year, scale_arcsec_px=scale, wcs_stars=len(pred), wcs_rms_arcsec=float(np.sqrt(np.mean(res ** 2))),
                               target_offset_from_gaia_prediction_arcsec=math.hypot(tx - tx0, ty - ty0) * scale,
                               aperture_radius_arcsec=r_ap * scale, calibration_stars=int(okc.sum()), calibration_rms_mag=cal_rms,
                               at_tess_positions=meas_rows, injection=inj)
    pr = result["plates"][v]
    print(f"{v} {pr['date']} ({year:.2f}) scale {scale:.2f}\"/px, WCS {len(pred)} stars rms {pr['wcs_rms_arcsec']:.2f}\", target offset {pr['target_offset_from_gaia_prediction_arcsec']:.2f}\", "
          f"cal {okc.sum()} stars rms {cal_rms:.2f} mag")
    for m in meas_rows:
        print(f"   TESS {m['epoch']}: {m['sep_from_plate_image_arcsec']:.1f}\" from the plate image; S/N {m['snr']:+.2f} (ring n={m['n_ring']}); limit G > {m['G_limit_3sigma']:.1f} (3 sig), {m['G_limit_5sigma']:.1f} (5 sig)")
    if inj: print(f"   injection of a G={inj['injected_star_G']:.1f} star: recovered at S/N {inj['recovered_snr']:.1f}")
    # diagnostic picture (original and profile-subtracted), not for redistribution
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        half = int(40 / scale); px, py = to_pix(*at_epoch(tgt, 2022.0))
        sl = (slice(int(ty) - half, int(ty) + half), slice(int(tx) - half, int(tx) + half))
        fig, ax = plt.subplots(1, 2, figsize=(9, 4.6))
        for a, im, t in ((ax[0], img, "plate"), (ax[1], resid, "target profile subtracted")):
            cut = im[sl]; lo, hi = np.percentile(cut, [5, 99.5])
            a.imshow(cut, origin="lower", cmap="gray_r", vmin=lo, vmax=hi, extent=(-half * scale, half * scale, -half * scale, half * scale))
            for ep in TESS_EPOCHS:
                ex, ey = to_pix(*at_epoch(tgt, ep))
                a.add_patch(plt.Circle(((ex - tx) * scale, (ey - ty) * scale), r_ap * scale, fill=False, color="r", lw=0.8))
            a.set_title(f"{v} {pr['date']}: {t}", fontsize=8); a.set_xlabel("x offset (arcsec)")
        fig.tight_layout(); fig.savefig(HERE / f"archival_{v}.png", dpi=110); plt.close(fig)
    except Exception as ex:
        print("plot failed:", ex)
json.dump(result, open(HERE / "archival.json", "w"), indent=1)
