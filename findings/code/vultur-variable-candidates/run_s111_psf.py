#!/usr/bin/env python3
"""S111 PSF host pilot/resolve for TIC 301323082. Gates: FROZEN_GATES.md.
Fetches TESScut sector list + 11x11 cutouts (S111, control S101) via curl,
sky-grid difference image, Gaussian PSF free/forced fits, bootstrap,
phase-shift nulls, parity/time splits, parity depths with eclipse scatter.
Local only; nothing submitted/pushed/contacted."""
import os, io, json, zipfile, subprocess, warnings
import numpy as np, pandas as pd
from astropy.io import fits
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
OUT = os.path.dirname(os.path.abspath(__file__))
RA, DEC = 178.328393632217, -55.1742287062278
NRA, NDEC = 178.327671230625, -55.1763800883805  # TIC 301323090
P, T0, DUR = 1.526896091, 1569.994593, 3.168/24.0
GRID = np.arange(-42.0, 42.1, 10.5)
GY, GX = np.meshgrid(GRID, GRID, indexing="ij")
GMASK = (GX**2 + GY**2) <= 42.0**2
NB = ((NRA-RA)*np.cos(np.deg2rad(DEC))*3600.0, (NDEC-DEC)*3600.0)  # arcsec
rng = np.random.default_rng(20261214)

def curl(url, params=None, timeout=180):
    if params:
        from urllib.parse import urlencode
        url += "?" + urlencode(params)
    r = subprocess.run(["curl","-sS","-L","-m",str(timeout),"-w","\n%{http_code}",url],
                       capture_output=True, timeout=timeout+30)
    body, _, code = r.stdout.rpartition(b"\n")
    return int(code or 0), body

def sectors_of():
    code, body = curl("https://mast.stsci.edu/tesscut/api/v0.1/sector",
                      {"ra": RA, "dec": DEC}, 60)
    res = json.loads(body)["results"]
    return code, sorted((int(s["sector"]), s.get("camera"), s.get("ccd")) for s in res)

def fetch_cutout(sector):
    code, body = curl("https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
                      {"ra": RA, "dec": DEC, "y": 11, "x": 11, "sector": sector})
    if code != 200 or len(body) < 10000:
        return code, None
    z = zipfile.ZipFile(io.BytesIO(body))
    name = [n for n in z.namelist() if n.endswith(".fits")][0]
    with fits.open(io.BytesIO(z.read(name))) as h:
        hdr = dict(h[1].header); d = h[1].data
        t = np.asarray(d["TIME"], float); flux = np.asarray(d["FLUX"], float)
        q = np.asarray(d["QUALITY"], int)
    return code, (t, flux, q, hdr, name)

def interp_matrix(hdr):
    PC = np.array([[hdr["11PC5"], hdr["12PC5"]], [hdr["21PC5"], hdr["22PC5"]]])
    dsky = np.array([(RA-hdr["1CRVL5"])*np.cos(np.deg2rad(DEC)), DEC-hdr["2CRVL5"]])
    pix = np.linalg.solve(PC, dsky)
    tx, ty = pix[0]+hdr["1CRPX5"]-1.0, pix[1]+hdr["2CRPX5"]-1.0
    sky = np.stack([GX.ravel()/3600.0, GY.ravel()/3600.0])
    dpix = np.linalg.solve(PC, sky)
    px, py = tx+dpix[0], ty+dpix[1]
    W = np.zeros((81, 121))
    for i in range(81):
        x0, y0 = int(np.floor(px[i])), int(np.floor(py[i]))
        fx, fy = px[i]-x0, py[i]-y0
        for dx, wx in ((0,1-fx),(1,fx)):
            for dy, wy in ((0,1-fy),(1,fy)):
                xx, yy = x0+dx, y0+dy
                if 0 <= xx < 11 and 0 <= yy < 11:
                    W[i, yy*11+xx] += wx*wy
    return W, tx, ty

def masks(t, shift=0.0, parity=None, tsel=None):
    ph = ((t-T0)/P) % 1.0
    cyc = np.floor((t-T0)/P).astype(int)
    def dist(cen):
        d = np.abs(ph-cen); return np.minimum(d, 1-d)*P
    inn = dist(shift % 1.0) < DUR/2
    out = (dist(0.0) > 1.5*DUR) & (dist(0.5) > 1.5*DUR) & (dist(shift % 1.0) > 1.5*DUR)
    if parity is not None:
        inn &= (cyc % 2 == parity)
    if tsel is not None:
        inn &= tsel; out &= tsel
    return inn, out, cyc

