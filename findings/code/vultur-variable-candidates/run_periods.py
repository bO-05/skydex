#!/usr/bin/env python3
"""
Lane A periods/alias/injection, variable_strengthen3. Gates 1,2,7 frozen
2026-12-14 (../FROZEN_GATES.md), followed exactly; no threshold moves.

Predeclared implementation choices (fixed before running this script):
- QLP SAP_FLUX, sectors 1-110 HEAD-enumerated on HLSP URI via MAST
  api v0.1 Download/file (as strengthen/multisector2.py), QUALITY=0,
  finite f>0, median-normalised per sector, >median+8*MAD(scaled) clipped.
  Corrupt sector: fraction of points (post QUALITY/finite, pre-clip,
  normalised) below 0.5 >= 0.02 -> excluded, recorded.
- Box depth statistic (prior pipeline): median(out)-median(in), in =
  circular phase distance < dur/2 from centre, out = >1.5*dur from both
  primary and secondary centres. Error = hypot of median SEs,
  SE = 1.2533*1.4826*MAD/sqrt(N) (prior med_err convention; gate 2
  "MAD/sqrt(N)" shorthand).
- Method A: per valid sector best offset by median box-depth scan,
  offset grid step min(dur/20, P/400) over [-P/2,P/2), parabolic peak
  interpolation. Sectors used: valid, SNR_best>=5, depth_best>0.
  Offset sigma = dur/SNR_best (box-timing slope argument), floor grid/2.
  Weighted linear fit offset vs cycle number k=(tmid-t0)/P_listed,
  wrap-aware: slope dP searched over +/-0.5% (same range as B) minimising
  capped (5 sigma) weighted circular-residual chi2, intercept = circular
  weighted mean; then points with |residual|>5 sigma_off AND >2*dur are
  flagged outliers, excluded, and an ordinary weighted linear fit on
  model-unwrapped offsets gives P_A, t0_A, covariance scaled by
  max(1, chi2/dof). (Continuity-only unwrap fails when drift between
  sector groups exceeds half a cycle; wrap-aware fit is still exactly
  "offset vs cycle weighted linear fit".)
- Method B: global mean-box depth maximisation on concatenated valid
  sectors, P grid P_listed*(1+/-0.005) step 2 ppm relative, epoch free
  via phase-bin sliding box (bins ~20 per duration, out excludes
  secondary box). Parabolic peak interpolation. Uncertainty: curvature
  (depth drop = depth SE) and leave-one-sector-out jackknife peak spread
  (grid restricted to +/-200 ppm around full peak); err_B = max of the two.
  Median box depth also reported at B ephemeris.
- Adopt refined P iff |P_A-P_B| <= 2*sqrt(err_A^2+err_B^2) (combined
  uncertainty, 2 sigma) ; adopted = inverse-variance weighted mean,
  epoch = weighted mean of A/B epochs referenced near t0_listed.
  Else period unresolved, P_adopted = NaN, alias tested at P_A and
  sensitivity at P_listed noted. Material iff |P_adopted-P_listed|/P_listed
  > 100 ppm (gate 1).
- Gate 2 alias at adopted (or A) P, multi-sector stack, odd/even parity
  by cycle round((t-t0)/P), secondary centre phase 0.5. Verdicts exactly
  as frozen gate 2.
- Gate 7 injection in inject.py (separate script, same cache/statistic).
"""
import os, io, json, warnings, subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from astropy.io import fits
warnings.filterwarnings("ignore")

BASE = "."
OUT = os.path.join(BASE, "results/variable_strengthen3/periods")
CACHE = os.path.join(OUT, "cache")
os.makedirs(CACHE, exist_ok=True)
URL = "https://mast.stsci.edu/api/v0.1/Download/file"

# tic, role, P_listed, dur_h ; epoch from merged_candidates_all.csv
TARGETS = [
    (301323082, "target", 1.5255411782880934, 3.168),
    (467844642, "target", 4.850321636211331, 6.048),
    (118805166, "target", 4.797162793800098, 4.32),
    (1815870369, "target", 1.5361239926473829, 1.44),
    (260003467, "control_alias", 1.3022186995049378, 1.44),
    (31743416, "control_nonalias", 0.6230021120675064, 0.96),
]
merged = pd.read_csv(os.path.join(BASE, "results/bright/merged_candidates_all.csv")).set_index("tic_id")

