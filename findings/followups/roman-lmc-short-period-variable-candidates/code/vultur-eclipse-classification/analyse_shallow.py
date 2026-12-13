"""Deep vet of 127 shallow-clean Roman 1018 eclipse-event stars.
Local only. Uses checkpointed lc_det<N>.npz from roman_eclipse_full.
"""
import numpy as np, pandas as pd, json, os
from astropy.timeseries import BoxLeastSquares, LombScargle

BASE = '<results>/roman_eclipse_full/'
OUT = '<results>/roman_eclipse_shallow/'
os.makedirs(OUT, exist_ok=True)
led = pd.read_csv(BASE + 'ledger.csv')
ev = pd.read_csv(BASE + 'eclipse_events.csv').set_index('id')
sc = led[led.shallow_clean == True].copy()
assert len(sc) == 127
EXCL12 = ['RLMCE ' + s for s in '15-014640 01-075146 18-058333 15-052726 03-064189 '
          '05-014224 04-083128 04-101260 12-020314 18-019790 08-019285 08-031447'.split()]
assert not set(EXCL12) & set(sc.id), 'excluded-12 overlap!'

dets = {}
def load_det(det):
    if det not in dets:
        z = np.load(BASE + f'lc_det{det}.npz', allow_pickle=True)
        flux = np.where(z['sep'] < 0.5, z['flux'], np.nan)
        med = np.nanmedian(flux, axis=1, keepdims=True)
        # per-segment renormalisation: date-A baseline offset is +1-2%
        # (detector-dependent) vs global median, which biases A dip depths
        rel = flux / med - 1
        for mask in [z['mjd'] < 61370, z['mjd'] > 61370]:
            seg_med = np.nanmedian(rel[:, mask], axis=1, keepdims=True)
            rel[:, mask] = rel[:, mask] - seg_med
        dets[det] = dict(z=z, rel=rel, med=med[:, 0], mjd=z['mjd'])
    return dets[det]

def mad_sig(y):
    y = y[np.isfinite(y)]
    return 1.4826 * np.median(np.abs(y - np.median(y))) if len(y) > 20 else np.nan

