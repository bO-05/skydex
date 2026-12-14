#!/usr/bin/env python3
"""Lane C gate 3: TIC 118805166 PSF resolution/bound + controls + split halves
+ shifted-phase null + Gaia neighbour capability.

Machinery identical to psf_resolve/core2.py (imported: fetch_cutout, fetch_qlp,
bin_frames, interp_matrix, sector_masks, centroid_grid, psf_fit_grid, grid,
NBOOT=30, weight cap 5x median, gate ampSNR>=2.5 pass offset<0.5px).
Differences, stated: (1) sectors enumerated fresh from TESSCut sector API,
cache ignored; (2) per-sector difference products computed once and reused
across full/split stacks (bootstrap draws identical across stacks);
(3) null = in-window shifted +0.25 cycle AFTER per-sector QLP-SAP alignment,
out-mask also excludes the shifted window guard; weight amp unchanged;
(4) transport: python requests CONNECT is proxy-403 in this session, so
requests.get is shimmed through curl with identical URLs/params/timeouts.
Per-sector phase alignment = core2 sector_masks periodic branch (QLP SAP
fold offset search per sector), NOT a refined ephemeris (lane A not waited on).
"""
import os, sys, json, subprocess, tempfile, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
BASE = "."
OUT = os.path.join(BASE, "results/variable_strengthen3/psf118")
sys.path.insert(0, os.path.join(BASE, "results/psf_resolve"))
import core2
from core2 import (fetch_cutout, fetch_qlp, bin_frames, interp_matrix,
                   sector_masks, centroid_grid, psf_fit_grid, fold_depth,
                   GX, GY, GRID_MASK, NBOOT, PIXEL_ARCSEC)

# ---- curl transport shim (same URLs/params/timeouts as requests calls) ----
class Resp:
    def __init__(self, status_code, content):
        self.status_code = status_code; self.content = content
    def json(self): return json.loads(self.content.decode())
class CurlRequests:
    @staticmethod
    def get(url, params=None, timeout=60):
        if params:
            from urllib.parse import urlencode
            url = url + "?" + urlencode(params)
        with tempfile.NamedTemporaryFile(delete=False, dir=OUT) as tf:
            path = tf.name
        try:
            r = subprocess.run(["curl", "-sS", "-L", "-m", str(timeout), "-o", path,
                                "-w", "%{http_code}", url],
                               capture_output=True, text=True, timeout=timeout + 30)
            code = int(r.stdout.strip() or 0)
            content = open(path, "rb").read() if os.path.exists(path) else b""
            if code == 0:
                raise ConnectionError(f"curl failed: {r.stderr[:200]}")
            return Resp(code, content)
        finally:
            if os.path.exists(path): os.unlink(path)
core2.requests = CurlRequests

def sectors_of(ra, dec):
    r = CurlRequests.get("https://mast.stsci.edu/tesscut/api/v0.1/sector",
                         params={"ra": ra, "dec": dec}, timeout=60)
    return sorted(int(s["sector"]) for s in r.json()["results"] if int(s["sector"]) < 500)

# Targets: coords/period from variable_mining/corrected11/table.csv (118,181),
# duration_h 118=4.32 (inconclusive_revisit/shortlist_new.csv), 181=1.44
# (batch17_stacked/table.csv); 451 from skydex-work/kostov/ledger.csv +
# kostov_mining/phase3/shortlist_all.csv. t0=0 for variable (per-sector
# alignment absorbs epoch), as in run_psf.variable_targets().
TARGETS = [
    dict(tic=118805166, role="target", ra=274.040298025188, dec=-57.1726108900711,
         period_d=4.797162793800098, duration_d=4.32/24.0, t0=0.0, depth_ppm=2525.0),
    dict(tic=1815870369, role="control_clean", ra=287.060210013096, dec=-70.0613149528015,
         period_d=1.5361239926473829, duration_d=1.44/24.0, t0=0.0, depth_ppm=np.nan),
    dict(tic=451513683, role="control_blend", ra=171.731386, dec=-54.862515,
         period_d=3.18342, duration_d=0.12, t0=3747.759417524541, depth_ppm=np.nan),
]

