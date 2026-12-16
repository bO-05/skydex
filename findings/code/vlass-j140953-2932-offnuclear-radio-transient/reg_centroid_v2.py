"""Independent re-vet of J140953: free-position beam fits on each ASKAP cutout, registered to FIRST compact sources.
v2 (2026-12-15): (1) beam orientation fixed: the fitted elliptical beam now has its major axis at BPA east of north for
CDELT1 < 0 images (x increases westward), i.e. th = +BPA. v1 used th = -BPA, which mirrors the major axis (PA -> -BPA).
Pass --mirrored to reproduce v1 exactly. (2) Every intermediate is written to a JSON log: accepted FIRST references and
their fitted offsets, per-epoch registration shift and error, target fit parameters, local rms, error covariance, offsets.
Usage: python reg_centroid_v2.py <first.tsv> <cutout_dir> <out.json> [--mirrored]
  first.tsv: VizieR VIII/92/first14 ASU-TSV cone (10' radius around 212.47423 +29.54378 deg, all columns sorted by distance)
  cutout_dir: the CASDA 9' Stokes-I cutouts listed in the entry's data_inputs"""
import sys, glob, json, numpy as np, warnings
warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
from scipy.optimize import least_squares
MIRRORED = "--mirrored" in sys.argv
c0 = np.cos(np.radians(29.54378))
VL = (212.4742308 + 0.42/3600/c0, 29.5437779 - 0.06/3600)
NUC = (212.473500, 29.543673); COMP = (212.47430001, 29.54283834)
def en(a, b): return np.array([(a[0]-b[0])*np.cos(np.radians(b[1]))*3600, (a[1]-b[1])*3600])
def model(p, X, Y, sx, sy, th):
    A, x0, y0, c = p; dx, dy = X-x0, Y-y0
    xr = dx*np.cos(th)+dy*np.sin(th); yr = -dx*np.sin(th)+dy*np.cos(th)
    return A*np.exp(-0.5*((xr/sx)**2+(yr/sy)**2))+c
def freefit(img, x, y, sx, sy, th, half):
    xi, yi = int(round(x)), int(round(y))
    if xi-half < 0 or yi-half < 0 or xi+half >= img.shape[1] or yi+half >= img.shape[0]: return None
    sub = img[yi-half:yi+half+1, xi-half:xi+half+1]; Y, X = np.mgrid[yi-half:yi+half+1, xi-half:xi+half+1]
    m = np.isfinite(sub)
    if m.sum() < 20: return None
    r = least_squares(lambda p: (model(p, X, Y, sx, sy, th)-sub)[m], [np.nanmax(sub), x, y, 0],
                      bounds=([-np.inf, x-1.5*sx, y-1.5*sy, -np.inf], [np.inf, x+1.5*sx, y+1.5*sy, np.inf]))
    return r.x
# FIRST compact references
rows = [l.split("\t") for l in open(sys.argv[1]) if l[:1].isdigit() or (l[:1] == " " and l.strip()[:1].isdigit())]
refs = []
for r in rows:
    try:
        sc = SkyCoord(r[4], r[5], unit=(u.hourangle, u.deg)); fp = float(r[7]); maj = float(r[10])
    except Exception: continue
    if fp > 1.3 and maj < 4 and float(r[0]) > 30: refs.append((sc.ra.deg, sc.dec.deg, fp))