def box_scan(t, y, sig, dur_d):
    """Sliding box of width dur_d; returns centre times, depth, S, n."""
    cad = np.median(np.diff(t))
    w = max(int(round(dur_d / cad)), 3)
    ok = np.isfinite(y)
    cs = np.r_[0, np.cumsum(np.where(ok, y, 0.0))]
    cn = np.r_[0, np.cumsum(ok)]
    s = cs[w:] - cs[:-w]; n = cn[w:] - cn[:-w]
    depth = -s / np.maximum(n, 1)
    S = depth / (sig / np.sqrt(np.maximum(n, 1)))
    S[n < max(3, 0.5 * w)] = -np.inf
    tc = t[w // 2: w // 2 + len(depth)]
    return tc, depth, S, n, w

def second_dip(t, y, sig, dur_d, t_primary):
    """Best additional box dip in each segment (A: MJD<61370, B: >61370)."""
    best = []
    for seg, mask in [('A', t < 61370), ('B', t > 61370)]:
        tt, yy = t[mask], y[mask]
        if len(tt) < 20:
            continue
        tc, depth, S, n, w = box_scan(tt, yy, sig, dur_d)
        far = np.abs(tc - t_primary) > 1.5 * dur_d
        if not far.any():
            continue
        k = np.argmax(np.where(far, S, -np.inf))
        best.append(dict(seg=seg, t=float(tc[k]), depth=float(depth[k]),
                         S=float(S[k]), n=int(n[k])))
    return best

def bls_best(t, y, sig, pmax=1.5):
    ok = np.isfinite(y); t, y = t[ok], y[ok]
    if len(t) < 50:
        return dict(P=np.nan, power=np.nan, depth=np.nan, dur=np.nan, t0=np.nan, n_epochs=0)
    bls = BoxLeastSquares(t, y, np.full_like(y, sig))
    pg = bls.autopower([0.04, 0.07, 0.10, 0.14], minimum_period=0.15,
                       maximum_period=pmax, oversample=5)
    k = int(np.argmax(pg.power))
    P, t0, dur = float(pg.period[k]), float(pg.transit_time[k]), float(pg.duration[k])
    # distinct cycles with in-transit data
    cyc = np.round((t - t0) / P)
    intrans = np.abs(t - (t0 + cyc * P)) <= dur / 2
    n_ep = len(np.unique(cyc[intrans])) if intrans.any() else 0
    return dict(P=P, power=float(pg.power[k]), depth=float(pg.depth[k]),
                dur=dur, t0=t0, n_epochs=int(n_ep))

def ls_best(t, y, sig, exclude_t, dur_d):
    mask = np.isfinite(y) & (np.abs(t - exclude_t) > 1.5 * dur_d)
    tt, yy = t[mask], y[mask]
    if len(tt) < 50:
        return dict(P=np.nan, power=np.nan, amp=np.nan)
    ls = LombScargle(tt, yy, np.full_like(yy, sig))
    freq, power = ls.autopower(minimum_frequency=1/3.0, maximum_frequency=1/0.15,
                               samples_per_peak=10)
    k = int(np.argmax(power)); P = 1 / freq[k]
    # sinusoid amplitude at peak
    X = np.c_[np.sin(2*np.pi*tt/P), np.cos(2*np.pi*tt/P), np.ones_like(tt)]
    coef, *_ = np.linalg.lstsq(X, yy, rcond=None)
    return dict(P=float(P), power=float(power[k]),
                amp=float(np.hypot(coef[0], coef[1])))

rows = []
for _, r in sc.iterrows():
    det = int(r.det); d = load_det(det); z, mjd, rel = d['z'], d['mjd'], d['rel']
    i = int(np.where(z['target_id'] == r.id)[0][0])
    y = rel[i]; t_mid = float(ev.loc[r.id, 't_mid_mjd']); dur_d = r.dur_h / 24
    out = np.isfinite(y) & (np.abs(mjd - t_mid) > dur_d) & (mjd > 61370)
    sig = mad_sig(y[out])
    sd = second_dip(mjd, y, sig, dur_d, t_mid)
    sd_best = max(sd, key=lambda s: s['S']) if sd else dict(seg='', t=np.nan, depth=np.nan, S=np.nan, n=0)
    sdA = next((s for s in sd if s['seg'] == 'A'), dict(depth=np.nan, S=np.nan, t=np.nan))
    blsB = bls_best(mjd[mjd > 61370], y[mjd > 61370], sig, 1.5)
    ls = ls_best(mjd, y, sig, t_mid, dur_d)
    # neighbours within 2 arcsec: capability
    ni = np.where(z['kind'] == 'neighbour')[0]
    cosd = np.cos(np.radians(-69.5))
    seps = np.hypot((z['ra'][ni] - r.ra) * cosd, z['dec'][ni] - r.dec) * 3600
    near = ni[seps < 2.0]; near_sep = seps[seps < 2.0]
    nb_flux_ratio = d['med'][near] / d['med'][i] if len(near) else np.array([])
    # required eclipse depth on brightest neighbour to mimic observed depth
    req = r.depth_meas / nb_flux_ratio.max() if len(near) and nb_flux_ratio.max() > 0 else np.nan
    # ingress proxy: outer-quarter depth / inner-half depth
    inw = np.abs(mjd - t_mid) <= dur_d / 2
    inner = np.abs(mjd - t_mid) <= dur_d / 4
    outer = inw & ~inner
    d_outer = -np.nanmedian(y[outer]) if outer.sum() >= 2 else np.nan
    rows.append(dict(
        id=r.id, det=det, ra=r.ra, dec=r.dec, f146=r.f146, col1006=r.col,
        depth_meas=r.depth_meas, dur_h=r.dur_h, n_events_pub=int(r.n_events),
        S_pub=r.S, class_prev=r['class'], sig=sig, t_mid=t_mid,
        sec_depth=r.sec_depth, sec_ratio=r.sec_ratio, flat_ratio=r.flat_ratio,
        outer_inner_ratio=d_outer / r.depth_inner if r.depth_inner else np.nan,
        aper_ratio=r.aper_ratio, centroid_shift_pix=r.centroid_shift_pix,
        nb_ratio=r.nb_ratio, nb_sep_arcsec=r.nb_sep_arcsec,
        n_nb_2arcsec=int(len(near)),
        nb_brightest_flux_ratio=float(nb_flux_ratio.max()) if len(near) else np.nan,
        nb_brightest_sep=float(near_sep[np.argmax(nb_flux_ratio)]) if len(near) else np.nan,
        nb_required_depth=float(req) if np.isfinite(req) else np.nan,
        second_seg=sd_best['seg'], second_t=sd_best['t'],
        second_depth=sd_best['depth'], second_S=sd_best['S'],
        second_depth_ratio=sd_best['depth'] / r.depth_meas if np.isfinite(sd_best['depth']) else np.nan,
        dipA_depth=sdA['depth'], dipA_S=sdA['S'],
        bls_P_d=blsB['P'], bls_power=blsB['power'], bls_depth=blsB['depth'],
        bls_dur_d=blsB['dur'], bls_n_epochs=blsB['n_epochs'],
        ls_P_d=ls['P'], ls_power=ls['power'], ls_amp=ls['amp'],
        ls_amp_ratio=ls['amp'] / r.depth_meas if np.isfinite(ls['amp']) else np.nan,
        novelty_verdict=r.verdict))
df = pd.DataFrame(rows)

# ---- controls: max second-box S / LS amp on random controls, matched mag ----
rng = np.random.default_rng(20261213)
ctrl = []
for det in range(1, 19):
    d = load_det(det); z, mjd, rel = d['z'], d['mjd'], d['rel']
    ci = np.where((z['kind'] == 'control') & (z['mag'] > 19) & (z['mag'] < 22.5))[0]
    pick = rng.choice(ci, size=min(40, len(ci)), replace=False)
    for i in pick:
        y = rel[i]; sig = mad_sig(y[mjd > 61370])
        if not np.isfinite(sig) or sig > 0.05:
            continue
        dur_d = 2.29 / 24
        sd = second_dip(mjd, y, sig, dur_d, 61374.4)  # fake primary mid-B
        ls = ls_best(mjd, y, sig, 61374.4, dur_d)
        ctrl.append(dict(det=det, mag=z['mag'][i], sig=sig,
                         max_box_S=max(s['S'] for s in sd),
                         max_box_depth=max(s['depth'] for s in sd),
                         ls_amp=ls['amp'], ls_power=ls['power']))
ctrl = pd.DataFrame(ctrl)
ctrl.to_csv(OUT + 'controls.csv', index=False)
print('controls', len(ctrl))
print(ctrl[['max_box_S', 'max_box_depth', 'ls_amp']].quantile([.5, .9, .95, .99, 1]).to_string())

# ---- positive controls: known catalogued EBs (deep), second-dip rate ----
pos = []
known = led[led.known.notna() & (led.depth_meas > 0.05)]
for _, r in known.sample(n=min(80, len(known)), random_state=3).iterrows():
    det = int(r.det); d = load_det(det); z, mjd, rel = d['z'], d['mjd'], d['rel']
    i = int(np.where(z['target_id'] == r.id)[0][0]); y = rel[i]
    t_mid = float(ev.loc[r.id, 't_mid_mjd']); dur_d = r.dur_h / 24
    sig = mad_sig(y[(mjd > 61370) & (np.abs(mjd - t_mid) > dur_d)])
    sd = second_dip(mjd, y, sig, dur_d, t_mid)
    b = max(sd, key=lambda s: s['S'])
    pos.append(dict(id=r.id, depth=r.depth_meas, second_S=b['S'],
                    second_ratio=b['depth'] / r.depth_meas))
pos = pd.DataFrame(pos); pos.to_csv(OUT + 'positive_controls.csv', index=False)
print('positive controls second_S>12 & ratio>0.4:',
      ((pos.second_S > 12) & (pos.second_ratio > 0.4)).mean(), len(pos))

# ---- injection at shallow depths into controls (date B) ----
inj = []
for depth in [0.014, 0.019, 0.025, 0.035, 0.045]:
    for dur_h in [1.47, 2.29, 3.28]:
        rec20 = rec10 = tot = 0
        for trial in range(300):
            det = int(rng.integers(1, 19)); d = load_det(det)
            z, mjd, rel = d['z'], d['mjd'], d['rel']
            ci = np.where((z['kind'] == 'control') & (z['mag'] > 19) & (z['mag'] < 22.5))[0]
            i = ci[rng.integers(len(ci))]
            mb = mjd > 61370; t, y = mjd[mb], rel[i][mb].copy()
            sig = mad_sig(y)
            if not np.isfinite(sig) or sig > 0.05 or np.isfinite(y).sum() < 250:
                continue
            cad = np.median(np.diff(t)); w = max(int(round(dur_h/24/cad)), 3)
            start = rng.integers(40, len(y) - w - 40)
            y[start:start+w] -= depth
            tc, dep, S, n, _ = box_scan(t, y, sig, dur_h/24)
            k = np.argmax(S); tot += 1
            near = abs(tc[k] - t[start + w//2]) <= dur_h/24
            if near and S[k] >= 20: rec20 += 1
            if near and S[k] >= 10: rec10 += 1
        inj.append(dict(depth=depth, dur_h=dur_h, n=tot, rec_S20=rec20,
                        frac_S20=rec20/tot if tot else np.nan,
                        rec_S10=rec10, frac_S10=rec10/tot if tot else np.nan))
inj = pd.DataFrame(inj); inj.to_csv(OUT + 'injection_shallow.csv', index=False)
print(inj.to_string())

# ---- periodic injection: BLS period recovery ----
pinj = []
for P_true in [0.3, 0.5, 0.8]:
    for depth in [0.02, 0.035]:
        rec = alias = tot = 0
        for trial in range(60):
            det = int(rng.integers(1, 19)); d = load_det(det)
            z, mjd, rel = d['z'], d['mjd'], d['rel']
            ci = np.where((z['kind'] == 'control') & (z['mag'] > 19) & (z['mag'] < 22.5))[0]
            i = ci[rng.integers(len(ci))]
            mb = mjd > 61370; t, y = mjd[mb], rel[i][mb].copy()
            sig = mad_sig(y)
            if not np.isfinite(sig) or sig > 0.05 or np.isfinite(y).sum() < 250:
                continue
            phase = ((t - t[0]) / P_true) % 1.0
            y[phase < (2.29/24)/P_true] -= depth
            b = bls_best(t, y, sig, 1.5); tot += 1
            ratio = b['P'] / P_true
            if abs(ratio - 1) < 0.01: rec += 1
            elif min(abs(ratio - 0.5), abs(ratio - 2)) < 0.02: alias += 1
        pinj.append(dict(P_true=P_true, depth=depth, n=tot, rec=rec,
                         frac=rec/tot if tot else np.nan, alias_half_double=alias))
pinj = pd.DataFrame(pinj); pinj.to_csv(OUT + 'injection_periodic.csv', index=False)
print(pinj.to_string())

df.to_csv(OUT + 'features.csv', index=False)
print(df[['second_S', 'second_depth_ratio', 'ls_amp_ratio', 'bls_n_epochs']].describe().to_string())
print(df.sort_values('second_S', ascending=False).head(15)[
    ['id', 'depth_meas', 'second_seg', 'second_depth', 'second_S', 'second_depth_ratio',
     'n_events_pub', 'bls_P_d', 'bls_n_epochs']].to_string())