def uri(tic, sec):
    t = f"{tic:016d}"; g = "/".join(t[i:i+4] for i in range(0, 16, 4))
    return f"mast:HLSP/qlp/s{sec:04d}/{g}/hlsp_qlp_tess_ffi_s{sec:04d}-{t}_tess_v01_llc.fits"

# Transport note: python-requests via the egress proxy returns tunnel 403
# in this session (2026-12-14), curl to the identical MAST URL succeeds;
# curl subprocess is used for HEAD/GET only, same API/URI as multisector2.py.
def full_url(tic, sec):
    return URL + "?uri=" + uri(tic, sec)

def head(args):
    tic, sec = args
    try:
        r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
                            "-I", "--max-time", "30", full_url(tic, sec)],
                           capture_output=True, text=True, timeout=40)
        return sec if r.stdout.strip() == "200" else None
    except Exception:
        return None

def fetch(tic, sec):
    for attempt in range(3):
        try:
            r = subprocess.run(["curl", "-sL", "--max-time", "120", full_url(tic, sec)],
                               capture_output=True, timeout=140)
            if r.returncode == 0 and len(r.stdout) > 10000:
                with fits.open(io.BytesIO(r.stdout)) as h:
                    d = h[1].data
                    return (np.asarray(d["TIME"], float),
                            np.asarray(d["SAP_FLUX"], float),
                            np.asarray(d["QUALITY"], int))
        except Exception as e:
            print(" fetch retry", tic, sec, repr(e)[:120], flush=True)
    return None

def med_err(x):
    if len(x) < 3: return np.nan
    return 1.2533 * 1.4826 * np.median(np.abs(x - np.median(x))) / np.sqrt(len(x))

def depth_at(t, f, t0, P, dur, centre=0.0, parity=None):
    """Median box depth ppm, err ppm, n_in, n_out."""
    ph = ((t - t0) / P) % 1.0
    d = np.abs(ph - centre); d = np.minimum(d, 1 - d) * P
    c2 = (centre + 0.5) % 1.0
    ds = np.abs(ph - c2); ds = np.minimum(ds, 1 - ds) * P
    inn = d < dur / 2
    out = (d > 1.5 * dur) & (ds > 1.5 * dur)
    if parity is not None:
        cyc = np.round((t - t0) / P)
        inn = inn & (cyc % 2 == parity)
    if inn.sum() < 3 or out.sum() < 20:
        return np.nan, np.nan, int(inn.sum()), int(out.sum())
    dep = (np.median(f[out]) - np.median(f[inn])) * 1e6
    err = np.hypot(med_err(f[out]), med_err(f[inn])) * 1e6
    return dep, err, int(inn.sum()), int(out.sum())