def masks_shifted(c, sec, t, apn, qlp, shift):
    """shift=0: core2.sector_masks verbatim. shift>0: same alignment search,
    in-window moved +shift cycles, out excludes primary+secondary+shift guard."""
    if shift == 0.0:
        return sector_masks("periodic", c, sec, t, apn, qlp)
    P, dur, t0 = c["period_d"], c["duration_d"], c["t0"]
    ft, ff = qlp if qlp is not None else (t, apn)
    note = "phase:QLP-SAP" if qlp is not None else "phase:cutout-aperture"
    ph0 = ((ft - t0) / P) % 1.0
    nb_ = 240
    bi_ = np.minimum((ph0 * nb_).astype(int), nb_ - 1)
    bsum = np.bincount(bi_, weights=ff, minlength=nb_)
    bcnt = np.bincount(bi_, minlength=nb_).astype(float)
    bmean = np.where(bcnt > 0, bsum / np.maximum(bcnt, 1), np.nan)
    fill = np.nanmedian(bmean)
    bmean = np.where(np.isfinite(bmean), bmean, fill)
    half = max(1, int(round(dur / P * nb_ / 2)))
    ker = np.ones(2 * half + 1)
    ext = np.concatenate([bmean[-half:], bmean, bmean[:half]])
    box = np.convolve(ext, ker, mode="valid") / len(ker)
    deps = np.roll((fill - box) * 1e6, nb_ // 2)
    offs = (np.arange(nb_) / nb_ - 0.5) * P
    if np.all(~np.isfinite(deps)): return None, None, np.nan, "fold failed"
    boff = float(offs[int(np.nanargmax(deps))])
    dep_best, dep_err, n_in = fold_depth(ft, ff, t0, P, dur, boff)
    if not np.isfinite(dep_best) or dep_best <= 0 or dep_best > 500000:
        return None, None, np.nan, f"fold depth {dep_best}"
    ph = ((t - t0 - boff) / P) % 1.0
    def dist(cen):
        d = np.abs(ph - cen); return np.minimum(d, 1 - d) * P
    d, dsec, dsh = dist(0.0), dist(0.5), dist(shift)
    inn = dsh < dur / 2
    out = (d > 1.5*dur) & (dsec > 1.5*dur) & (dsh > 1.5*dur)
    if out.sum() < 20: out = (d > dur) & (dsec > dur) & (dsh > dur)
    return inn, out, dep_best/1e6, note + f" dep={dep_best:.0f}ppm off={boff/P:.3f} null_shift=+{shift}"

def sector_products(c, sec, cut, qlp, shift, rng):
    """One sector -> (srow, D, O, Db, w) or (srow, None,...). core2.process body."""
    tic, ra, dec = c["tic"], c["ra"], c["dec"]
    srow = dict(tic=tic, role=c["role"], shift_cycles=shift, sector=sec,
                status="", n_in=0, n_out=0, weight=0.0, note="")
    if cut is None:
        srow.update(status="error", note="astrocut download failed"); return srow, None, None, None, 0.0
    t, flux, q, hdr = cut
    ok = np.isfinite(t) & (q == 0)
    t, flux = t[ok], flux[ok]
    order = np.argsort(t); t, flux = t[order], flux[order]
    t, flux = bin_frames(t, flux)
    flux = np.where(np.isfinite(flux), flux, 0.0)
    W, tx, ty = interp_matrix(hdr, ra, dec)
    yy, xx = np.mgrid[0:11, 0:11]
    win = (np.abs(xx - tx) <= 2.5) & (np.abs(yy - ty) <= 2.5)
    ap = flux[:, win].sum(axis=1)
    good = np.isfinite(ap) & (ap > 0)
    if good.sum() < 100:
        srow.update(status="error", note="too few good frames"); return srow, None, None, None, 0.0
    t, flux, ap = t[good], flux[good], ap[good]
    apn = ap / np.median(ap)
    mad = 1.4826 * np.median(np.abs(apn - np.median(apn)))
    keep = apn < np.median(apn) + 8 * mad
    t, flux, apn = t[keep], flux[keep], apn[keep]
    inn, out, amp, note = masks_shifted(c, sec, t, apn, qlp, shift)
    srow["note"] = note
    if inn is None:
        srow.update(status="excluded"); return srow, None, None, None, 0.0
    srow.update(n_in=int(inn.sum()), n_out=int(out.sum()))
    if inn.sum() < 2 or out.sum() < 20:
        srow.update(status="excluded", note=note + " too few frames"); return srow, None, None, None, 0.0
    flat = flux.reshape(len(t), -1)
    out_img = flat[out].mean(axis=0); in_img = flat[inn].mean(axis=0)
    F = out_img.reshape(11, 11)[win].sum()
    if F <= 0:
        srow.update(status="excluded", note="non-positive window flux"); return srow, None, None, None, 0.0
    D_grid = (W @ (out_img - in_img)) / F
    O_grid = (W @ out_img) / F
    edge = ((GX**2 + GY**2) > 36.0**2).ravel()
    D_grid = D_grid - np.median(D_grid[edge])
    O_grid = O_grid - np.median(O_grid[edge])
    in_idx = np.where(inn)[0]; out_idx = np.where(out)[0]
    Db = np.empty((NBOOT, 81))
    for b in range(NBOOT):
        bi_ = rng.choice(in_idx, size=len(in_idx), replace=True)
        bo_ = rng.choice(out_idx, size=min(len(out_idx), 400), replace=True)
        Db[b] = (W @ (flat[bo_].mean(axis=0) - flat[bi_].mean(axis=0))) / F
        Db[b] = Db[b] - np.median(Db[b][edge])
    sigma_pix = float(np.median(np.std(Db, axis=0)))
    w = amp / sigma_pix**2 if sigma_pix > 0 else 0.0
    srow.update(status="used", weight=w)
    _D, _O = D_grid.reshape(9, 9), O_grid.reshape(9, 9)
    _ox, _oy = centroid_grid(_O); _cx, _cy = centroid_grid(_D)
    _a, _fx, _fy, _fs = psf_fit_grid(_D)
    srow.update(sec_psf_offset_px=float(np.hypot(_fx-_ox/21.0, _fy-_oy/21.0)),
                sec_psf_x_px=_fx, sec_psf_y_px=_fy, sec_psf_sigma_px=_fs,
                sec_psf_amp=_a,
                sec_centroid_offset_px=float(np.hypot(_cx-_ox, _cy-_oy))/21.0,
                sec_out_east_arcsec=_ox, sec_out_north_arcsec=_oy,
                sec_diff_east_arcsec=_cx, sec_diff_north_arcsec=_cy)
    return srow, D_grid, O_grid, Db, w

def stack(c, label, prods):
    """prods: list of (sec, D, O, Db, w) used sectors. core2 stack+verdict body."""
    tic = c["tic"]
    row = dict(label=label, tic=tic, role=c["role"],
               sectors_used=len(prods),
               sector_list=";".join(str(p[0]) for p in prods))
    if not prods:
        row.update(verdict="ERROR", psf_verdict="ERROR", note="no usable sector"); return row
    w = np.array([p[4] for p in prods], float)
    w = np.minimum(w, np.median(w) * 5) if len(w) > 2 else w
    wn = w / w.sum()
    D_stack = np.tensordot(wn, np.array([p[1] for p in prods]), axes=1).reshape(9, 9)
    O_stack = np.tensordot(wn, np.array([p[2] for p in prods]), axes=1).reshape(9, 9)
    Db_stack = np.tensordot(wn, np.array([p[3] for p in prods]), axes=(0, 0))
    cx, cy = centroid_grid(D_stack); ox, oy = centroid_grid(O_stack)
    cents = np.array([centroid_grid(Db_stack[b].reshape(9, 9)) for b in range(NBOOT)])
    cents = cents[np.isfinite(cents).all(axis=1)]
    sig_arcsec = float(np.sqrt(np.var(cents[:, 0]) + np.var(cents[:, 1]))) if len(cents) >= 10 else np.nan
    mask_flat = GRID_MASK.ravel()
    peak_sig = float(np.std(np.max(Db_stack[:, mask_flat], axis=1))) if len(Db_stack) >= 10 else np.nan
    d_snr = float(np.max(D_stack[GRID_MASK]) / peak_sig) if peak_sig and peak_sig > 0 else np.nan
    off_arcsec = float(np.hypot(cx - ox, cy - oy)); off_px = off_arcsec / PIXEL_ARCSEC
    off_sigma = off_arcsec / sig_arcsec if sig_arcsec and sig_arcsec > 0 else np.nan
    amp, fx, fy, fsig = psf_fit_grid(D_stack)
    bamps, boffs, bxy = [], [], []
    for b in range(NBOOT):
        a2, x2, y2, s2 = psf_fit_grid(Db_stack[b].reshape(9, 9))
        bamps.append(a2); boffs.append(np.hypot(x2-ox/21.0, y2-oy/21.0)); bxy.append((x2, y2))
    psf_snr = float(amp/(np.nanstd(bamps)+1e-12)) if np.isfinite(amp) else np.nan
    psf_off = float(np.hypot(fx-ox/21.0, fy-oy/21.0)) if np.isfinite(fx) else np.nan
    psf_off_err = float(np.nanstd(boffs)) if boffs else np.nan
    bxy = np.array(bxy)
    if pd.isna(psf_snr) or psf_snr < 2.5: psf_verdict = "PSF-INCONCLUSIVE"
    elif psf_off < 0.5 and psf_off/max(psf_off_err, 1e-9) < 3: psf_verdict = "PSF-CLEAN"
    elif psf_off < 0.5: psf_verdict = "PSF-ON-TARGET-CONSISTENT"
    elif psf_off/max(psf_off_err, 1e-9) >= 3: psf_verdict = "PSF-OFFSET-FLAG"
    else: psf_verdict = "PSF-INCONCLUSIVE"
    if pd.isna(d_snr) or d_snr < 3: verdict = "CENTROID-INCONCLUSIVE"
    elif off_px < 0.5 and pd.notna(off_sigma) and off_sigma < 3: verdict = "CENTROID-CLEAN"
    elif off_px < 0.5: verdict = "ON-TARGET-CONSISTENT"
    elif pd.notna(off_sigma) and off_sigma >= 3: verdict = "CENTROID-OFFSET"
    else: verdict = "CENTROID-INCONCLUSIVE"
    row.update(centroid_offset_px=off_px, centroid_offset_arcsec=off_arcsec,
               centroid_offset_err_arcsec=sig_arcsec, centroid_offset_sigma=off_sigma,
               centroid_verdict=verdict, diff_peak_snr=d_snr,
               diff_centroid_east_arcsec=cx, diff_centroid_north_arcsec=cy,
               out_centroid_east_arcsec=ox, out_centroid_north_arcsec=oy,
               psf_offset_px=psf_off, psf_offset_err_px=psf_off_err,
               psf_offset_vs_target_px=float(np.hypot(fx, fy)),
               psf_amp=amp, psf_amp_snr=psf_snr, psf_sigma_px=fsig,
               psf_x_px=fx, psf_y_px=fy,
               psf_x_err_px=float(np.nanstd(bxy[:, 0])), psf_y_err_px=float(np.nanstd(bxy[:, 1])),
               psf_east_arcsec=fx*21.0, psf_north_arcsec=fy*21.0,
               psf_verdict=psf_verdict)
    return row

def gaia_cone(ra, dec, radius_arcsec=60.0):
    q = (f"SELECT source_id, ra, dec, phot_g_mean_mag, parallax, ruwe, "
         f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra}, {dec}))*3600 AS sep_arcsec "
         f"FROM gaiadr3.gaia_source WHERE CONTAINS(POINT('ICRS', ra, dec), "
         f"CIRCLE('ICRS', {ra}, {dec}, {radius_arcsec/3600.0}))=1")
    r = subprocess.run(["curl", "-sS", "-m", "180", "-G",
                        "https://gea.esac.esa.int/tap-server/tap/sync",
                        "--data-urlencode", "REQUEST=doQuery",
                        "--data-urlencode", "LANG=ADQL",
                        "--data-urlencode", "FORMAT=csv",
                        "--data-urlencode", f"QUERY={q}"],
                       capture_output=True, text=True, timeout=210)
    from io import StringIO
    return pd.read_csv(StringIO(r.stdout))

