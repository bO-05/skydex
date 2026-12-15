"""Amendment 3: recalibrated TESS detection and Gaia-TESS link.

Thresholds are set on the catalogued benchmark stars and on inverted light curves only (see PREREGISTRATION.md),
then applied unchanged to the uncatalogued stars.

Usage: uv run --project ../pn-binaries python -I scripts/o06_recal.py [snr_threshold]
With no argument: prints the benchmark and inverted-light-curve S/N distributions and the threshold the rule selects.
With a threshold: applies everything and writes results/stage5.csv.
"""
import sys, warnings
from multiprocessing import Pool
from pathlib import Path
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from astropy.timeseries import BoxLeastSquares

ROOT = Path(__file__).resolve().parents[1]
TDIR = ROOT / "data/tess"
DUR = np.array([0.04, 0.07, 0.1, 0.15, 0.2, 0.3])


def load(sid):
    out = []
    for fn in sorted(TDIR.glob(f"{sid}_s*.txt")):
        d = np.loadtxt(fn)
        if d.ndim != 2 or len(d) < 300:
            continue
        t, y = d[:, 0], d[:, 1]
        scat = 1.4826 * np.median(np.abs(y - np.median(y)))
        if not np.isfinite(scat) or scat <= 0 or scat > 0.05:        # sectors with a broken flux scale
            continue
        out.append((int(fn.stem[-3:]), t, y - np.median(y), scat))
    return out


def bls_sector(t, y):
    span = t.max() - t.min()
    freq = np.arange(1 / min(13.0, span / 2), 1 / 0.3, 0.02 / span)
    res = BoxLeastSquares(t, y).power(1 / freq, DUR, objective="snr")
    i = int(np.nanargmax(res.depth_snr))
    return float(res.period[i]), float(res.transit_time[i]), float(res.duration[i]), float(res.depth[i]), float(res.depth_snr[i])


def snr_at(lcs, per, t0, dur):
    """Eclipse depth S/N over all sectors at a fixed ephemeris; also the number of distinct eclipses seen."""
    num = den = 0.0; ncyc = set(); nin = 0; dep_sum = 0.0
    for _, t, y, scat in lcs:
        ph = ((t - t0 + 0.5 * per) % per) - 0.5 * per
        k = np.abs(ph) < 0.5 * dur
        if k.sum() == 0:
            continue
        nin += int(k.sum()); dep_sum += float(-y[k].sum())
        num += float(-y[k].sum()) / scat**2; den += k.sum() / scat**2
        ncyc |= set(np.round((t[k] - t0) / per).astype(int).tolist())
    if den == 0:
        return 0.0, 0, 0.0
    return num / np.sqrt(den), len(ncyc), dep_sum / max(nin, 1)


def analyse(args):
    sid, invert = args
    lcs = load(sid)
    if invert:
        lcs = [(s, t, -y, sc) for s, t, y, sc in lcs]
    if not lcs:
        return dict(source_id=sid, n_good_sectors=0)
    best = None
    for s, t, y, sc in lcs:
        try:
            r = bls_sector(t, y)
        except Exception:  # noqa: BLE001
            continue
        if best is None or r[4] > best[4]:
            best = r + (s,)
    if best is None:
        return dict(source_id=sid, n_good_sectors=len(lcs))
    per0, t0, dur, dep, snr1, sec = best
    tall = np.concatenate([x[1] for x in lcs]); T = tall.max() - tall.min()
    sig0 = 0.1 * dur * per0 / 25.0
    cands = [(per0, snr_at(lcs, per0, t0, dur))]
    if T > 60:                                              # several sectors: refine on the full baseline
        step = 0.1 * dur * per0 / T
        grid = per0 + np.arange(-5 * sig0, 5 * sig0 + step, step)
        if len(grid) > 40000:
            grid = np.linspace(per0 - 5 * sig0, per0 + 5 * sig0, 40000)
        sn = np.array([snr_at(lcs, p, t0, dur)[0] for p in grid])
        order = np.argsort(sn)[::-1]; keep = []
        for i in order:
            if all(abs(i - j) > 3 for j in keep):
                keep.append(i)
            if len(keep) >= 5 or sn[i] < 0.7 * sn[order[0]]:
                break
        cands = [(float(grid[i]), snr_at(lcs, float(grid[i]), t0, dur)) for i in keep]
    pbest, (snr, necl, depth) = max(cands, key=lambda c: c[1][0])
    return dict(source_id=sid, n_good_sectors=len(lcs), t_span=float(T), period0=per0, t0_btjd=t0, duration=dur, snr_best_sector=snr1, best_sector=sec,
                period=pbest, snr=snr, n_eclipses=necl, depth=depth, cand_periods=";".join(f"{c[0]:.7f}" for c in cands), step=float(0.1 * dur * per0 / max(T, 25.0)))