def diff_image(flat, W, tx, ty, inn, out):
    yy, xx = np.mgrid[0:11, 0:11]
    win = ((np.abs(xx-tx) <= 2.5) & (np.abs(yy-ty) <= 2.5)).ravel()
    out_img = flat[out].mean(axis=0); in_img = flat[inn].mean(axis=0)
    F = out_img[win].sum()
    D = (W @ (out_img-in_img))/F
    edge = ((GX**2+GY**2) > 36.0**2).ravel()
    return D - np.median(D[edge])

def psf_fit(D, centre=None):
    x, y, v = GX.ravel(), GY.ravel(), D.ravel().astype(float)
    ok = np.isfinite(v) & GMASK.ravel(); x, y, v = x[ok], y[ok], v[ok]
    if centre is None:
        def resid(p):
            a,x0,y0,s,c = p
            return a*np.exp(-((x-x0)**2+(y-y0)**2)/(2*s**2))+c-v
        r = least_squares(resid, [max(v.max(),1e-9),0,0,19,0],
                          bounds=([0,-52,-52,8,-np.inf],[np.inf,52,52,52,np.inf]))
        a,x0,y0,s,c = r.x
    else:
        x0,y0 = centre
        def resid(p):
            a,s,c = p
            return a*np.exp(-((x-x0)**2+(y-y0)**2)/(2*s**2))+c-v
        r = least_squares(resid, [max(v.max(),1e-9),19,0],
                          bounds=([0,8,-np.inf],[np.inf,52,np.inf]))
        a,s,c = r.x
    sse = float(np.sum(r.fun**2))
    return dict(amp=float(a), x_arcsec=float(x0), y_arcsec=float(y0),
                sigma_arcsec=float(s), const=float(c), sse=sse, n_grid=int(ok.sum()))

