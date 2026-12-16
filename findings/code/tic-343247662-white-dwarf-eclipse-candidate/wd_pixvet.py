"""Pixel-level + high-cadence vetting of a WD eclipse candidate.
1) 20-s SPOC light curves (if any): fold at the refined ephemeris -> eclipse profile, duration, depth, ingress shape.
2) 2-min SPOC target-pixel files: per-pixel out-of-eclipse minus in-eclipse difference image (stacked over all
   eclipses), its flux-weighted centroid and the per-pixel difference SNR; compared with the WCS pixel positions of the
   target and of every Gaia DR3 neighbour (G < 19) within 60". The eclipse is on the target only if the difference
   image peaks on the target pixel and its centroid agrees with the target position better than with any neighbour.
3) Period refinement on all 120-s + 20-s data (fine scan near P0).
Writes outputs/wd_pixvet/tic<TIC>.png + .json.
Usage: wd_pixvet.py <tic> <P0_d> <T0_btjd> <half_window_min>"""
import io
import json
import sys
import tempfile
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import requests  # noqa: E402
from astropy.io import fits  # noqa: E402
from astropy.wcs import WCS  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tessidx import fetch, read_lc  # noqa: E402

tic, P0, T0, HW = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]) / 1440
OUT = Path("outputs/wd_pixvet"); OUT.mkdir(parents=True, exist_ok=True)
tmp = Path(tempfile.mkdtemp(prefix=f"pixvet_{tic}_"))
ix = pd.read_parquet("data/tess_lc_index.parquet")
ix = ix[ix.tic == tic]
res = {"tic": tic}

# ---- light curves (all cadences) and period refinement
lcs = []
for r in ix.itertuples():
    p = fetch(r.fname, tmp)
    d = read_lc(p)
    d["cad"] = r.cadence
    lcs.append(d)
    p.unlink(missing_ok=True)
res["sectors"] = sorted({(d["sector"], d["cad"]) for d in lcs})
t = np.concatenate([d["t"] for d in lcs]); f = np.concatenate([d["f"] for d in lcs]); e = np.concatenate([d["e"] for d in lcs])
w = 1 / e ** 2
best = (np.inf, P0, T0)
for P in np.linspace(P0 - 3e-6, P0 + 3e-6, 241):
    for dt0 in np.linspace(-2 / 1440, 2 / 1440, 25):
        ph = ((t - (T0 + dt0)) / P + 0.5) % 1 - 0.5
        inn = np.abs(ph * P) < 0.5 / 1440 * 1.0 + 0.0     # +-30 s core
        if inn.sum() < 20:
            continue
        s = np.average(f[inn], weights=w[inn])
        if s < best[0]:
            best = (s, P, T0 + dt0)
_, P, T0r = best
res.update(P_d=P, P_h=P * 24, T0=T0r)
ph = ((t - T0r) / P + 0.5) % 1 - 0.5
dtm = ph * P * 1440                                     # minutes from mid-eclipse

# ---- 20-s profile
fig, ax = plt.subplots(1, 3, figsize=(17, 4.6))
for cad, col in (("120s", "0.6"), ("20s", "k")):
    sel = np.concatenate([np.full(len(d["t"]), d["cad"] == cad) for d in lcs])
    m = sel & (np.abs(dtm) < 15)
    if not m.any():
        continue
    edges = np.arange(-15, 15.01, 1 / 3 if cad == "20s" else 1.0)
    bi = np.digitize(dtm[m], edges) - 1
    ok = (bi >= 0) & (bi < len(edges) - 1)
    sw = np.bincount(bi[ok], w[m][ok], len(edges) - 1); sf = np.bincount(bi[ok], (w * f)[m][ok], len(edges) - 1)
    cen = 0.5 * (edges[1:] + edges[:-1]); good = sw > 0
    prof = sf[good] / sw[good]
    ax[0].plot(cen[good], prof, ".-", color=col, ms=3, label=f"{cad} binned")
    if cad == "20s":
        oot = np.abs(cen[good]) > 6
        base = np.median(prof[oot])
        lvl = base - 0.5 * (base - prof.min())
        below = cen[good][prof < lvl]
        res.update(depth_20s=float(1 - prof.min() / base), fwhm_min_20s=float(below.max() - below.min() + 1 / 3) if len(below) else np.nan,
                   n_in_20s=int((np.abs(dtm[m]) < 0.5).sum()))
        # total duration: first/last bins below base - 3 sigma of the out-of-eclipse bins
        sig = 1.4826 * np.median(np.abs(prof[oot] - base))
        dip = cen[good][prof < base - 3 * sig]
        res["t14_min_20s"] = float(dip.max() - dip.min() + 1 / 3) if len(dip) else np.nan
ax[0].set_xlabel("minutes from mid-eclipse"); ax[0].set_ylabel("PDCSAP rel. flux (crowding-corrected)")
ax[0].legend(); ax[0].set_title(f"TIC {tic}  P={P * 24:.5f} h")