def link(r, rng):
    d = pd.read_csv(ROOT / "results/dips" / f"{r.source_id}.csv")
    t_all, is_dip = d.t_btjd.to_numpy(), d.dip.to_numpy(bool)
    periods = []
    for c in str(r.cand_periods).split(";"):
        for mult in (1.0, 2.0, 0.5):
            pc = float(c) * mult
            periods += [pc + k * r.step * mult for k in range(-3, 4)]
    periods = np.array(periods)

    def count(mask):
        td = t_all[mask]
        ph = ((td[None, :] - r.t0_btjd) / periods[:, None]) % 1.0
        w = 0.6 * r.duration / periods[:, None]
        inn = (ph < w) | (ph > 1 - w) | (np.abs(ph - 0.5) < w)       # primary or secondary
        c = inn.sum(1); i = int(np.argmax(c))
        return int(c[i]), float(periods[i])
    nd = int(is_dip.sum()); cnt, pl = count(is_dip)
    nge = 0
    for _ in range(2000):
        fake = np.zeros(len(t_all), bool); fake[rng.choice(len(t_all), nd, replace=False)] = True
        nge += count(fake)[0] >= cnt
    return nd, cnt, pl, (nge + 1) / 2001


if __name__ == "__main__":
    s2 = pd.read_csv(ROOT / "results/stage2.csv", dtype={"source_id": "int64"})
    s2 = s2[s2.keep.fillna(False).astype(bool)].reset_index(drop=True)
    ids = s2.source_id.tolist()
    with Pool(12) as pool:
        real = pd.DataFrame(pool.map(analyse, [(i, False) for i in ids]))
        inv = pd.DataFrame(pool.map(analyse, [(i, True) for i in ids]))
    a = s2.merge(real, on="source_id", how="left")
    a["snr_inverted"] = inv.set_index("source_id").snr.reindex(a.source_id).to_numpy()
    b = a[a.role == "benchmark"]
    iv = a.snr_inverted.dropna()
    thr_rule = float(np.ceil(np.quantile(iv, 0.99)))             # rule: smallest whole number above 99% of inverted light curves (all stars)
    print("stars with usable TESS:", int((a.n_good_sectors > 0).sum()), "of", len(a))
    print("inverted light curves, S/N quantiles 50/90/99/max:", np.round(np.quantile(iv, [0.5, 0.9, 0.99, 1.0]), 1).tolist())
    print("benchmark, S/N quantiles 10/25/50/75:", np.round(np.nanquantile(b.snr, [0.1, 0.25, 0.5, 0.75]), 1).tolist())
    print("threshold from the rule (99th percentile of inverted, rounded up):", thr_rule, "| benchmark above it:", int((b.snr >= thr_rule).sum()), "of", int(b.snr.notna().sum()))
    if len(sys.argv) < 2:
        raise SystemExit
    thr = float(sys.argv[1])
    a["tess_detect"] = (a.snr >= thr) & (a.n_eclipses >= 2)
    rng = np.random.default_rng(20261214)
    res = []
    for r in a[a.tess_detect].itertuples():
        nd, cnt, pl, p = link(r, rng)
        res.append(dict(source_id=r.source_id, n_dip_gaia=nd, n_dip_in_eclipse=cnt, period_linked=pl, link_p=p, linked=bool(p <= 0.001 and cnt >= 3)))
    a = a.merge(pd.DataFrame(res), on="source_id", how="left")
    a["linked"] = a.linked.fillna(False).astype(bool)
    a.to_csv(ROOT / "results/stage5.csv", index=False)
    print(a.groupby("role").agg(n=("source_id", "size"), tess_detect=("tess_detect", "sum"), linked=("linked", "sum")))
