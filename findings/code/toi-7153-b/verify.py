#!/usr/bin/env python3
"""Self-contained public-MAST transit verification script for Skydex finding `toi-7153-b`.

Downloads public NASA MAST TESS-SPOC FFI light curves for TIC 154869806
(UCAC4 891-001443 / TOI-7153; 9 official TESS-SPOC sectors: 19, 20, 25, 26,
40, 47, 52, 73, and 74), applies QUALITY == 0, performs per-transit
local-quadratic out-of-transit detrending across the 7 clean transits
(Sectors 19, 20, 25, 26, 40, 73, and 74), and verifies transit depth,
PDCSAP/SAP agreement, odd/even consistency, and the binned phase-folded curve
stored in `folds.json`.

Usage:
    python3 findings/code/toi-7153-b/verify.py [--offline]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

TIC_ID = "154869806"
PERIOD_D = 27.6175078
T0_BJD = 2460297.7057939
T0_BTJD = T0_BJD - 2457000.0
T14_HR = 4.8809
BETA_RED_NOISE = 1.1822
TRANSIT_SECTORS = {19, 20, 25, 26, 40, 73, 74}


def local_poly_detrend(
    t: np.ndarray,
    f: np.ndarray,
    e: np.ndarray,
    t_center: float,
    half_oot: float = 0.90,
    mask_in: float = 0.14,
    deg: int = 2,
):
    m_win = np.abs(t - t_center) <= half_oot
    tw, fw, ew = t[m_win], f[m_win], e[m_win]
    m_oot = np.abs(tw - t_center) >= mask_in
    if int(np.sum(m_oot)) < 10:
        return None
    dt = tw - t_center
    m_fit = m_oot.copy()
    for _ in range(2):
        if int(np.sum(m_fit)) < deg + 3:
            break
        w = 1.0 / np.maximum(ew[m_fit], 1e-12)
        c = np.polyfit(dt[m_fit], fw[m_fit], deg, w=w)
        res = fw - np.polyval(c, dt)
        sig = 1.4826 * float(np.median(np.abs(res[m_fit] - np.median(res[m_fit]))))
        if sig > 0:
            m_fit = m_oot & (np.abs(res) < 3.5 * sig)
    if int(np.sum(m_fit)) < deg + 3:
        m_fit = m_oot
    c = np.polyfit(dt[m_fit], fw[m_fit], deg, w=1.0 / np.maximum(ew[m_fit], 1e-12))
    base = np.polyval(c, dt)
    if np.any(base <= 0):
        return None
    return tw, fw / base, ew / base


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text(encoding="utf-8"))
    out = {
        "slug": payload["slug"],
        "tic": payload["tic"],
        "period_d": payload["period_d"],
        "t0_bjd": payload["t0_bjd"],
        "n_transits": payload["n_transits"],
        "series": {},
    }
    for s in payload["series"]:
        pts = np.asarray(s["points"], dtype=float)
        in_core = np.abs(pts[:, 0]) <= 1.56
        oot = np.abs(pts[:, 0]) >= 3.5
        w_in = 1.0 / (pts[in_core, 2] ** 2)
        depth_ppm = -float(np.sum(w_in * pts[in_core, 1]) / np.sum(w_in))
        err_ppm = float(math.sqrt(1.0 / np.sum(w_in)))
        oot_mean = float(np.mean(pts[oot, 1]))
        out["series"][s["label"]] = {
            "n_bins": int(len(pts)),
            "core_depth_ppm": round(depth_ppm, 2),
            "core_err_red_noise_ppm": round(err_ppm, 2),
            "core_snr_red_noise": round(depth_ppm / err_ppm, 2),
            "oot_mean_ppm": round(oot_mean, 2),
        }
    return out


def verify_live_mast() -> dict:
    from astropy.io import fits
    from astroquery.mast import Observations

    obs = Observations.query_criteria(
        obs_collection="HLSP",
        provenance_name="TESS-SPOC",
        target_name=TIC_ID,
        dataproduct_type="timeseries",
    )
    prods = Observations.get_product_list(obs)
    lc_mask = [str(fn).endswith("_lc.fits") for fn in prods["productFilename"]]
    selected = prods[np.array(lc_mask, dtype=bool)]
    if len(selected) == 0:
        return {"tic": TIC_ID, "error": "No public TESS-SPOC FFI light curves found"}

    manifest = Observations.download_products(selected, mrp_only=False)
    results = {"tic": TIC_ID, "period_d": PERIOD_D, "t0_bjd": T0_BJD, "pipelines": {}}

    for flux_col, err_col, label in [
        ("PDCSAP_FLUX", "PDCSAP_FLUX_ERR", "PDCSAP"),
        ("SAP_FLUX", "SAP_FLUX_ERR", "SAP"),
    ]:
        dt_all, ppm_all, err_all, parity_all = [], [], [], []
        n_transits = 0
        for local_path in manifest["Local Path"]:
            with fits.open(local_path) as hdul:
                sec = int(hdul[0].header.get("SECTOR", -1))
                if sec not in TRANSIT_SECTORS:
                    continue
                d = hdul[1].data
                t = np.asarray(d["TIME"], dtype=float)
                f = np.asarray(d[flux_col], dtype=float)
                fe = np.asarray(d[err_col], dtype=float)
                q = np.asarray(d["QUALITY"], dtype=int)
            good = np.isfinite(t) & np.isfinite(f) & np.isfinite(fe) & (f > 0) & (fe > 0) & (q == 0)
            t, f, fe = t[good], f[good], fe[good]
            t_min, t_max = float(np.min(t)), float(np.max(t))
            k_lo = math.floor((t_min - T0_BTJD) / PERIOD_D) - 1
            k_hi = math.ceil((t_max - T0_BTJD) / PERIOD_D) + 1
            for k in range(k_lo, k_hi + 1):
                tc = T0_BTJD + k * PERIOD_D
                if not (t_min + 0.15 < tc < t_max - 0.15):
                    continue
                res = local_poly_detrend(t, f, fe, tc, half_oot=0.90, mask_in=0.14, deg=2)
                if res is None:
                    continue
                tw, fn, en = res
                dt_hr = (tw - tc) * 24.0
                if int(np.sum(np.abs(tw - tc) <= 0.065)) < 3:
                    continue
                n_transits += 1
                dt_all.append(dt_hr)
                ppm_all.append((fn - 1.0) * 1e6)
                err_all.append(en * 1e6)
                parity_all.append(np.full(len(dt_hr), abs(k) % 2, dtype=int))

        dt_arr = np.concatenate(dt_all)
        ppm_arr = np.concatenate(ppm_all)
        err_arr = np.concatenate(err_all)
        par_arr = np.concatenate(parity_all)

        in_core = np.abs(dt_arr) <= 0.065 * 24.0
        w = 1.0 / (err_arr[in_core] ** 2)
        depth = -float(np.sum(w * ppm_arr[in_core]) / np.sum(w))
        err_white = float(math.sqrt(1.0 / np.sum(w)))
        err_red = err_white * BETA_RED_NOISE

        odd_m = in_core & (par_arr == 1)
        even_m = in_core & (par_arr == 0)
        w_o = 1.0 / (err_arr[odd_m] ** 2)
        w_e = 1.0 / (err_arr[even_m] ** 2)
        d_o = -float(np.sum(w_o * ppm_arr[odd_m]) / np.sum(w_o))
        e_o = float(math.sqrt(1.0 / np.sum(w_o))) * BETA_RED_NOISE
        d_e = -float(np.sum(w_e * ppm_arr[even_m]) / np.sum(w_e))
        e_e = float(math.sqrt(1.0 / np.sum(w_e))) * BETA_RED_NOISE
        oe_sigma = abs(d_o - d_e) / math.hypot(e_o, e_e)

        results["pipelines"][label] = {
            "n_transits": n_transits,
            "core_depth_ppm": round(depth, 2),
            "err_white_ppm": round(err_white, 2),
            "err_red_noise_ppm": round(err_red, 2),
            "snr_red_noise": round(depth / err_red, 2),
            "odd_depth_ppm": round(d_o, 2),
            "even_depth_ppm": round(d_e, 2),
            "odd_even_sigma_red_noise": round(oe_sigma, 2),
        }
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify TOI-7153 b TESS-SPOC transits.")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Verify directly against bundled folds.json without downloading MAST FITS.",
    )
    args = parser.parse_args()
    folds_path = Path(__file__).resolve().parent / "folds.json"
    if args.offline:
        print(json.dumps(verify_offline_folds(folds_path), indent=2))
    else:
        print(json.dumps(verify_live_mast(), indent=2))


if __name__ == "__main__":
    main()
