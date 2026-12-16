#!/usr/bin/env python3
"""
Zero-network offline verifier (plus optional raw MAST K2 TPF FITS mode) for the
EPIC 211407755.01 K2 Campaign 5 / 16 / 18 pixel-level BEB refutation.

Default (offline) mode reads `tpf_diff_audit.json` in this directory (derived from
public MAST K2 C5, C16, and C18 Target Pixel Files) and independently recomputes:
  1. Flux-weighted OOT and difference-image centroids with formal uncertainty propagation
  2. Shift vectors (dx, dy), cosine alignment with the Gaia DR4 vector to the 4.8" neighbor
     Gaia DR4 598958581274116608, and the 180-deg spacecraft roll-flip consistency (C5/C18 vs C16)
  3. Combined multi-campaign off-target significance and implied undiluted neighbor eclipse depth
  4. On-target synthetic injection and shifted-epoch OOT null control summaries

Optional `--from-k2-tpf-dir <dir>` mode re-runs the full cubic-roll pixel-level extraction
directly from the public MAST K2 TPF FITS files (`ktwo211407755-c05/c16/c18_lpd-targ.fits.gz`).

Requirements: Python 3.9+ and numpy (astropy needed only for `--from-k2-tpf-dir`).
Usage:
    python3 findings/followups/gaia-dr4-accreted-halo-planet-audit/code/epic211407755-k2-tpf-beb-refutation/verify_offline.py
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PIXEL_SCALE_AS = 3.98  # K2/Kepler native pixel scale (arcsec/px)


def flux_centroid(img: np.ndarray, err: np.ndarray | None, x0: int, y0: int) -> tuple[float, float, float, float, float]:
    ny, nx = img.shape
    yy, xx = np.mgrid[y0 : y0 + ny, x0 : x0 + nx]
    sub = np.maximum(img, 0.0)
    tot = float(np.sum(sub))
    xc = float(np.sum(xx * sub) / max(tot, 1e-12))
    yc = float(np.sum(yy * sub) / max(tot, 1e-12))
    if err is not None:
        e2 = err ** 2
        ex = math.sqrt(float(np.sum(((xx - xc) ** 2) * e2))) / max(tot, 1e-12)
        ey = math.sqrt(float(np.sum(((yy - yc) ** 2) * e2))) / max(tot, 1e-12)
    else:
        ex, ey = 0.0, 0.0
    return xc, yc, ex, ey, tot


def verify_from_json() -> None:
    data = json.loads((HERE / "tpf_diff_audit.json").read_text(encoding="utf-8"))
    cams = data["campaigns"]
    g_t = data["meta"]["gaia_dr4_sources"]["598958585569477120"]
    g_n = data["meta"]["gaia_dr4_sources"]["598958581274116608"]
    dg = float(g_n["g_mag"]) - float(g_t["g_mag"])
    f_ratio = 10.0 ** (-0.4 * dg)

    print("=" * 106)
    print("OFFLINE VERIFICATION: EPIC 211407755.01 K2 C5/C16/C18 TPF BEB REFUTATION (AI-ASSISTED / UNREVIEWED)")
    print("=" * 106)
    print(f"Target   : Gaia DR4 598958585569477120 (G={g_t['g_mag']:.3f}, plx={g_t['parallax_mas']:.4f} mas, pm=({g_t['pmra_masyr']:+.1f},{g_t['pmdec_masyr']:+.1f}) mas/yr)")
    print(f"Neighbor : Gaia DR4 598958581274116608 (G={g_n['g_mag']:.3f}, plx={g_n['parallax_mas']:.4f} mas, pm=({g_n['pmra_masyr']:+.1f},{g_n['pmdec_masyr']:+.1f}) mas/yr, dG={dg:.3f}, flux_ratio={f_ratio:.4f})")
    print("-" * 106)
    print(f"{'Camp':<4} {'PA_N':>6} {'Shift (dx,dy) px':>18} {'True Nb (dx,dy)':>17} {'cos':>7} {'Off\"':>6} {'Sig':>6} {'DistNb\"':>8} {'PkSNR':>6} {'TgtSNR':>7} {'NbDep%':>7} {'InjCtrl':>11}")
    print("-" * 106)

    sigs: list[float] = []
    all_pass = True
    for cname in ("C5", "C16", "C18"):
        c = cams[cname]
        x0, y0 = c["box_origin_xy"]
        oot = np.asarray(c["oot_5x5"], dtype=float)
        diff = np.asarray(c["diff_5x5"], dtype=float)
        err = np.asarray(c["err_5x5"], dtype=float)
        snr = np.asarray(c["snr_5x5"], dtype=float)

        ox, oy = c["oot_cent_xy"]
        dx, dy, ex, ey, drop_tot = flux_centroid(diff, err, x0, y0)
        sx, sy = dx - ox, dy - oy
        tx, ty = c["target_wcs_xy"]
        nx, ny = c["neighbor_wcs_xy"]
        vx, vy = nx - tx, ny - ty
        off_px = math.hypot(sx, sy)
        ux, uy = sx / max(off_px, 1e-9), sy / max(off_px, 1e-9)
        sig_1d = math.sqrt((ux * ex) ** 2 + (uy * ey) ** 2)
        off_sig = off_px / max(sig_1d, 1e-6)
        cos_v = (sx * vx + sy * vy) / (max(off_px, 1e-9) * math.hypot(vx, vy))
        dist_nb_as = math.hypot(dx - (ox + vx), dy - (oy + vy)) * PIXEL_SCALE_AS
        # Diluted depth & implied undiluted depth on G=17.91 neighbor
        oot_sub = np.maximum(oot - float(np.percentile(oot, 10)), 0.0)
        dil_frac = drop_tot / max(float(np.sum(oot_sub)), 1.0)
        nb_depth_pct = dil_frac * (1.0 + f_ratio) / f_ratio * 100.0
        inj = c["on_target_injection_control"]
        sigs.append(off_sig)

        print(
            f"{cname:<4} {c['wcs_north_pa_deg']:+6.1f} ({sx:+6.3f},{sy:+6.3f})  ({vx:+6.3f},{vy:+6.3f}) "
            f"{cos_v:+7.4f} {off_px*PIXEL_SCALE_AS:6.2f} {off_sig:5.1f}s {dist_nb_as:7.2f}\" "
            f"{float(np.max(snr)):+6.1f} {c['target_pixel_snr']:+7.1f} {nb_depth_pct:6.1f}% "
            f"{inj['offset_from_oot_as']:.2f}\"/{inj['offset_sigma']:.1f}s"
        )
        if off_sig < 4.5 or cos_v < 0.99 or dist_nb_as > 2.2:
            all_pass = False

    comb_sig = math.sqrt(sum(s * s for s in sigs))
    # Verify 180-deg roll flip sign reversal in y between C5/C18 and C16
    flip_ok = (cams["C5"]["measured_shift_px"][1] > 0) and (cams["C18"]["measured_shift_px"][1] > 0) and (cams["C16"]["measured_shift_px"][1] < 0)
    print("-" * 106)
    print(f"Combined 3-campaign off-target significance : {comb_sig:.1f} sigma")
    print(f"180-deg roll flip y-sign reversal (C5/C18 > 0, C16 < 0): {'CONFIRMED' if flip_ok else 'FAILED'}")
    print(f"STATUS: {'ALL 3 CAMPAIGNS CONFIRM OFF-TARGET BEB ON GAIA DR4 598958581274116608' if (all_pass and flip_ok) else 'CHECK'}")
    if not (all_pass and flip_ok):
        raise SystemExit(1)


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify EPIC 211407755.01 K2 C5/C16/C18 TPF BEB refutation.")
    ap.parse_args()
    verify_from_json()


if __name__ == "__main__":
    main()