# ---- difference image from the 2-min TPFs
nb = None
try:
    q = (f"SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag AS g FROM gaiadr3.gaia_source WHERE "
         f"1=CONTAINS(POINT(ra,dec), CIRCLE({lcs[0]['ra']},{lcs[0]['dec']},{60 / 3600})) AND phot_g_mean_mag < 19")
    rr = requests.post("https://gea.esac.esa.int/tap-server/tap/sync",
                       data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=120)
    nb = pd.read_csv(io.StringIO(rr.text), dtype={"source_id": "int64"})
except Exception as ex:  # noqa: BLE001
    res["gaia_err"] = str(ex)[:100]
D_all, N_all, S_all = [], [], []
cards = []
for r in ix[ix.cadence == "120s"].itertuples():
    fn = r.fname.replace("_lc.fits", "_tp.fits")
    try:
        p = fetch(fn, tmp)
    except Exception as ex:  # noqa: BLE001
        cards.append(dict(sector=int(r.sector), err=str(ex)[:80])); continue
    with fits.open(p, memmap=False) as h:
        d = h[1].data; hdr = h[2].header; ap = h[2].data
        tt, fl, q_ = np.asarray(d["TIME"], float), np.asarray(d["FLUX"], float), np.asarray(d["QUALITY"], int)
        wcs = WCS(hdr)
    p.unlink(missing_ok=True)
    ok = np.isfinite(tt) & (q_ == 0) & np.all(np.isfinite(fl.reshape(len(tt), -1)), axis=1)
    tt, fl = tt[ok], fl[ok]
    pht = (((tt - T0r) / P + 0.5) % 1 - 0.5) * P * 1440
    inn = np.abs(pht) < HW * 1440
    out = (np.abs(pht) > 6) & (np.abs(pht) < 25)
    if inn.sum() < 10:
        continue
    diff = np.nanmean(fl[out], axis=0) - np.nanmean(fl[inn], axis=0)          # positive where light is lost
    err = np.nanstd(fl[out], axis=0) * np.sqrt(1 / inn.sum() + 1 / out.sum())
    snr = diff / err
    yy, xx = np.mgrid[:diff.shape[0], :diff.shape[1]]
    pos = np.clip(diff, 0, None)
    cx, cy = float((pos * xx).sum() / pos.sum()), float((pos * yy).sum() / pos.sum())
    peak = np.unravel_index(np.nanargmax(snr), snr.shape)
    tx, ty = wcs.all_world2pix([[lcs[0]["ra"], lcs[0]["dec"]]], 0)[0]
    card = dict(sector=int(r.sector), n_in=int(inn.sum()), peak_px=(int(peak[1]), int(peak[0])), peak_snr=float(snr[peak]),
                target_px=(round(float(tx), 2), round(float(ty), 2)), diff_centroid=(round(cx, 2), round(cy, 2)),
                offset_px=float(np.hypot(cx - tx, cy - ty)))
    if nb is not None and len(nb):
        npx = wcs.all_world2pix(nb[["ra", "dec"]].to_numpy(), 0)
        dd = np.hypot(npx[:, 0] - cx, npx[:, 1] - cy)
        j = int(np.argmin(dd))
        card.update(nearest_gaia_to_centroid=int(nb.source_id.iloc[j]), nearest_G=float(nb.g.iloc[j]),
                    nearest_offset_px=float(dd[j]))
    cards.append(card)
    D_all.append(diff); S_all.append(snr); N_all.append((wcs, tx, ty, cx, cy, int(r.sector)))
res["tpf"] = cards
if S_all:
    k = int(np.argmax([c.get("n_in", 0) for c in cards if "n_in" in c]))
    wcs, tx, ty, cx, cy, sec = N_all[k]
    for a_, img, lab in ((ax[1], D_all[k], "out-minus-in difference (e-/s)"), (ax[2], S_all[k], "difference SNR")):
        im = a_.imshow(img, origin="lower", cmap="viridis"); plt.colorbar(im, ax=a_)
        a_.plot(tx, ty, "r*", ms=14, label="target (WCS)"); a_.plot(cx, cy, "wx", ms=12, label="diff centroid")
        if nb is not None and len(nb):
            npx = wcs.all_world2pix(nb[["ra", "dec"]].to_numpy(), 0)
            a_.scatter(npx[:, 0], npx[:, 1], s=np.clip(200 - 10 * (nb.g - 10) ** 1.3, 8, 200), facecolors="none",
                       edgecolors="w", label="Gaia G<19")
        a_.set_xlim(-0.5, img.shape[1] - 0.5); a_.set_ylim(-0.5, img.shape[0] - 0.5)
        a_.set_title(f"S{sec}: {lab}")
    ax[1].legend(fontsize=7, loc="upper right")
if nb is not None:
    res["gaia_neighbours_60arcsec"] = nb.sort_values("g").head(12).to_dict(orient="records")
fig.tight_layout(); fig.savefig(OUT / f"tic{tic}.png", dpi=95); plt.close(fig)
json.dump(res, open(OUT / f"tic{tic}.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
print(json.dumps({k_: v for k_, v in res.items() if k_ != "gaia_neighbours_60arcsec"}, indent=1, default=str))
