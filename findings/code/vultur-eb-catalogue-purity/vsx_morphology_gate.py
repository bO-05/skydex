#!/usr/bin/env python3
"""Morphology-aware gate rerun for VSX panel (2026-12-14).

Same amended period-known gate as ASAS-SN panel (period_gate2.py):
TESSCut 5x5 aperture LC (3x3 minus ring, QUALITY==0, 30-min bins,
savgol 201/2), phase scan at catalogue period x{0.5,1,2}, duration
fractions {0.04,0.08,0.16}; credible if depth>1000ppm, >5*derr,
n_in>=10 AND (original BLS period within 1% of catalogue alias OR
scan depth >1.5x max shuffle-period scan depth x1.37/x0.71).
Runs cloud-side; input morphology_input.csv, output morphology.csv.
"""
import warnings, os
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor, as_completed
NB = 200

def scan(t, y, period):
    ph = (t / period) % 1.0
    idx = np.minimum((ph * NB).astype(int), NB - 1)
    sums = np.bincount(idx, weights=y, minlength=NB)
    cnts = np.bincount(idx, minlength=NB).astype(float)
    scatter = 1.4826 * np.median(np.abs(y - np.median(y)))
    best = None
    s2 = np.concatenate([sums, sums]); c2 = np.concatenate([cnts, cnts])
    cs = np.concatenate([[0], np.cumsum(s2)]); cc = np.concatenate([[0], np.cumsum(c2)])
    total_s, total_c = sums.sum(), cnts.sum()
    for frac in (0.04, 0.08, 0.16):
        w = max(1, int(round(frac * NB)))
        in_s = cs[w:w+NB] - cs[:NB]; in_c = cc[w:w+NB] - cc[:NB]
        ex_w = min(NB, int(round(2 * frac * NB))); off = (ex_w - w) // 2
        ex_s = np.array([cs[i-off+ex_w] - cs[i-off] if i-off >= 0 else cs[i-off+ex_w+NB] - cs[i-off+NB] for i in range(NB)])
        ex_c = np.array([cc[i-off+ex_w] - cc[i-off] if i-off >= 0 else cc[i-off+ex_w+NB] - cc[i-off+NB] for i in range(NB)])
        out_s = total_s - ex_s; out_c = total_c - ex_c
        with np.errstate(invalid='ignore', divide='ignore'):
            depth = np.where((in_c >= 10) & (out_c >= 50), out_s/out_c - in_s/in_c, np.nan)
        if np.all(np.isnan(depth)): continue
        j = int(np.nanargmax(depth))
        cand = dict(depth=float(depth[j]), phase=float((j + w/2) / NB), frac=frac,
                    dur=float(frac * period), n_in=int(in_c[j]),
                    derr=float(scatter / np.sqrt(in_c[j])))
        if best is None or cand['depth'] > best['depth']: best = cand
    return best

def evaluate(t, y, cat_period):
    cands = []
    for mult in (1.0, 0.5, 2.0):
        P = cat_period * mult
        if P < 0.2 or P > 24: continue
        b = scan(t, y, P)
        if b: b.update(period=P, mult=mult); cands.append(b)
    if not cands: return None
    b = max(cands, key=lambda z: z['depth'])
    P = b['period']; ph0 = (t[0] / P) % 1.0
    b['t0'] = float(t[0] + ((b['phase'] - ph0) % 1.0) * P)
    b['credible'] = bool(b['depth'] * 1e6 > 1000 and b['depth'] > 5 * b['derr'] and b['n_in'] >= 10)
    return b

