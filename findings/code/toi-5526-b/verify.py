#!/usr/bin/env python3
"""Standalone verification script for TOI-5526 b (TIC 335540507).

Reproduces the binned 10-transit TESS-SPOC PDCSAP and SAP phase-folded transit
signal (Sectors 10, 36, 46, 63, 90, 91; excluding the two Earthshine-corrupted
Sector 90 epochs 103 and 104) either offline against bundled folds.json or live
from public NASA MAST SPOC light curves.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

TIC_ID = "335540507"
PERIOD_D = 10.8647565
T0_BJD = 2459642.413674
T0_BTJD = T0_BJD - 2457000.0
BETA_RED_NOISE = 1.2983
CLEAN_EPOCHS = [-98, -97, -33, -31, -8, -6, 35, 36, 102, 106]
SPOC_2MIN_SECTORS = {36, 46, 63, 90, 91}
SPOC_FFI_SECTORS = {10}


def local_poly_detrend(
    t: np.ndarray,
    f: np.ndarray,
    fe: np.ndarray,
    tc: float,
    half_oot: float = 0.65,
    mask_in: float = 0.09,
    deg: int = 2,
) -> tuple[np.ndarray, np.ndarray, np.ndarray] | None:
    win = np.abs(t - tc) <= half_oot
    tw, fw, ew = t[win], f[win], fe[win]
    if len(tw) < 12:
        return None
    oot = np.abs(tw - tc) > mask_in
    if int(np.sum(oot)) < deg + 4:
        return None
    x_oot = tw[oot] - tc
    y_oot = fw[oot]
    w_oot = 1.0 / np.maximum(ew[oot], 1e-9)
    p0 = np.polyfit(x_oot, y_oot, deg, w=w_oot)
    resid = y_oot - np.polyval(p0, x_oot)
    mad = 1.4826 * float(np.median(np.abs(resid - np.median(resid))))
    if mad > 0:
        keep = np.abs(resid - np.median(resid)) <= 3.5 * mad
        if int(np.sum(keep)) >= deg + 4:
            x_oot, y_oot, w_oot = x_oot[keep], y_oot[keep], w_oot[keep]
    coeffs = np.polyfit(x_oot, y_oot, deg, w=w_oot)
    model = np.polyval(coeffs, tw - tc)
    if np.any(model <= 0):
        return None
    return tw, fw / model, ew / model


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text(encoding="utf-8"))
    out = {
        "mode": "offline_folds",
        "object": payload["object"],
        "tic": payload["tic"],
        "period_d": payload["period_d"],
        "t0_bjd": payload["t0_bjd"],
        "n_clean_epochs": len(payload["clean_epochs"]),
        "series": {},
    }
    for s in payload["series"]:
        pts = np.asarray(s["points"], dtype=float)
        in_core = np.abs(pts[:, 0]) <= 1.25
        oot = np.abs(pts[:, 0]) >= 2.2
        w = 1.0 / (pts[in_core, 2] ** 2)
        depth_ppm = -float(np.sum(w * pts[in_core, 1]) / np.sum(w))
        err_ppm = float(math.sqrt(1.0 / np.sum(w)))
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

    obs_2m = Observations.query_criteria(
        obs_collection="TESS",
        provenance_name="SPOC",
        target_name=TIC_ID,
        dataproduct_type="timeseries",
    )
    obs_ffi = Observations.query_criteria(
        obs_collection="HLSP",
        provenance_name="TESS-SPOC",
        target_name=TIC_ID,
        dataproduct_type="timeseries",
    )
    sector_paths: dict[int, str] = {}
    for obs, allowed in [(obs_2m, SPOC_2MIN_SECTORS), (obs_ffi, SPOC_FFI_SECTORS)]:
        if len(obs) == 0:
            continue
        prods = Observations.get_product_list(obs)
        lc_mask = [str(fn).endswith("_lc.fits") for fn in prods["productFilename"]]
        sel = prods[np.array(lc_mask, dtype=bool)]
        if len(sel) == 0:
            continue
        manifest = Observations.download_products(sel, mrp_only=False)
        for local_path in manifest["Local Path"]:
            with fits.open(local_path) as hdul:
                sec = int(hdul[0].header.get("SECTOR", -1))
            if sec in allowed and sec not in sector_paths:
                sector_paths[sec] = str(local_path)

    results = {"mode": "live_mast", "tic": TIC_ID, "period_d": PERIOD_D, "t0_bjd": T0_BJD, "pipelines": {}}
    for flux_col, err_col, label in [
        ("PDCSAP_FLUX", "PDCSAP_FLUX_ERR", "PDCSAP"),
        ("SAP_FLUX", "SAP_FLUX_ERR", "SAP"),
    ]:
        dt_all, ppm_all, err_all, par_all = [], [], [], []
        n_transits = 0
        for sec, local_path in sorted(sector_paths.items()):
            with fits.open(local_path) as hdul:
                d = hdul[1].data
                t = np.asarray(d["TIME"], dtype=float)
                f = np.asarray(d[flux_col], dtype=float)
                fe = np.asarray(d[err_col], dtype=float)
                q = np.asarray(d["QUALITY"], dtype=int)
            good = np.isfinite(t) & np.isfinite(f) & np.isfinite(fe) & (f > 0) & (fe > 0) & (q == 0)
            t, f, fe = t[good], f[good], fe[good]
            t_min, t_max = float(np.min(t)), float(np.max(t))
            for k in CLEAN_EPOCHS:
                tc = T0_BTJD + k * PERIOD_D
                if not (t_min - 0.1 < tc < t_max + 0.1):
                    continue
                res = local_poly_detrend(t, f, fe, tc, half_oot=0.65, mask_in=0.09, deg=2)
                if res is None:
                    continue
                tw, fn, en = res
                dt_hr = (tw - tc) * 24.0
                if int(np.sum(np.abs(dt_hr) <= 1.5)) < 4:
                    continue
                n_transits += 1
                dt_all.append(dt_hr)
                ppm_all.append((fn - 1.0) * 1e6)
                err_all.append(en * 1e6)
                par_all.append(np.full(len(dt_hr), abs(k) % 2, dtype=int))

        dt_arr = np.concatenate(dt_all)
        ppm_arr = np.concatenate(ppm_all)
        err_arr = np.concatenate(err_all)
        par_arr = np.concatenate(par_all)

        in_core = np.abs(dt_arr) <= 1.35
        w = 1.0 / (err_arr[in_core] ** 2)
        depth = -float(np.sum(w * ppm_arr[in_core]) / np.sum(w))
        err_white = float(math.sqrt(1.0 / np.sum(w)))
        err_red = err_white * BETA_RED_NOISE

        om = in_core & (par_arr == 1)
        em = in_core & (par_arr == 0)
        wo, we = 1.0 / (err_arr[om] ** 2), 1.0 / (err_arr[em] ** 2)
        do = -float(np.sum(wo * ppm_arr[om]) / np.sum(wo))
        de = -float(np.sum(we * ppm_arr[em]) / np.sum(we))
        eo = float(math.sqrt(1.0 / np.sum(wo))) * BETA_RED_NOISE
        ee = float(math.sqrt(1.0 / np.sum(we))) * BETA_RED_NOISE

        results["pipelines"][label] = {
            "n_transits": n_transits,
            "core_depth_ppm": round(depth, 2),
            "err_white_ppm": round(err_white, 2),
            "err_red_noise_ppm": round(err_red, 2),
            "snr_red_noise": round(depth / err_red, 2),
            "odd_depth_ppm": round(do, 2),
            "even_depth_ppm": round(de, 2),
            "odd_even_sigma_red_noise": round(abs(do - de) / math.hypot(eo, ee), 2),
        }
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify TOI-5526 b TESS-SPOC transits.")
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