print("FIRST compact refs (Fpeak>1.3 mJy, Maj<4\"):", len(refs))
out = []; LOG = {"mirrored_beam": MIRRORED, "refs": refs, "epochs": []}
for f in sorted(glob.glob(sys.argv[2] + "/*.fits")):
    h = fits.getheader(f); img = np.squeeze(fits.getdata(f)).astype(float); w = WCS(h).celestial
    pix = abs(h["CDELT2"])*3600; fw = 2*np.sqrt(2*np.log(2))
    sx, sy = h["BMIN"]*3600/pix/fw, h["BMAJ"]*3600/pix/fw; th = (-1 if MIRRORED else 1) * np.deg2rad(h["BPA"])
    half = int(np.ceil(1.0*h["BMAJ"]*3600/pix)); name = f.split("/")[-1][:28]
    offs = []; used = []
    for ra, de, fp in refs:
        x, y = map(float, w.world_to_pixel_values(ra, de)); p = freefit(img, x, y, sx, sy, th, half)
        if p is None or p[0] < 0.8e-3: continue
        c = w.pixel_to_world_values(p[1], p[2]); offs.append(en(c, (ra, de))); used.append([ra, de, fp, float(p[0]*1e3)] + [float(v) for v in offs[-1]])
    if len(offs) < 2: print(name, "too few refs", len(offs)); continue
    offs = np.array(offs); reg = np.median(offs, axis=0); rerr = 1.2533*offs.std(axis=0)/np.sqrt(len(offs))
    x, y = map(float, w.world_to_pixel_values(*VL)); p = freefit(img, x, y, sx, sy, th, half)
    if p is None: print(name, "target no coverage"); continue
    # local rms from annulus pixels
    yy, xx = np.indices(img.shape); rr = np.hypot(xx-x, yy-y)*pix; ann = img[(rr > 60) & (rr < 180) & np.isfinite(img)]
    rms = 1.4826*np.median(np.abs(ann-np.median(ann))); snr = p[0]/rms
    c = np.array(w.pixel_to_world_values(p[1], p[2])); dv = en(c, VL) - reg; dn = en(c, NUC) - reg; dc = en(c, COMP) - reg
    # error ellipse: 0.6*theta/SNR along major (PA=BPA) and minor, + registration error, + 0.3" floor
    smaj, smin = 0.6*h["BMAJ"]*3600/snr, 0.6*h["BMIN"]*3600/snr; pa = np.radians(h["BPA"])
    R = np.array([[np.sin(pa), np.cos(pa)], [np.cos(pa), -np.sin(pa)]])  # columns: major dir (E,N), minor dir
    C = R @ np.diag([smaj**2, smin**2]) @ R.T + np.diag(rerr**2) + 0.3**2*np.eye(2)
    chi = lambda v: np.sqrt(v @ np.linalg.solve(C, v))
    out.append((dv, dn, dc, C))
    LOG["epochs"].append(dict(image=name, BMAJ=h["BMAJ"]*3600, BMIN=h["BMIN"]*3600, BPA=h["BPA"], CDELT1=h["CDELT1"],
        refs_used=[dict(ra=u_[0], dec=u_[1], first_fpeak_mJy=u_[2], askap_peak_mJy=u_[3], dE=u_[4], dN=u_[5]) for u_ in used],
        reg_shift_EN=[float(v) for v in reg], reg_err_EN=[float(v) for v in rerr], target_peak_mJy=float(p[0]*1e3),
        target_pix=[float(p[1]), float(p[2])], rms_mJy=float(rms*1e3), snr=float(snr),
        sig_major=float(smaj), sig_minor=float(smin), cov_EN=[[float(v) for v in row] for row in C],
        off_vlass_EN=[float(v) for v in dv], off_nucleus_EN=[float(v) for v in dn], off_companion_EN=[float(v) for v in dc],
        dist2d_vlass=float(chi(dv)), dist2d_nucleus=float(chi(dn)), dist2d_companion=float(chi(dc))))
    print("%-28s S=%.2f mJy SNR=%4.1f nref=%2d reg=(%+.2f,%+.2f)±(%.2f,%.2f)  ΔVLASS=%.2f\" (%.1fσ)  Δnuc=%.2f\" (%.1fσ)  Δcomp=%.2f\" (%.1fσ)" % (
        name, p[0]*1e3, snr, len(offs), *reg, *rerr, np.hypot(*dv), chi(dv), np.hypot(*dn), chi(dn), np.hypot(*dc), chi(dc)))
W = sum(np.linalg.inv(C) for *_, C in out); Cm = np.linalg.inv(W)
for k, lab in enumerate(["VLASS (Gaia-tied)", "PS1 nucleus", "companion QSO"]):
    m = Cm @ sum(np.linalg.inv(o[3]) @ o[k] for o in out)
    d2 = float(np.sqrt(m @ W @ m)); LOG.setdefault("weighted_mean", {})[lab] = dict(EN=[float(v) for v in m], sep=float(np.hypot(*m)), dist2d=d2, p_chi2_2dof=float(np.exp(-d2**2/2)))
    print("weighted mean offset from %-18s: E %+.2f N %+.2f  = %.2f\"  (2-D distance %.2f; chi2(2 dof) tail p = %.3g)" % (lab, m[0], m[1], np.hypot(*m), d2, np.exp(-d2**2/2)))
print("nucleus-to-VLASS separation: %.2f\"" % np.hypot(*en(VL, NUC)))
json.dump(LOG, open(sys.argv[3], "w"), indent=1)
