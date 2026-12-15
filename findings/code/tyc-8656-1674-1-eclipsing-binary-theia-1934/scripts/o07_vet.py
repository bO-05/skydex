"""Vetting plot and numbers for one linked star: TESS sectors folded on the linked period, Gaia G with dips marked.
Usage: uv run --project ../pn-binaries python -I scripts/o07_vet.py <source_id> <out png>
"""
import sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sid = int(sys.argv[1])
a = pd.read_csv(ROOT / "results/stage5.csv", dtype={"source_id": "int64"}); r = a[a.source_id == sid].iloc[0]
P, t0, dur = r.period_linked, r.t0_btjd, r.duration
fig, ax = plt.subplots(1, 3, figsize=(16, 4))
allph, ally = [], []
for fn in sorted((ROOT / "data/tess").glob(f"{sid}_s*.txt")):
    d = np.loadtxt(fn); t, y = d[:, 0], d[:, 1] - np.median(d[:, 1])
    ph = ((t - t0) / P + 0.25) % 1.0 - 0.25
    ax[0].plot(ph, y, ".", ms=2, label=fn.stem[-4:]); allph.append(ph); ally.append(y)
    k = np.abs(ph) < 1.5 * dur / P
    ax[1].plot(ph[k] * P * 24, y[k], ".", ms=3, label=fn.stem[-4:])
ax[0].set_xlabel(f"phase (P = {P:.5f} d)"); ax[0].set_ylabel("TESS relative flux"); ax[0].legend(fontsize=6, markerscale=3)
ax[1].set_xlabel("hours from mid-eclipse"); ax[1].set_title("primary eclipse, by sector", fontsize=9)
d = pd.read_csv(ROOT / "results/dips" / f"{sid}.csv")
ph = ((d.t_btjd - t0) / P + 0.25) % 1.0 - 0.25
ax[2].plot(ph[~d.dip], d.mag[~d.dip], "k.", ms=3); ax[2].plot(ph[d.dip], d.mag[d.dip], "ro", ms=5, label="Gaia dip transits")
ax[2].invert_yaxis(); ax[2].set_xlabel("phase"); ax[2].set_ylabel("Gaia G"); ax[2].legend(fontsize=7)
fig.suptitle(f"Gaia DR4 {sid}  {r.cluster}  G={r.G:.2f}"); fig.tight_layout(); fig.savefig(sys.argv[2], dpi=85)
ph = np.concatenate(allph); y = np.concatenate(ally)
for lab, c in (("primary", 0.0), ("secondary@0.5", 0.5)):
    k = np.abs(ph - c) < 0.5 * dur / P
    print(f"{lab}: n={k.sum()} mean depth {-y[k].mean() if k.sum() else float('nan'):.4f}")
# look for the secondary anywhere: deepest 0.02-wide phase bin outside the primary
bins = np.linspace(-0.25, 0.75, 201); idx = np.digitize(ph, bins)
med = np.array([np.median(y[idx == i]) if (idx == i).sum() > 5 else 0 for i in range(1, len(bins))]); cen = 0.5 * (bins[1:] + bins[:-1])
out = np.abs(cen) > 2 * dur / P
j = np.argmin(np.where(out, med, 0)); print(f"deepest bin away from primary: phase {cen[j]:.3f}, depth {-med[j]:.4f}")
print("Gaia dips (BTJD, phase, mag-median):", [(round(float(t), 3), round(float(p), 4), round(float(m - d.mag.median()), 3)) for t, p, m in zip(d.t_btjd[d.dip], ph[d.dip] if False else ((d.t_btjd[d.dip] - t0) / P + 0.25) % 1.0 - 0.25, d.mag[d.dip])])
print("Gaia transits inside the primary window that are NOT dips:", int(((np.abs(((d.t_btjd - t0) / P + 0.5) % 1.0 - 0.5) < 0.4 * dur / P) & ~d.dip).sum()))
print(r[["cluster", "prob", "ra", "dec", "G", "bp_rp", "dist_pc", "logAge", "period", "duration", "depth", "snr", "n_eclipses", "t_span", "cand_periods", "dr4_class"]].to_string())
