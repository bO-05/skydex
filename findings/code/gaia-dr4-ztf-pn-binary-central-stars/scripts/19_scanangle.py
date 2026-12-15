"""Kill test: is the Gaia G signal a scan-angle effect (extended nebula or close neighbour)?

Joins epoch photometry to epoch astrometry by transit_id, then compares three weighted fits to G mag:
  S: scan-angle model  c + cos/sin(psi) + cos/sin(2 psi)
  P: periodic model    c + cos/sin(2 pi f t)
  S+P: both
A real orbital signal keeps its amplitude in S+P and S alone explains little.

Usage: uv run python -I scripts/19_scanangle.py <candidates dir> data/gaia_epoch data/gaia_astrom
"""
import json, re, sys
from pathlib import Path
import numpy as np, pandas as pd

def first_num(s):
    m = re.search(r"-?\d+\.?\d*(?:[eE][-+]?\d+)?", str(s))
    return float(m.group()) if m else np.nan

def wfit(A, m, w):
    c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None)
    return c, float(np.sum(w * (m - A @ c) ** 2))

for js in sorted(Path(sys.argv[1]).glob("*.json")):
    r = json.loads(js.read_text()); sid, f = r["source_id"], r["freq"]
    p = pd.read_csv(Path(sys.argv[2]) / f"{sid}.csv"); a = pd.read_csv(Path(sys.argv[3]) / f"{sid}.csv")
    a["psi"] = np.deg2rad(a["scan_pos_angle"].map(first_num))
    d = p.merge(a[["transit_id", "psi"]], on="transit_id", how="inner")
    d = d[np.isfinite(d.g_flux) & (d.g_flux_over_error >= 5) & np.isfinite(d.psi)]
    t, m, e, psi = d.g_obs_time.to_numpy(), d.g_mag.to_numpy(), 1.0857 / d.g_flux_over_error.to_numpy(), d.psi.to_numpy()
    med = np.median(m); mad = 1.4826 * np.median(np.abs(m - med)); k = np.abs(m - med) < 5 * mad
    t, m, e, psi = t[k], m[k], e[k], psi[k]; w = 1 / e**2; one = np.ones_like(t)
    S = np.c_[one, np.cos(psi), np.sin(psi), np.cos(2 * psi), np.sin(2 * psi)]
    P = np.c_[one, np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
    SP = np.c_[S, P[:, 1:]]
    _, c0 = wfit(one[:, None], m, w); cs, chis = wfit(S, m, w); cp, chip = wfit(P, m, w); csp, chisp = wfit(SP, m, w)
    print(f"{r['name']:26s} n={len(t)} chi2: const={c0:.0f} scan={chis:.0f} period={chip:.0f} both={chisp:.0f} | "
          f"semi-amp period-only={np.hypot(cp[1], cp[2]):.3f} with scan terms={np.hypot(csp[5], csp[6]):.3f} | "
          f"scan amp (psi,2psi) alone=({np.hypot(cs[1], cs[2]):.3f},{np.hypot(cs[3], cs[4]):.3f}) after period=({np.hypot(csp[1], csp[2]):.3f},{np.hypot(csp[3], csp[4]):.3f})")
