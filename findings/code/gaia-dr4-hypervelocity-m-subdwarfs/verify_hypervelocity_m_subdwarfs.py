#!/usr/bin/env python3
"""Offline 100,000-draw parallax + ZP-systematic MC verifier for Gaia DR4 6803979236321664000 & 1179724436996819328."""
import json, math
from pathlib import Path
import numpy as np

R_GAL = np.array([
    [-0.0548755604, -0.8734370902, -0.4838350155],
    [+0.4941094279, -0.4448296300, +0.7469822445],
    [-0.8676661490, -0.1980763734, +0.4559837762],
])
V_SUN = np.array([11.1, 245.0, 7.25])
K_PM = 4.740470463533348
rng = np.random.default_rng(42)

b = json.loads((Path(__file__).parent / "bundle.json").read_text())
for t in b["targets"]:
    a, d = math.radians(t["ra"]), math.radians(t["dec"])
    n_g = R_GAL @ np.array([math.cos(d)*math.cos(a), math.cos(d)*math.sin(a), math.sin(d)])
    era_g = R_GAL @ np.array([-math.sin(a), math.cos(a), 0.0])
    edec_g = R_GAL @ np.array([-math.sin(d)*math.cos(a), -math.sin(d)*math.sin(a), math.cos(d)])
    sig = math.hypot(t["plx_err"], 0.015)
    plx = np.maximum(rng.normal(t["plx_corr"], sig, 100000), 0.05)
    vb = V_SUN[None, :] + (K_PM / plx[:, None]) * (t["pmra"]*era_g[None, :] + t["pmdec"]*edec_g[None, :])
    vp = vb - np.sum(vb * n_g[None, :], axis=1)[:, None] * n_g[None, :]
    vgc_min = np.linalg.norm(vp, axis=1)
    p532 = 100.0 * float(np.mean(vgc_min > 531.7))
    p450 = 100.0 * float(np.mean(vgc_min > 450.0))
    print(f"Gaia DR4 {t['source_id']}: v_GC,min = {np.median(vgc_min):.1f} [{np.percentile(vgc_min,16):.1f}, {np.percentile(vgc_min,84):.1f}] km/s | P(>531.7)={p532:.1f}% | P(>450)={p450:.1f}%")
    assert p450 > 90.0 and p532 > 60.0
print("ALL CHECKS PASSED")