def analyse(sector, label):
    code, cut = fetch_cutout(sector)
    rows = []
    if cut is None:
        return [dict(sector=sector, test="fetch", status=f"http {code} no cutout")], None
    t, flux, q, hdr, name = cut
    ok = np.isfinite(t) & (q == 0) & np.isfinite(flux).all(axis=(1,2))
    t, flux = t[ok], flux[ok]
    o = np.argsort(t); t, flux = t[o], flux[o]
    flat = flux.reshape(len(t), -1)
    W, tx, ty = interp_matrix(hdr)
    span = float(t.max()-t.min())
    inn, out, cyc = masks(t)
    ecl = sorted(set(cyc[inn].tolist()))
    meta = dict(sector=sector, label=label, file=name, camera=hdr.get("CAMERA"),
                ccd=hdr.get("CCD"), t_min=float(t.min()), t_max=float(t.max()),
                span_d=span, n_cad=int(len(t)),
                cadence_s=float(np.median(np.diff(t))*86400),
                n_in=int(inn.sum()), n_out=int(out.sum()),
                n_eclipses=len(ecl), eclipse_cycles=" ".join(map(str,ecl)),
                target_pix_x=float(tx), target_pix_y=float(ty))
    print(label, meta, flush=True)
    def run(test, inn_, out_, boot=0):
        if inn_.sum() < 5 or out_.sum() < 50:
            rows.append(dict(sector=sector, test=test, status="too few frames",
                             n_in=int(inn_.sum()), n_out=int(out_.sum()))); return None
        D = diff_image(flat, W, tx, ty, inn_, out_)
        free = psf_fit(D); ft = psf_fit(D, (0.0,0.0)); fn = psf_fit(D, NB)
        row = dict(sector=sector, test=test, status="ok",
                   n_in=int(inn_.sum()), n_out=int(out_.sum()),
                   amp_ppm=free["amp"]*1e6, x_arcsec=free["x_arcsec"],
                   y_arcsec=free["y_arcsec"],
                   offset_arcsec=float(np.hypot(free["x_arcsec"],free["y_arcsec"])),
                   offset_px=float(np.hypot(free["x_arcsec"],free["y_arcsec"])/21.0),
                   dist_neighbour_arcsec=float(np.hypot(free["x_arcsec"]-NB[0],
                                                        free["y_arcsec"]-NB[1])),
                   sigma_arcsec=free["sigma_arcsec"], sse_free=free["sse"],
                   sse_target=ft["sse"], sse_neighbour=fn["sse"],
                   amp_target_ppm=ft["amp"]*1e6, amp_neighbour_ppm=fn["amp"]*1e6)
        if boot:
            ii, oo = np.where(inn_)[0], np.where(out_)[0]
            centres, amps = [], []
            for _ in range(boot):
                bi = rng.choice(ii, len(ii), replace=True)
                bo = rng.choice(oo, min(len(oo),1500), replace=True)
                Db = diff_image(flat, W, tx, ty,
                                np.isin(np.arange(len(t)), bi),
                                np.isin(np.arange(len(t)), bo))
                # diff_image means over mask; duplicates lost -> use direct means
                yy, xx = np.mgrid[0:11,0:11]
                win = ((np.abs(xx-tx)<=2.5)&(np.abs(yy-ty)<=2.5)).ravel()
                oi, ii_ = flat[bo].mean(axis=0), flat[bi].mean(axis=0)
                Db = (W @ (oi-ii_))/oi[win].sum()
                edge = ((GX**2+GY**2)>36.0**2).ravel()
                Db = Db - np.median(Db[edge])
                fb = psf_fit(Db)
                centres.append([fb["x_arcsec"], fb["y_arcsec"]]); amps.append(fb["amp"])
            centres = np.array(centres); amps = np.array(amps)
            axis = np.array(NB)/np.hypot(*NB)
            proj = centres @ axis; nproj = float(np.array(NB) @ axis)
            row.update(boot_n=boot, boot_x_sd=float(centres[:,0].std()),
                       boot_y_sd=float(centres[:,1].std()),
                       boot_amp_sd_ppm=float(amps.std()*1e6),
                       amp_snr=float(free["amp"]/amps.std()) if amps.std()>0 else np.nan,
                       proj_axis_arcsec=float(np.array([free["x_arcsec"],
                                           free["y_arcsec"]]) @ axis),
                       proj_boot_sd=float(proj.std()),
                       neighbour_proj_arcsec=nproj,
                       sep_from_neighbour_sigma=float(abs(proj.mean()-nproj)/proj.std())
                       if proj.std()>0 else np.nan,
                       sep_from_target_sigma=float(abs(proj.mean())/proj.std())
                       if proj.std()>0 else np.nan)
            np.savez(os.path.join(OUT, f"boot_s{sector}_{test}.npz"),
                     centres=centres, amps=amps)
        rows.append(row)
        print(sector, test, {k: (round(v,3) if isinstance(v,float) else v)
                             for k,v in row.items() if k not in ("sector","test")}, flush=True)
        return row
    run("primary", inn, out, boot=200)
    for shift, nm in [(0.25,"null_p25"), (-0.25,"null_m25"), (0.5,"null_secondary")]:
        i2, o2, _ = masks(t, shift=shift); run(nm, i2, o2)
    for par in (0,1):
        i2, o2, _ = masks(t, parity=par); run(f"parity{par}", i2, o2, boot=100)
    tmid = 0.5*(t.min()+t.max())
    for nm, sel in [("time_first", t<tmid), ("time_second", t>=tmid)]:
        i2, o2, _ = masks(t, tsel=sel); run(nm, i2, o2, boot=100)
    # aperture parity depths, eclipse-to-eclipse scatter
    yy, xx = np.mgrid[0:11,0:11]
    win = (np.abs(xx-tx)<=2.5)&(np.abs(yy-ty)<=2.5)
    ap = flux[:,win].sum(axis=1); ap = ap/np.median(ap)
    ph = ((t-T0)/P)%1.0; cyc = np.floor((t-T0)/P).astype(int)
    dph = np.minimum(ph,1-ph)*P
    per_ecl = []
    for c in ecl:
        sel = cyc==c
        i_ = sel & (dph < DUR/2); o_ = sel & (dph>1.5*DUR) & (np.abs(ph-0.5)*P>1.5*DUR)
        if i_.sum()>=5 and o_.sum()>=50:
            per_ecl.append(dict(sector=sector, cycle=int(c), parity=int(c%2),
                                depth_ppm=float((np.median(ap[o_])-np.median(ap[i_]))*1e6),
                                n_in=int(i_.sum()), n_out=int(o_.sum())))
    pd.DataFrame(per_ecl).to_csv(os.path.join(OUT,f"per_eclipse_s{sector}.csv"), index=False)
    print(sector, "per_eclipse", per_ecl, flush=True)
    return rows, meta

if __name__ == "__main__":
    code, secs = sectors_of()
    print("sector_api_http", code, "sectors", secs, "neighbour_offset_arcsec", NB, flush=True)
    all_rows, metas = [], []
    for sector, label in [(111,"s111"), (101,"control_s101")]:
        rows, meta = analyse(sector, label)
        all_rows += rows
        if meta: metas.append(meta)
    pd.DataFrame(all_rows).to_csv(os.path.join(OUT,"ledger.csv"), index=False)
    pd.DataFrame(metas).to_csv(os.path.join(OUT,"coverage.csv"), index=False)
    with open(os.path.join(OUT,"sector_api.json"),"w") as f:
        json.dump(dict(http=code, sectors=secs, neighbour_offset_arcsec=NB), f, indent=1)
    print("DONE")
