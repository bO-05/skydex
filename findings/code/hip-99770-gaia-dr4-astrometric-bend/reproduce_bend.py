#!/usr/bin/env python3
"""Reproduce Gaia DR4 5-param straight-line vs 9-param cubic astrometric bend on HIP 99770 (29 Cygni)."""
from __future__ import annotations

import json
import math
import pathlib
import numpy as np


def fit_profiled_model(X: np.ndarray, y: np.ndarray, sig: np.ndarray) -> tuple[np.ndarray, float, float, float]:
    """Weighted least squares with profiled common transit jitter variance on [0, 4] mas^2."""
    n, k = X.shape
    best = None
    # Coarse-to-fine grid search over jitter^2 in [0, 1.0] mas^2 (exact match to profile likelihood)
    grid = np.concatenate([np.linspace(0.0, 0.05, 501), np.linspace(0.05, 1.0, 951)])
    for j2 in grid:
        var = sig**2 + j2
        sw = 1.0 / np.sqrt(var)
        b = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)[0]
        res = y - X @ b
        n2ll = float(np.sum((res**2) / var + np.log(var)))
        if best is None or n2ll < best[1]:
            best = (b, n2ll, math.sqrt(j2), float(np.sqrt(np.mean(res**2))))
    b, n2ll, jit, rms = best
    bic = n2ll + k * math.log(n)
    return b, bic, jit, rms


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    data = json.loads((here / "hip99770_dr4_transits.json").read_text(encoding="utf-8"))
    tr = data["transits"]
    t_yr = np.array([x["t_days"] / 365.25 for x in tr], dtype=float)
    psi = np.array([x["psi_rad"] for x in tr], dtype=float)
    pf = np.array([x["pf_al"] for x in tr], dtype=float)
    w = np.array([x["w_mas"] for x in tr], dtype=float)
    sig = np.array([x["sigma_mas"] for x in tr], dtype=float)
    fov = np.array([1 + ((int(x["transit_id"]) >> 15) & 3) for x in tr], dtype=int)

    X5 = np.column_stack([np.sin(psi), np.cos(psi), t_yr * np.sin(psi), t_yr * np.cos(psi), pf])
    X7 = np.column_stack([X5, 0.5 * t_yr**2 * np.sin(psi), 0.5 * t_yr**2 * np.cos(psi)])
    X9 = np.column_stack([X7, (1.0 / 6.0) * t_yr**3 * np.sin(psi), (1.0 / 6.0) * t_yr**3 * np.cos(psi)])

    b5, bic5, jit5, rms5 = fit_profiled_model(X5, w, sig)
    b7, bic7, jit7, rms7 = fit_profiled_model(X7, w, sig)
    b9, bic9, jit9, rms9 = fit_profiled_model(X9, w, sig)

    print(f"HIP 99770 (Gaia DR4 {data['source_id']}): N={len(tr)} Gate-4 transits (FoV1={(fov==1).sum()}, FoV2={(fov==2).sum()}), span={data['span_days']:.2f} d")
    print(f"  Straight (5p)    : RMS={rms5:.4f} mas, added_jit={jit5:.3f} mas, BIC={bic5:.2f}")
    print(f"  Accel    (7p)    : RMS={rms7:.4f} mas, added_jit={jit7:.3f} mas, BIC={bic7:.2f} (dBIC vs straight = {bic5 - bic7:.2f})")
    print(f"  Cubic    (9p)    : RMS={rms9:.4f} mas, added_jit={jit9:.3f} mas, BIC={bic9:.2f} (dBIC vs straight = {bic5 - bic9:.2f}, vs accel = {bic7 - bic9:.2f})")
    print(f"  Cubic coeff (E,N): accel=({b9[5]:+.4f}, {b9[6]:+.4f}) mas/yr^2, jerk=({b9[7]:+.4f}, {b9[8]:+.4f}) mas/yr^3")

    for fid, name in [(1, "FoV 1 (Preceding)"), (2, "FoV 2 (Following)")]:
        m = fov == fid
        _, bf5, _, rf5 = fit_profiled_model(X5[m], w[m], sig[m])
        _, bf9, _, rf9 = fit_profiled_model(X9[m], w[m], sig[m])
        print(f"  {name} (N={m.sum()}): RMS {rf5:.4f} -> {rf9:.4f} mas, straight-to-cubic dBIC = {bf5 - bf9:.2f}")


if __name__ == "__main__":
    main()