def get_lc(ra, dec):
    import io, zipfile, requests
    from astropy.io import fits
    from scipy.signal import savgol_filter
    secs = []
    for a in range(6):
        try:
            r = requests.get('https://mast.stsci.edu/tesscut/api/v0.1/sector',
                             params={'ra': ra, 'dec': dec}, timeout=60)
            secs = sorted(int(x['sector']) for x in r.json()['results']); break
        except Exception:
            import time as _t; _t.sleep(8 * (a + 1))
    if not secs: return None, 'no sector', ''
    sector = secs[0]
    for attempt in range(3):
        r = requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',
                         params={'ra': ra, 'dec': dec, 'y': 5, 'x': 5, 'sector': sector}, timeout=60)
        if r.status_code == 200 and len(r.content) > 10000: break
    else:
        return None, 'astrocut failed', f'TESS Sector {sector}'
    z = zipfile.ZipFile(io.BytesIO(r.content))
    with fits.open(io.BytesIO(z.read(z.namelist()[0]))) as h:
        d = h[1].data
        t = np.asarray(d['TIME'], float); flux = np.asarray(d['FLUX'], float)
        q = np.asarray(d['QUALITY'], int)
    ok = np.isfinite(t) & (q == 0); t, flux = t[ok], flux[ok]
    ap = np.nansum(flux[:, 1:4, 1:4], axis=(1, 2))
    ring = np.concatenate([flux[:, 0, :], flux[:, -1, :], flux[:, 1:-1, 0], flux[:, 1:-1, -1]], axis=1)
    bg = np.nanmedian(ring, axis=1) * 9; y = ap - bg
    ok = np.isfinite(y) & (y > 0); t, y = t[ok], y[ok]
    if len(t) < 500: return None, 'too few', f'TESS Sector {sector}'
    b = np.floor((t - t.min()) / 0.0208333).astype(int); nb = b.max() + 1
    starts = np.searchsorted(b, np.arange(nb)); cnts = np.diff(np.append(starts, len(t))).astype(float)
    keep = cnts > 0
    tb = np.add.reduceat(t, starts)[keep] / cnts[keep]
    yb = np.add.reduceat(y, starts)[keep] / cnts[keep]
    yb = yb / np.median(yb); med = np.median(yb)
    mad = np.median(np.abs(yb - med)) * 1.4826
    keep = (yb < med + 5 * mad) & (yb > med - 0.6); tb, yb = tb[keep], yb[keep]
    if len(yb) > 201: yb = yb / savgol_filter(yb, 201, 2)
    if len(yb) < 500: return None, 'too few', f'TESS Sector {sector}'
    return (tb, yb), 'ok', f'TESS Sector {sector}'

def process(row):
    res = dict(idx=row['idx'], tic=row['tic'], stratum=row['stratum'], group=row['group'],
               morph_status='', morph_sector='', morph_n=0)
    try:
        lc, status, sector = get_lc(float(row['ra_deg']), float(row['dec_deg']))
        res['morph_status'] = status; res['morph_sector'] = sector
        if lc is None: return res
        t, y = lc; res['morph_n'] = len(t)
        catp = float(row['cat_period_d'])
        b = evaluate(t, y, catp)
        if b is None: res['morph_status'] = 'scan failed'; return res
        shuff = []
        for tag, factor in (('shuffle1', 1.37), ('shuffle2', 0.71)):
            bs = evaluate(t, y, catp * factor)
            res[f'morph_{tag}_depth_ppm'] = bs['depth'] * 1e6 if bs else np.nan
            res[f'morph_{tag}_credible'] = bool(bs and bs['credible'])
            if bs: shuff.append(bs['depth'])
        bls_agree = bool(row['period_agree']) if pd.notna(row['period_agree']) else False
        depth_ok = b['depth'] > 1.5 * max(shuff) if shuff else False
        res.update(morph_period_d=b['period'], morph_mult=b['mult'],
                   morph_duration_d=b['dur'], morph_t0_btjd=b['t0'],
                   morph_depth_ppm=b['depth'] * 1e6, morph_depth_err_ppm=b['derr'] * 1e6,
                   morph_n_in=b['n_in'], morph_scan_credible=b['credible'],
                   morph_bls_agree=bls_agree, morph_depth_vs_shuffle=bool(depth_ok),
                   morph_credible=bool(b['credible'] and (bls_agree or depth_ok)))
    except Exception as e:
        res['morph_status'] = f"error: {type(e).__name__}: {str(e)[:140]}"
    return res

if __name__ == '__main__':
    samp = pd.read_csv('./daytona_work/morphology_input.csv')
    os.makedirs('./daytona_work/out', exist_ok=True)
    rows = []
    with ProcessPoolExecutor(max_workers=4) as ex:
        for f in as_completed([ex.submit(process, r.to_dict()) for _, r in samp.iterrows()]):
            r = f.result(); rows.append(r)
            print(r['idx'], r['morph_status'], r.get('morph_credible'), flush=True)
            pd.DataFrame(rows).to_csv('./daytona_work/out/morphology.csv', index=False)
    print('done', len(rows))
