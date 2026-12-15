"""Stage 4: do the Gaia dip transits fall inside the TESS eclipse windows? (frozen rule in PREREGISTRATION.md)

Usage: uv run --project ../pn-binaries python -I scripts/o05_link.py
Writes results/stage4.csv.
"""
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[1]
s3 = pd.read_csv(ROOT / "results/stage3.csv", dtype={"source_id": "int64"})
s3 = s3[s3.tess_detect.fillna(False).astype(bool)].reset_index(drop=True)
rng = np.random.default_rng(20261214)


def best_count(t_all, is_dip, t0, per0, dur, sig, has_sec):
    """Max number of dip transits inside eclipse windows over the allowed period grid. Returns (count, period)."""
    td = t_all[is_dip]
    gap = max(np.abs(t_all - t0).max(), 1.0)
    best = (-1, per0)
    for mult in (1.0, 2.0, 0.5):
        pc = per0 * mult
        step = 0.2 * dur * pc / gap
        half = 5 * sig * mult
        n = int(min(20001, max(3, 2 * np.ceil(half / step) + 1)))
        grid = pc + np.linspace(-half, half, n)
        ph = ((td[None, :] - t0) / grid[:, None]) % 1.0
        w = 0.6 * dur / grid[:, None]
        inn = (ph < w) | (ph > 1 - w)
        if has_sec or mult == 2.0:
            inn |= np.abs(ph - 0.5) < w
        cnt = inn.sum(1)
        i = int(np.argmax(cnt))
        if cnt[i] > best[0]:
            best = (int(cnt[i]), float(grid[i]))
    return best


rows = []
for r in s3.itertuples():
    fn = ROOT / "results/dips" / f"{r.source_id}.csv"
    d = pd.read_csv(fn)
    t_all, is_dip = d.t_btjd.to_numpy(), d.dip.to_numpy(bool)
    nd = int(is_dip.sum())
    sig = 0.1 * r.duration * r.period / 25.0      # formal period error of a single-sector period (Amendment 2)
    has_sec = bool(np.isfinite(r.sec_sig) and r.sec_sig >= 5)
    cnt, pbest = best_count(t_all, is_dip, r.t0_btjd, r.period, r.duration, sig, has_sec)
    nge = 0
    for _ in range(1000):
        fake = np.zeros(len(t_all), bool); fake[rng.choice(len(t_all), nd, replace=False)] = True
        c2, _ = best_count(t_all, fake, r.t0_btjd, r.period, r.duration, sig, has_sec)
        nge += c2 >= cnt
    p = (nge + 1) / 1001
    rows.append(dict(source_id=r.source_id, n_dip=nd, n_dip_in_eclipse=cnt, period_linked=pbest, link_p=p, has_secondary=has_sec,
                     linked=bool(p <= 0.001 and cnt >= 3)))
out = s3.merge(pd.DataFrame(rows), on="source_id")
out.to_csv(ROOT / "results/stage4.csv", index=False)
print(out.groupby("role").agg(n=("source_id", "size"), linked=("linked", "sum")))
