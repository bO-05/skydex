"""Diagnostic plot for one star: periodograms and phase-folded light curves (Gaia G/BP/RP, ZTF g/r).

Usage: uv run python -I scripts/12_plot.py <source_id> <freq cycles/day> <gaia dir> <ztf dir> <out png> [title]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

import pnlib  # noqa: E402

sid, f0 = sys.argv[1], float(sys.argv[2])
gdir, zdir, out = Path(sys.argv[3]), Path(sys.argv[4]), sys.argv[5]
title = sys.argv[6] if len(sys.argv) > 6 else sid

series = {}
for b in ("g", "bp", "rp"):
    try:
        t, m, e = pnlib.load_gaia(gdir / f"{sid}.csv", b)
        if len(t) >= 10:
            series[f"Gaia {b.upper()}"] = (t, m, e)
    except Exception:  # noqa: BLE001
        pass
zp = zdir / f"{sid}.csv"
if zp.exists():
    for b, v in pnlib.load_ztf(zp).items():
        series[f"ZTF {b}"] = v

n = len(series)
fig, ax = plt.subplots(n, 3, figsize=(15, 2.6 * n), squeeze=False)
tref = 0.0
for i, (name, (t, m, e)) in enumerate(series.items()):
    freq = pnlib.freq_grid(t)
    p = pnlib.gls_power(t, m, e, freq)
    a = ax[i, 0]
    a.plot(freq, p, lw=0.4, color="k")
    for k, c in ((1, "r"), (2, "b"), (0.5, "g")):
        a.axvline(f0 * k, color=c, alpha=0.4, lw=1)
    a.set_xlim(0, min(24, max(3 * f0, 3)))
    a.set_ylabel(f"{name}\nGLS power")
    a = ax[i, 1]
    ph = ((t - tref) * f0) % 1.0
    a.errorbar(np.r_[ph, ph + 1], np.r_[m, m], np.r_[e, e], fmt=".", ms=3, lw=0.4, color="k", alpha=0.6)
    a.invert_yaxis()
    a.set_title(f"N={len(t)}, P={1 / f0:.6f} d", fontsize=8)
    a = ax[i, 2]
    ph = ((t - tref) * f0 / 2) % 1.0
    a.errorbar(np.r_[ph, ph + 1], np.r_[m, m], np.r_[e, e], fmt=".", ms=3, lw=0.4, color="k", alpha=0.6)
    a.invert_yaxis()
    a.set_title(f"folded at 2P = {2 / f0:.6f} d", fontsize=8)
ax[-1, 0].set_xlabel("frequency (cycles/day)")
ax[-1, 1].set_xlabel("phase")
ax[-1, 2].set_xlabel("phase")
fig.suptitle(title)
fig.tight_layout()
fig.savefig(out, dpi=80)
print("wrote", out)