def download(tic):
    cachef = os.path.join(CACHE, f"{tic}.npz")
    metaf = os.path.join(CACHE, f"{tic}_sectors.json")
    if os.path.exists(cachef) and os.path.exists(metaf):
        z = np.load(cachef)
        return z["t"], z["f"], z["sector"], json.load(open(metaf))
    with ThreadPoolExecutor(12) as ex:
        sectors = sorted(s for s in ex.map(head, [(tic, s) for s in range(1, 111)]) if s)
    print(tic, "HEAD sectors", sectors, flush=True)
    T, F, S, meta = [], [], [], []
    for sec in sectors:
        got = fetch(tic, sec)
        if got is None:
            meta.append(dict(sector=int(sec), status="download_failed", n_raw=0,
                             n_kept=0, frac_below_half=np.nan, corrupt=None))
            print(" ", tic, sec, "FAILED", flush=True); continue
        t, f, q = got
        ok = np.isfinite(t) & np.isfinite(f) & (q == 0) & (f > 0)
        t, f = t[ok], f[ok]
        order = np.argsort(t); t, f = t[order], f[order]
        n_raw = len(t)
        if n_raw < 100:
            meta.append(dict(sector=int(sec), status="too_few", n_raw=int(n_raw),
                             n_kept=0, frac_below_half=np.nan, corrupt=None))
            continue
        f = f / np.median(f)
        frac_below = float(np.mean(f < 0.5))
        corrupt = bool(frac_below >= 0.02)
        mad = 1.4826 * np.median(np.abs(f - np.median(f)))
        keep = f < np.median(f) + 8 * mad
        t, f = t[keep], f[keep]
        meta.append(dict(sector=int(sec), status="ok", n_raw=int(n_raw),
                         n_kept=int(len(t)), frac_below_half=frac_below,
                         corrupt=corrupt, t_min=float(t.min()), t_max=float(t.max()),
                         t_mid=float(np.median(t))))
        T.append(t); F.append(f); S.append(np.full(len(t), sec, dtype=int))
        print(" ", tic, sec, "n", len(t), "frac<0.5", round(frac_below, 5),
              "corrupt" if corrupt else "", flush=True)
    t = np.concatenate(T); f = np.concatenate(F); s = np.concatenate(S)
    np.savez_compressed(cachef, t=t, f=f, sector=s)
    json.dump(meta, open(metaf, "w"), indent=1)
    return t, f, s, meta

def offset_scan(t, f, t0, P, dur):
    step = min(dur / 20.0, P / 400.0)
    offs = np.arange(-P/2, P/2, step)
    deps = np.array([depth_at(t, f, t0 + o, P, dur)[0] for o in offs])
    bi = int(np.nanargmax(deps))
    # parabolic interpolation (wrap neighbours)
    y0, y1, y2 = deps[bi-1], deps[bi], deps[(bi+1) % len(deps)]
    denom = (y0 - 2*y1 + y2)
    frac = 0.5*(y0 - y2)/denom if denom != 0 else 0.0
    frac = float(np.clip(frac, -1, 1))
    boff = offs[bi] + frac*step
    # wrap to [-P/2,P/2)
    boff = (boff + P/2) % P - P/2
    bdep, berr, ni, no = depth_at(t, f, t0 + boff, P, dur)
    return boff, bdep, berr, ni, step

def method_A(rows_ps, P, dur, t0):
    """rows_ps: per-sector dicts valid only. Returns dict."""
    use = [r for r in rows_ps if r["valid"] and np.isfinite(r["depth_best_ppm"])
           and r["depth_best_err"] > 0 and r["depth_best_ppm"]/r["depth_best_err"] >= 5
           and r["depth_best_ppm"] > 0]
    k = np.array([(r["t_mid"] - t0)/P for r in use])
    off = np.array([r["best_offset_d"] for r in use])
    snr = np.array([r["depth_best_ppm"]/r["depth_best_err"] for r in use])
    sig = np.maximum(dur/np.maximum(snr, 1e-9), use[0]["offset_grid_step_d"]/2)
    w = 1.0/sig**2
    # wrap-aware slope search, capped chi2
    def circ_resid(o, pred):
        return (o - pred + P/2) % P - P/2
    best = None
    for rel in np.arange(-0.005, 0.0050001, 2e-6):
        dP = rel*P
        # circular weighted mean intercept approx: unwrap off-dP*k near 0
        a_vals = circ_resid(off - dP*k, 0.0)
        a = np.sum(w*a_vals)/np.sum(w)
        r = circ_resid(off, a + dP*k)
        chi2 = np.sum(np.minimum((r/sig)**2, 25.0))
        if best is None or chi2 < best[0]:
            best = (chi2, dP, a)
    _, dP0, a0 = best
    r0 = circ_resid(off, a0 + dP0*k)
    outlier = (np.abs(r0) > 5*sig) & (np.abs(r0) > 2*dur)
    keep = ~outlier
    if keep.sum() < 3:  # fall back: keep all (recorded)
        keep = np.ones_like(outlier); outlier = np.zeros_like(outlier)
    # model-unwrap kept offsets, ordinary weighted linear fit
    off_un = a0 + dP0*k + r0
    A = np.vstack([np.ones_like(k[keep]), k[keep]]).T
    W = w[keep]
    Aw = A*np.sqrt(W)[:, None]; yw = off_un[keep]*np.sqrt(W)
    coef, *_ = np.linalg.lstsq(Aw, yw, rcond=None)
    cov = np.linalg.inv(A.T @ (A*W[:, None]))
    resid = off_un[keep] - A@coef
    dof = max(int(keep.sum()) - 2, 1)
    chi2 = float(np.sum((resid/sig[keep])**2))
    scale = max(1.0, chi2/dof)
    cov *= scale
    a_fit, dP_fit = coef
    return dict(P_A=P + dP_fit, err_A=float(np.sqrt(cov[1, 1])),
                t0_A=t0 + a_fit, err_t0_A=float(np.sqrt(cov[0, 0])),
                chi2=chi2, dof=dof, scale=scale,
                sectors_used=[int(use[i]["sector"]) for i in range(len(use)) if keep[i]],
                sectors_outlier=[int(use[i]["sector"]) for i in range(len(use)) if outlier[i]],
                resid_rms_d=float(np.sqrt(np.mean(resid**2))),
                k=k, off=off, sig=sig, use_sectors=[int(r["sector"]) for r in use],
                keep=keep, resid_all=r0)

