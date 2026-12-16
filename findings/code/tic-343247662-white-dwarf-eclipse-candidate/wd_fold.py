"""Multi-sector fold + shape test for WD sweep candidates.
For each TIC: load every sector (2-min and 20-s), detrend + flare-mask exactly as the sweep, refine the period on the
stitched data around the sweep period, fold, and compare (a) a 2-harmonic sinusoid (rotation / reflection / ellipsoidal)
with (b) a box dip of the sweep duration (transit / eclipse). Also odd/even depths and per-sector depths.
Writes outputs/wd_fold/<tic>.png and outputs/wd_fold/fold_summary.csv.
Usage: wd_fold.py <device> <tic> [<tic> ...]   (period/duration taken from outputs/wd_sweep/triage.csv)"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wdtransit as wt  # noqa: E402

dev = sys.argv[1]
tics = [int(x) for x in sys.argv[2:]]
OUT = Path("outputs/wd_fold"); OUT.mkdir(parents=True, exist_ok=True)
tr = pd.read_csv("outputs/wd_sweep/triage.csv").set_index("tic")
rows = []


def keep_mask(ft):
    med = np.median(ft); sig = wt.robust_sigma(ft)
    up = (ft - med) > 5 * sig
    for s_ in (-2, -1, 1, 2):
        up |= np.roll(up, s_)
    return ~up


for tic in tics:
    r = tr.loc[tic]
    files = sorted(Path(f"data/lc_wd/tic{tic}").glob("*.npz"))
    T, F, E, S, C = [], [], [], [], []
    for f in files:
        z = np.load(f)
        t, y, e = z["t"], z["f"].astype(float), z["e"].astype(float)
        ok = np.isfinite(t) & np.isfinite(y) & np.isfinite(e) & (e > 0)
        t, y, e = t[ok], y[ok], e[ok]
        if len(t) < 500:
            continue
        ft, _ = wt.detrend(t, y, window_hours=6.0, device=dev)
        km = keep_mask(ft)
        T.append(t[km]); F.append(ft[km] / np.median(ft[km])); E.append(e[km] / np.median(y))
        S.append(np.full(km.sum(), int(z["sector"]))); C.append(np.full(km.sum(), float(z["exptime_s"])))
    t, f, e, sec, cad = map(np.concatenate, (T, F, E, S, C))
    P0, dur = float(r.period_d), float(r.dur_min) / 1440
    # refine period on the stitched data: box BLS-like scan on a fine grid near P0 (+-0.2%)
    w = 1 / e ** 2
    best = (-np.inf, P0, 0.0)
    for P in np.linspace(P0 * 0.998, P0 * 1.002, 801):
        ph = ((t - r.epoch) / P + 0.5) % 1 - 0.5
        # phase of minimum from a coarse binned fold
        nb = max(20, int(P / dur * 2))
        b = np.floor((ph + 0.5) * nb).astype(int) % nb
        sw = np.bincount(b, w, nb); sf = np.bincount(b, w * f, nb)
        mb = sf / np.maximum(sw, 1e-30)
        k = int(np.argmin(np.where(sw > 0, mb, np.inf)))
        dep = 1 - mb[k]
        s = dep * np.sqrt(sw[k])
        if s > best[0]:
            best = (s, P, (k + 0.5) / nb - 0.5)
    _, P, phc = best
    ph = ((t - r.epoch) / P - phc + 0.5) % 1 - 0.5          # dip at phase 0
    # models
    hw = dur / P / 2
    inb = np.abs(ph) < hw
    Xs = np.vstack([np.ones_like(ph)] + [g(2 * np.pi * m * ph) for m in (1, 2) for g in (np.cos, np.sin)]).T
    Xb = np.vstack([np.ones_like(ph), inb.astype(float)]).T
    chi = {}
    for name, X in (("sin2", Xs), ("box", Xb)):
        cf, *_ = np.linalg.lstsq(X * np.sqrt(w)[:, None], f * np.sqrt(w), rcond=None)
        chi[name] = float(np.sum(w * (f - X @ cf) ** 2)); chi[name + "_cf"] = cf
    chi0 = float(np.sum(w * (f - np.average(f, weights=w)) ** 2))
    n = len(f)
    bic_s = chi["sin2"] + 5 * np.log(n); bic_b = chi["box"] + 2 * np.log(n)
    depth_box = -chi["box_cf"][1]
    cyc = np.floor((t - r.epoch) / P - phc + 0.5).astype(int)
    odd, even = inb & (cyc % 2 == 1), inb & (cyc % 2 == 0)
    d_odd = 1 - np.average(f[odd], weights=w[odd]) if odd.sum() > 3 else np.nan
    d_even = 1 - np.average(f[even], weights=w[even]) if even.sum() > 3 else np.nan
    e_oe = np.sqrt(1 / w[odd].sum() + 1 / w[even].sum()) if odd.sum() > 3 and even.sum() > 3 else np.nan
    per_sec = {int(s_): float(1 - np.average(f[inb & (sec == s_)], weights=w[inb & (sec == s_)]))
               for s_ in np.unique(sec) if (inb & (sec == s_)).sum() > 3}
    rows.append(dict(tic=tic, P_d=P, P_h=P * 24, dur_min=dur * 1440, n_sec=len(np.unique(sec)), n=n,
                     dchi_box=chi0 - chi["box"], dchi_sin2=chi0 - chi["sin2"], dBIC_box_minus_sin=bic_b - bic_s,
                     depth_box=depth_box, depth_odd=d_odd, depth_even=d_even, oe_sigma=abs(d_odd - d_even) / e_oe if e_oe else np.nan,
                     per_sector_depths=per_sec))
    # plot: full fold, zoom, per-sector panels
    fig, ax = plt.subplots(1, 3, figsize=(16, 4.2))
    for a, lim in ((ax[0], 0.5), (ax[1], min(0.5, 6 * hw))):
        m = np.abs(ph) < lim
        a.plot(ph[m] * P * 24, f[m], ",", color="0.6", alpha=0.5)
        nb = 120
        edges = np.linspace(-lim, lim, nb + 1)
        bi = np.digitize(ph[m], edges) - 1
        okb = (bi >= 0) & (bi < nb)
        sw = np.bincount(bi[okb], w[m][okb], nb); sf = np.bincount(bi[okb], (w * f)[m][okb], nb)
        cen = 0.5 * (edges[1:] + edges[:-1])
        a.plot(cen[sw > 0] * P * 24, (sf / np.maximum(sw, 1e-30))[sw > 0], "k.-", ms=3)
        a.set_xlabel("hours from dip"); a.set_ylabel("rel. flux")
        lo, hi = np.percentile(f[m], [1, 99])
        a.set_ylim(min(lo, 1 - 1.3 * max(depth_box, 0)), hi + 0.3 * (hi - lo))
    ax[0].set_title(f"TIC {tic}  P={P * 24:.4f} h  {len(np.unique(sec))} sectors")
    ax[1].set_title(f"box depth {depth_box:.3f}; dBIC(box-sin) {bic_b - bic_s:.1f}")
    secs = sorted(per_sec)
    ax[2].errorbar(range(len(secs)), [per_sec[s_] for s_ in secs], fmt="o")
    ax[2].set_xticks(range(len(secs))); ax[2].set_xticklabels(secs, rotation=90, fontsize=7)
    ax[2].set_title(f"per-sector depth; odd/even diff {rows[-1]['oe_sigma']:.1f} sigma"); ax[2].axhline(0, color="0.7")
    fig.tight_layout(); fig.savefig(OUT / f"tic{tic}.png", dpi=90); plt.close(fig)
    print(tic, f"P={P * 24:.4f} h", f"depth={depth_box:.4f}", f"dBIC(box-sin)={bic_b - bic_s:.1f}",
          f"oe={rows[-1]['oe_sigma']:.1f}s", flush=True)
summ = OUT / "fold_summary.csv"
pd.DataFrame(rows).to_csv(summ, mode="a", header=not summ.exists(), index=False)