def main():
    from concurrent.futures import ThreadPoolExecutor
    ledger, per_sector, neigh_frames = [], [], []
    stacks = {}
    for c in TARGETS:
        tic = c["tic"]
        secs = sectors_of(c["ra"], c["dec"])
        print(tic, c["role"], "sectors", secs, flush=True)
        def _prefetch(sec):
            return sec, fetch_cutout(c["ra"], c["dec"], sec), fetch_qlp(tic, sec)
        with ThreadPoolExecutor(2) as ex:
            prefetched = {s: (cut, qlp) for s, cut, qlp in ex.map(_prefetch, secs)}
        for shift in ([0.0, 0.25] if c["role"] == "target" else [0.0]):
            rng = np.random.default_rng(42 + tic % 100000)
            prods = []
            for sec in secs:
                cut, qlp = prefetched[sec]
                srow, D, O, Db, w = sector_products(c, sec, cut, qlp, shift, rng)
                srow["sectors_tried"] = len(secs)
                per_sector.append(srow)
                if D is not None: prods.append((sec, D, O, Db, w))
                print(" ", tic, "shift", shift, "s", sec, srow["status"], srow["note"], flush=True)
            if shift == 0.0:
                r = stack(c, f"{tic}_full", prods); r["sectors_tried"] = len(secs)
                ledger.append(r); stacks[(tic, "full")] = r
                if c["role"] == "target":
                    odd = [p for i, p in enumerate(prods) if i % 2 == 0]
                    even = [p for i, p in enumerate(prods) if i % 2 == 1]
                    for lab, sub in [("split_odd_index", odd), ("split_even_index", even)]:
                        r = stack(c, f"{tic}_{lab}", sub); r["sectors_tried"] = len(secs)
                        ledger.append(r); stacks[(tic, lab)] = r
            else:
                r = stack(c, f"{tic}_null_shift+0.25", prods); r["sectors_tried"] = len(secs)
                ledger.append(r); stacks[(tic, "null")] = r
        # Gaia neighbours 60"
        g = gaia_cone(c["ra"], c["dec"], 60.0)
        g.insert(0, "tic", tic); g.insert(1, "role", c["role"])
        g["east_arcsec"] = (g.ra - c["ra"]) * np.cos(np.deg2rad(c["dec"])) * 3600.0
        g["north_arcsec"] = (g.dec - c["dec"]) * 3600.0
        tgt = g[g.sep_arcsec <= 2.0].sort_values("sep_arcsec")
        g_target = float(tgt.iloc[0].phot_g_mean_mag) if len(tgt) else np.nan
        g["g_target"] = g_target
        g["flux_ratio_vs_target"] = 10 ** (-0.4 * (g.phot_g_mean_mag - g_target))
        full = stacks[(tic, "full")]
        g["dist_to_psf_centre_arcsec"] = np.hypot(g.east_arcsec - full["psf_east_arcsec"],
                                                  g.north_arcsec - full["psf_north_arcsec"])
        if c["role"] == "target":
            depth = c["depth_ppm"] / 1e6
            g["required_eclipse_frac"] = depth / g.flux_ratio_vs_target
            g["capable_depth"] = g.flux_ratio_vs_target >= depth
        neigh_frames.append(g.sort_values("sep_arcsec"))
        print(tic, "gaia neighbours", len(g), "G_target", g_target, flush=True)

    led = pd.DataFrame(ledger)
    # gate-3 verdicts
    def gate(row):
        if row.role == "target" and row.label.endswith("_full"):
            if row.psf_offset_px < 0.5 and row.psf_amp_snr >= 2.5:
                return "RESOLVED ON-TARGET (gate3)"
            return "FLAGGED-UNRESOLVED (gate3: not resolved, kill-check in report.md)"
        if row.role == "control_clean":
            return "CONTROL PASS" if (row.psf_offset_px < 0.5 and row.psf_amp_snr >= 2.5) else "CONTROL FAIL"
        if row.role == "control_blend":
            return "CONTROL PASS (offset flagged)" if (row.psf_offset_px >= 0.5 and row.psf_amp_snr >= 5) else "CONTROL FAIL"
        return ""
    led["gate_verdict"] = [gate(r) for r in led.itertuples()]
    led.to_csv(os.path.join(OUT, "ledger.csv"), index=False)
    pd.DataFrame(per_sector).to_csv(os.path.join(OUT, "per_sector.csv"), index=False)
    pd.concat(neigh_frames, ignore_index=True).to_csv(os.path.join(OUT, "neighbours.csv"), index=False)
    pd.set_option("display.width", 250)
    print(led[["label", "sectors_tried", "sectors_used", "sector_list",
               "centroid_offset_px", "centroid_verdict", "psf_offset_px",
               "psf_offset_err_px", "psf_amp_snr", "psf_sigma_px",
               "psf_x_px", "psf_y_px", "psf_verdict", "gate_verdict"]].to_string())
    print("DONE")

if __name__ == "__main__":
    main()
