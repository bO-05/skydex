#!/usr/bin/env python3
"""Validation: PSF centre in every prior sector + out-of-eclipse light
centroid orientation check + neighbour/target QLP fold depths."""
import os, io, warnings
import numpy as np, pandas as pd
from astropy.io import fits
import run_s111_psf as R
warnings.filterwarnings("ignore")
OUT = R.OUT
rows = []
for sector in [10,11,37,64,99,100,101,111]:
    code, cut = R.fetch_cutout(sector)
    if cut is None:
        rows.append(dict(sector=sector, status=f"http {code}")); continue
    t, flux, q, hdr, name = cut
    ok = np.isfinite(t) & (q==0) & np.isfinite(flux).all(axis=(1,2))
    t, flux = t[ok], flux[ok]
    o = np.argsort(t); t, flux = t[o], flux[o]
    flat = flux.reshape(len(t), -1)
    W, tx, ty = R.interp_matrix(hdr)
    inn, out, cyc = R.masks(t)
    D = R.diff_image(flat, W, tx, ty, inn, out)
    free = R.psf_fit(D); ft = R.psf_fit(D,(0,0)); fn = R.psf_fit(D,R.NB)
    # out-of-eclipse light image on sky grid: centroid + Gaussian centre
    yy, xx = np.mgrid[0:11,0:11]
    win = ((np.abs(xx-tx)<=2.5)&(np.abs(yy-ty)<=2.5)).ravel()
    oi = flat[out].mean(axis=0)
    O = (W @ oi)/oi[win].sum()
    edge = ((R.GX**2+R.GY**2)>36.0**2).ravel()
    O = O - np.median(O[edge])
    ofit = R.psf_fit(O)
    w = np.where(R.GMASK.ravel(), np.clip(O,0,None), 0)
    ocx = float((w*R.GX.ravel()).sum()/w.sum()); ocy = float((w*R.GY.ravel()).sum()/w.sum())
    i2, o2, _ = R.masks(t, shift=0.25)
    Dn = R.diff_image(flat, W, tx, ty, i2, o2)
    null = R.psf_fit(Dn)
    row = dict(sector=sector, status="ok", camera=hdr.get("CAMERA"), ccd=hdr.get("CCD"),
               span_d=float(t.max()-t.min()), n_in=int(inn.sum()),
               amp_ppm=free["amp"]*1e6, x_arcsec=free["x_arcsec"], y_arcsec=free["y_arcsec"],
               offset_arcsec=float(np.hypot(free["x_arcsec"],free["y_arcsec"])),
               dist_neighbour_arcsec=float(np.hypot(free["x_arcsec"]-R.NB[0],
                                                    free["y_arcsec"]-R.NB[1])),
               sse_free=free["sse"], sse_target=ft["sse"], sse_neighbour=fn["sse"],
               sse_ratio_target_over_neighbour=ft["sse"]/fn["sse"],
               out_centroid_x=ocx, out_centroid_y=ocy,
               out_psf_x=ofit["x_arcsec"], out_psf_y=ofit["y_arcsec"],
               null_p25_amp_ppm=null["amp"]*1e6)
    rows.append(row); print(row, flush=True)
pd.DataFrame(rows).to_csv(os.path.join(OUT,"all_sectors_psf.csv"), index=False)

def qlp_depth(tic, sector):
    tt = f"{tic:016d}"; g = "/".join(tt[i:i+4] for i in range(0,16,4))
    uri = f"mast:HLSP/qlp/s{sector:04d}/{g}/hlsp_qlp_tess_ffi_s{sector:04d}-{tt}_tess_v01_llc.fits"
    code, body = R.curl("https://mast.stsci.edu/api/v0.1/Download/file",
                        {"uri": uri}, 60)
    if code != 200 or len(body) < 10000:
        return dict(tic=tic, sector=sector, status=f"http {code} bytes {len(body)}")
    with fits.open(io.BytesIO(body)) as h:
        d = h[1].data
        t = np.asarray(d["TIME"],float); f = np.asarray(d["SAP_FLUX"],float)
        q = np.asarray(d["QUALITY"],int)
    ok = np.isfinite(t)&np.isfinite(f)&(q==0)&(f>0)
    t, f = t[ok], f[ok]/np.median(f[ok])
    mad = 1.4826*np.median(np.abs(f-np.median(f)))
    keep = f < np.median(f)+8*mad; t, f = t[keep], f[keep]
    ph = ((t-R.T0)/R.P)%1.0
    dph = np.minimum(ph,1-ph)*R.P
    inn = dph < R.DUR/2
    out = (dph>1.5*R.DUR)&(np.abs(ph-0.5)*R.P>1.5*R.DUR)
    dep = (np.median(f[out])-np.median(f[inn]))*1e6
    return dict(tic=tic, sector=sector, status="ok", n=int(len(t)),
                depth_ppm=float(dep), n_in=int(inn.sum()))

qrows = []
for tic in [301323082, 301323090]:
    for sector in [10,11,37,64,99,100,101,111]:
        r = qlp_depth(tic, sector); qrows.append(r); print(r, flush=True)
pd.DataFrame(qrows).to_csv(os.path.join(OUT,"qlp_depths.csv"), index=False)
print("DONE")