def mean_box_depth_grid(t, f, t0, P_listed, dur, rel_grid):
    """For each P in grid, epoch-free mean box depth ppm + best phase centre.
    Phase bins ~20 per duration."""
    depths = np.empty(len(rel_grid)); phases = np.empty(len(rel_grid))
    for i, rel in enumerate(rel_grid):
        P = P_listed*(1+rel)
        M = int(np.clip(round(20*P/dur), 100, 2000))
        ph = ((t - t0)/P) % 1.0
        b = np.minimum((ph*M).astype(int), M-1)
        ssum = np.bincount(b, weights=f, minlength=M)
        cnt = np.bincount(b, minlength=M).astype(float)
        width = max(1, int(round(M*dur/P)))
        # sliding window sums (circular, duplicated)
        s2 = np.concatenate([ssum, ssum]); c2 = np.concatenate([cnt, cnt])
        cs = np.concatenate([[0], np.cumsum(s2)]); cc = np.concatenate([[0], np.cumsum(c2)])
        win_s = cs[width:width+M] - cs[:M]; win_c = cc[width:width+M] - cc[:M]
        # secondary window centred opposite: start offset M//2
        sh = M//2
        sec_s = np.roll(win_s, -sh); sec_c = np.roll(win_c, -sh)
        out_s = ssum.sum() - win_s - sec_s; out_c = cnt.sum() - win_c - sec_c
        with np.errstate(invalid="ignore", divide="ignore"):
            dep = np.where((win_c > 0) & (out_c > 0),
                           out_s/np.maximum(out_c, 1) - win_s/np.maximum(win_c, 1), -np.inf)
        bi = int(np.argmax(dep))
        depths[i] = dep[bi]*1e6
        # window start bin bi, centre phase:
        phases[i] = ((bi + width/2)/M) % 1.0
    return depths, phases

def parabolic_peak(x, y):
    bi = int(np.argmax(y))
    if bi == 0 or bi == len(y)-1:
        return x[bi], y[bi], bi, np.nan
    y0, y1, y2 = y[bi-1], y[bi], y[bi+1]
    denom = (y0 - 2*y1 + y2)
    frac = 0.5*(y0-y2)/denom if denom != 0 else 0.0
    frac = float(np.clip(frac, -1, 1))
    step = x[1]-x[0]
    return x[bi] + frac*step, y1 - 0.25*(y0-y2)*frac, bi, denom/step**2  # d2y/dx2

