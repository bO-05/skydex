#!/usr/bin/env python3
"""Self-contained public-MAST transit verification script for Skydex finding `toi-4071-b`.

Downloads public NASA MAST TESS SPOC 120-second light curves for TIC 115182469
(TOI-4071 / TYC 3069-1114-1, Sectors 24, 25, 51, 52, 78, and 79), applies
QUALITY == 0 and a 0.25-day orbit-edge guard, excludes the in-transit Sector 51
momentum-dump epoch (E = +2), performs per-transit local quadratic out-of-transit
detrending across the 16 clean transits, and verifies transit depth, PDCSAP/SAP
agreement, odd/even consistency, and the binned phase-folded curve stored in
`folds.json`.

Usage:
    python3 findings/code/toi-4071-b/verify.py [--offline]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

TIC_ID = "115182469"
PERIOD_D = 6.5177738
T0_BJD = 2459685.678445
T0_BTJD = T0_BJD - 2457000.0
T14_HR = 2.635
T14_D = T14_HR / 24.0
EDGE_GUARD_D = 0.25
BETA_RED_NOISE = 1.6198
EXCLUDED_EPOCHS = {2}


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text())
    out = {"slug": payload["slug"], "n_clean_transits": payload["n_clean_transits"], "series": {}}
    for s in payload["series"]:
        pts = np.asarray(s["points"], dtype=float)
        in_core = np.abs(pts[:, 0]) <= 1.05
        oot = np.abs(pts[:, 0]) >= 1.65
        w_in = 1.0 / (pts[in_core, 2] ** 2)
        depth_ppm = -float(np.sum(w_in * pts[in_core, 1]) / np.sum(w_in))
        err_white_ppm = float(math.sqrt(1.0 / np.sum(w_in)))
        err_beta_ppm = err_white_ppm * BETA_RED_NOISE
        oot_mean = float(np.mean(pts[oot, 1]))
        out["series"][s["label"]] = {
            "n_bins": int(len(pts)),
            "core_depth_ppm": round(depth_ppm, 2),
            "core_err_white_ppm": round(err_white_ppm, 2),
            "core_err_beta_ppm": round(err_beta_ppm, 2),
            "core_snr_white": round(depth_ppm / err_white_ppm, 2),
            "core_snr_beta": round(depth_ppm / err_beta_ppm, 2),
            "oot_mean_ppm": round(oot_mean, 2),
        }
    return out


def verify_live_mast() -> dict:
    from astropy.io import fits
    from astroquery.mast import Observations

    obs = Observations.query_criteria(
        obs_collection="TESS",
        target_name=TIC_ID,
        dataproduct_type="timeseries",
    )
    prods = Observations.get_product_list(obs)
    lc_mask = [
        str(fn).endswith("_lc.fits") and "-s_" in str(fn)
        for fn in prods["productFilename"]
    ]
    selected = prods[np.array(lc_mask, dtype=bool)]
    if len(selected) == 0:
        return {"tic": TIC_ID, "error": "No public SPOC 120-s light curves found"}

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
                d = hdul[1].data
                t = np.asarray(d["TIME"], dtype=float)
                f = np.asarray(d[flux_col], dtype=float)
                fe = np.asarray(d[err_col], dtype=float)
                q = np.asarray(d["QUALITY"], dtype=int)
            good = np.isfinite(t) & np.isfinite(f) & np.isfinite(fe) & (fe > 0) & (q == 0)
            t, f, fe = t[good], f[good], fe[good]
            gaps = np.where(np.diff(t) > 0.5)[0]
            starts = np.concatenate([[0], gaps + 1])
            ends = np.concatenate([gaps, [len(t) - 1]])
            keep = np.zeros(len(t), dtype=bool)
            for s_idx, e_idx in zip(starts, ends):
                seg = t[s_idx : e_idx + 1]
                if seg[-1] - seg[0] > 2.0 * EDGE_GUARD_D:
                    keep[s_idx : e_idx + 1] = (seg >= seg[0] + EDGE_GUARD_D) & (seg <= seg[-1] - EDGE_GUARD_D)
            t, f, fe = t[keep], f[keep], fe[keep]

            e_min = int(math.floor((t.min() - T0_BTJD) / PERIOD_D)) - 1
            e_max = int(math.ceil((t.max() - T0_BTJD) / PERIOD_D)) + 1
            for ep in range(e_min, e_max + 1):
                if ep in EXCLUDED_EPOCHS:
                    continue
                tc = T0_BTJD + ep * PERIOD_D
                w = np.abs(t - tc) <= 0.45
                if np.sum(w) < 80:
                    continue
                dt = t[w] - tc
                fw, few = f[w], fe[w]
                in_tr = np.abs(dt) <= 0.5 * T14_D
                oot = np.abs(dt) >= (0.5 * T14_D + 0.02)
                if np.sum(in_tr) < 30 or np.sum(oot & (dt < 0)) < 20 or np.sum(oot & (dt > 0)) < 20:
                    continue
                med = np.median(fw[oot])
                yn, yen = fw / med, few / med
                coeff = np.polyfit(dt[oot], yn[oot], 2, w=1.0 / yen[oot])
                trend = np.polyval(coeff, dt)
                rel_ppm = (yn / trend - 1.0) * 1e6
                err_ppm = (yen / trend) * 1e6
                dt_all.append(dt * 24.0)
                ppm_all.append(rel_ppm)
                err_all.append(err_ppm)
                parity_all.append(np.full(len(dt), abs(ep) % 2, dtype=int))
                n_transits += 1

        dt_arr = np.concatenate(dt_all)
        ppm_arr = np.concatenate(ppm_all)
        err_arr = np.concatenate(err_all)
        par_arr = np.concatenate(parity_all)

        core = np.abs(dt_arr) <= 1.05
        w = 1.0 / (err_arr[core] ** 2)
        depth = -float(np.sum(w * ppm_arr[core]) / np.sum(w))
        err_w = float(math.sqrt(1.0 / np.sum(w)))
        err_b = err_w * BETA_RED_NOISE

        odd_m = core & (par_arr == 1)
        even_m = core & (par_arr == 0)
        w_o, w_e = 1.0 / (err_arr[odd_m] ** 2), 1.0 / (err_arr[even_m] ** 2)
        d_odd = -float(np.sum(w_o * ppm_arr[odd_m]) / np.sum(w_o))
        d_even = -float(np.sum(w_e * ppm_arr[even_m]) / np.sum(w_e))
        e_odd = float(math.sqrt(1.0 / np.sum(w_o))) * BETA_RED_NOISE
        e_even = float(math.sqrt(1.0 / np.sum(w_e))) * BETA_RED_NOISE
        oe_sig = abs(d_odd - d_even) / math.hypot(e_odd, e_even)

        results["pipelines"][label] = {
            "n_clean_transits": n_transits,
            "core_depth_ppm": round(depth, 2),
            "err_white_ppm": round(err_w, 2),
            "err_red_noise_ppm": round(err_b, 2),
            "snr_white": round(depth / err_w, 2),
            "snr_red_noise": round(depth / err_b, 2),
            "odd_depth_ppm": round(d_odd, 2),
            "even_depth_ppm": round(d_even, 2),
            "odd_even_sigma": round(oe_sig, 2),
        }
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify TOI-4071 b TESS SPOC transit signal.")
    parser.add_argument("--offline", action="store_true", help="Verify bundled folds.json without MAST download.")
    args = parser.parse_args()

    folds_path = Path(__file__).resolve().parent / "folds.json"
    if args.offline:
        print(json.dumps(verify_offline_folds(folds_path), indent=2))
    else:
        print(json.dumps(verify_live_mast(), indent=2))


if __name__ == "__main__":
    main()