def method_B(t, f, sector, valid_secs, t0, P, dur):
    m = np.isin(sector, valid_secs)
    tt, ff, ss = t[m], f[m], sector[m]
    rel = np.arange(-0.005, 0.0050001, 2e-6)
    dep, ph = mean_box_depth_grid(tt, ff, t0, P, dur, rel)
    rel_best, dep_best, bi, curv = parabolic_peak(rel, dep)
    P_B = P*(1+rel_best)
    # epoch: phase centre at P_B approx ph[bi]; t0_B near t0
    phase_c = ph[bi]
    # centre times are t0 + (n+phase_c)*P_B ; choose n so t0_B closest to t0
    n = np.round(-phase_c)
    t0_B = t0 + (n + phase_c)*P_B
    # refine epoch by median depth scan at P_B
    offs = np.arange(-dur, dur, dur/40)
    deps_med = np.array([depth_at(tt, ff, t0_B+o, P_B, dur)[0] for o in offs])
    oi = int(np.nanargmax(deps_med))
    t0_B = t0_B + offs[oi]
    dep_med, err_med, ni, no = depth_at(tt, ff, t0_B, P_B, dur)
    # curvature uncertainty: drop of err_med from peak, d2y/drel2 = curv (ppm)
    if np.isfinite(curv) and curv < 0 and np.isfinite(err_med):
        sig_rel_curv = np.sqrt(2*err_med/abs(curv))
    else:
        sig_rel_curv = np.nan
    err_curv = P*sig_rel_curv if np.isfinite(sig_rel_curv) else np.nan
    # jackknife by sector, restricted grid
    jk = []
    rel_jk = np.arange(rel_best-200e-6, rel_best+200e-6+1e-12, 2e-6)
    for s in valid_secs:
        mm = ss != s
        if mm.sum() < 1000: continue
        d_jk, _ = mean_box_depth_grid(tt[mm], ff[mm], t0, P, dur, rel_jk)
        r_jk, _, _, _ = parabolic_peak(rel_jk, d_jk)
        jk.append(P*(1+r_jk))
    jk = np.array(jk)
    if len(jk) >= 3:
        err_jk = float(np.sqrt((len(jk)-1)*np.sum((jk-jk.mean())**2)))
    else:
        err_jk = np.nan
    err_B = float(np.nanmax([err_curv, err_jk])) if np.isfinite([err_curv, err_jk]).any() else np.nan
    return dict(P_B=float(P_B), err_B=err_B, err_B_curv=float(err_curv),
                err_B_jackknife=err_jk, t0_B=float(t0_B),
                depth_meanbox_ppm=float(dep_best), depth_median_ppm=float(dep_med),
                depth_median_err=float(err_med), grid_step_rel=2e-6,
                jackknife_Ps=jk.tolist(), rel_best=float(rel_best))

def alias_test(t, f, sector, valid_secs, t0, P, dur):
    m = np.isin(sector, valid_secs)
    tt, ff = t[m], f[m]
    prim, prim_err, ni, no = depth_at(tt, ff, t0, P, dur)
    seco, seco_err, nsi, _ = depth_at(tt, ff, t0, P, dur, centre=0.5)
    odd, odd_err, noi, _ = depth_at(tt, ff, t0, P, dur, parity=1)
    even, even_err, nei, _ = depth_at(tt, ff, t0, P, dur, parity=0)
    ratio = odd/even if even else np.nan
    oe_sigma = abs(odd-even)/np.hypot(odd_err, even_err)
    sec_sigma = seco/seco_err if seco_err else np.nan
    if oe_sigma > 5 and not (0.80 <= ratio <= 1.25) and sec_sigma < 3:
        verdict = "ALIAS CONFIRMED"
    elif sec_sigma > 5 or (oe_sigma <= 3 and 0.90 <= ratio <= 1.11):
        verdict = "ALIAS RULED OUT"
    else:
        verdict = "UNRESOLVED"
    return dict(depth_ppm=prim, depth_err=prim_err, n_in=ni,
                secondary_ppm=seco, secondary_err=seco_err, secondary_sigma=sec_sigma,
                n_secondary_in=nsi, odd_ppm=odd, odd_err=odd_err, n_odd_in=noi,
                even_ppm=even, even_err=even_err, n_even_in=nei,
                odd_even_ratio=ratio, odd_even_sigma=oe_sigma, alias_verdict=verdict)

def main():
    per_sector_rows, ledger_rows, detail = [], [], {}
    for tic, role, P, dur_h in TARGETS:
        dur = dur_h/24.0
        t0 = float(merged.loc[tic, "t_event_btjd"])
        print(f"\n=== {tic} {role} P={P} dur_h={dur_h} t0={t0}", flush=True)
        t, f, sector, meta = download(tic)
        rows_ps = []
        for mm in meta:
            sec = mm["sector"]
            row = dict(tic=tic, role=role, sector=sec, status=mm["status"],
                       n_raw=mm.get("n_raw", 0), n_kept=mm.get("n_kept", 0),
                       frac_below_half=mm.get("frac_below_half", np.nan),
                       corrupt=mm.get("corrupt"), t_mid=mm.get("t_mid", np.nan),
                       valid=False, depth_pred_ppm=np.nan, depth_pred_err=np.nan,
                       depth_best_ppm=np.nan, depth_best_err=np.nan,
                       best_offset_d=np.nan, best_offset_frac=np.nan,
                       offset_grid_step_d=np.nan, secondary_bestphase_ppm=np.nan,
                       odd_bestphase_ppm=np.nan, even_bestphase_ppm=np.nan, n_in_best=0)
            if mm["status"] == "ok" and not mm["corrupt"]:
                row["valid"] = True
                m = sector == sec
                dep, err, ni, no = depth_at(t[m], f[m], t0, P, dur)
                boff, bdep, berr, bni, step = offset_scan(t[m], f[m], t0, P, dur)
                sdep, serr, _, _ = depth_at(t[m], f[m], t0+boff, P, dur, centre=0.5)
                odd, _, _, _ = depth_at(t[m], f[m], t0+boff, P, dur, parity=1)
                even, _, _, _ = depth_at(t[m], f[m], t0+boff, P, dur, parity=0)
                row.update(depth_pred_ppm=dep, depth_pred_err=err,
                           depth_best_ppm=bdep, depth_best_err=berr,
                           best_offset_d=boff, best_offset_frac=boff/P,
                           offset_grid_step_d=step, secondary_bestphase_ppm=sdep,
                           odd_bestphase_ppm=odd, even_bestphase_ppm=even, n_in_best=bni)
            rows_ps.append(row); per_sector_rows.append(row)
            print(" ", sec, row["status"], "valid" if row["valid"] else "EXCLUDED",
                  "depth_best", None if not np.isfinite(row["depth_best_ppm"]) else round(row["depth_best_ppm"]),
                  "off_frac", None if not np.isfinite(row["best_offset_frac"]) else round(row["best_offset_frac"], 4),
                  flush=True)
        valid_secs = [r["sector"] for r in rows_ps if r["valid"]]
        excl_secs = [r["sector"] for r in rows_ps if not r["valid"]]
        A = method_A(rows_ps, P, dur, t0)
        print(" A P", A["P_A"], "err", A["err_A"], "ppm", (A["P_A"]-P)/P*1e6,
              "used", A["sectors_used"], "outlier", A["sectors_outlier"],
              "chi2/dof", A["chi2"], A["dof"], flush=True)
        B = method_B(t, f, sector, valid_secs, t0, P, dur)
        print(" B P", B["P_B"], "err", B["err_B"], "ppm", (B["P_B"]-P)/P*1e6,
              "err_curv", B["err_B_curv"], "err_jk", B["err_B_jackknife"], flush=True)
        comb = np.hypot(A["err_A"], B["err_B"])
        agree_sigma = abs(A["P_A"]-B["P_B"])/comb if comb > 0 else np.nan
        adopt = bool(agree_sigma <= 2.0)
        if adopt:
            wA, wB = 1/A["err_A"]**2, 1/B["err_B"]**2
            P_ad = (A["P_A"]*wA + B["P_B"]*wB)/(wA+wB)
            err_ad = float(np.sqrt(1/(wA+wB)))
            # epochs near t0; B epoch may differ by integer cycles: shift to near A epoch
            t0_B_adj = B["t0_B"] + np.round((A["t0_A"]-B["t0_B"])/P_ad)*P_ad
            t0_ad = (A["t0_A"]*wA + t0_B_adj*wB)/(wA+wB)
        else:
            P_ad, err_ad, t0_ad = np.nan, np.nan, np.nan
            t0_B_adj = B["t0_B"] + np.round((A["t0_A"]-B["t0_B"])/P)*P
        P_test = P_ad if adopt else A["P_A"]
        t0_test = t0_ad if adopt else A["t0_A"]
        al = alias_test(t, f, sector, valid_secs, t0_test, P_test, dur)
        al_listed = alias_test(t, f, sector, valid_secs, t0, P, dur)
        delta_ppm = (P_ad-P)/P*1e6 if adopt else np.nan
        material = bool(adopt and abs(delta_ppm) > 100)
        print(" adopt", adopt, "agree_sigma", agree_sigma, "P_ad", P_ad,
              "delta_ppm", delta_ppm, "material", material, flush=True)
        print(" alias", al, flush=True)
        detail[str(tic)] = dict(role=role, P_listed=P, dur_h=dur_h, t0_listed=t0,
                                valid_secs=valid_secs, excluded_secs=excl_secs,
                                A={k: v for k, v in A.items() if k not in ("k", "off", "sig", "keep", "resid_all")},
                                A_k=A["k"].tolist(), A_off=A["off"].tolist(),
                                A_sig=A["sig"].tolist(), A_keep=A["keep"].tolist(),
                                A_resid=A["resid_all"].tolist(), A_use_sectors=A["use_sectors"],
                                B=B, agree_sigma=float(agree_sigma), adopt=adopt,
                                P_adopted=float(P_ad) if adopt else None,
                                err_adopted=err_ad, t0_adopted=float(t0_ad) if adopt else None,
                                t0_B_adj=float(t0_B_adj), delta_ppm=float(delta_ppm) if adopt else None,
                                material_period=material, alias=al, alias_at_listed=al_listed)
        ledger_rows.append(dict(
            tic=tic, role=role, P_listed=P, dur_h=dur_h, t0_listed=t0,
            P_refined_A=A["P_A"], err_A=A["err_A"], t0_A=A["t0_A"],
            P_refined_B=B["P_B"], err_B=B["err_B"], err_B_curv=B["err_B_curv"],
            err_B_jackknife=B["err_B_jackknife"], t0_B=t0_B_adj,
            agree_sigma=agree_sigma, adopted=adopt,
            P_adopted=P_ad, err_adopted=err_ad, t0_adopted=t0_ad,
            delta_ppm=delta_ppm, material_period=material,
            n_sectors_head=len(meta), n_sectors_used=len(valid_secs),
            n_sectors_excluded=len(excl_secs),
            sectors_used=" ".join(map(str, valid_secs)),
            sectors_excluded=" ".join(map(str, excl_secs)),
            A_sectors_used=" ".join(map(str, A["sectors_used"])),
            A_sectors_outlier=" ".join(map(str, A["sectors_outlier"])),
            depth_ppm=al["depth_ppm"], depth_err=al["depth_err"],
            secondary_ppm=al["secondary_ppm"], secondary_err=al["secondary_err"],
            secondary_sigma=al["secondary_sigma"],
            odd_ppm=al["odd_ppm"], odd_err=al["odd_err"],
            even_ppm=al["even_ppm"], even_err=al["even_err"],
            odd_even_ratio=al["odd_even_ratio"], odd_even_sigma=al["odd_even_sigma"],
            alias_verdict=al["alias_verdict"]))
        pd.DataFrame(per_sector_rows).to_csv(os.path.join(OUT, "per_sector.csv"), index=False)
        pd.DataFrame(ledger_rows).to_csv(os.path.join(OUT, "ledger.csv"), index=False)
        json.dump(detail, open(os.path.join(OUT, "detail.json"), "w"), indent=1, default=float)
    print("\nDONE")

if __name__ == "__main__":
    main()
