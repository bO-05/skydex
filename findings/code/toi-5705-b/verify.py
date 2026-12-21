#!/usr/bin/env python3
"""Self-contained public-MAST transit verification script for Skydex finding `toi-5705-b`.

Downloads public NASA MAST TESS SPOC 120-second light curves for TIC 165625229
(TOI-5705 / TYC 3871-283-1, Sectors 16, 22, 23, 24, 49, 50, 76, and 77),
applies QUALITY == 0 and a 0.25-day orbit-edge guard, performs per-transit
local quadratic out-of-transit detrending with per-sector empirical red-noise
weights across the 13 clean transits, and verifies transit depth, PDCSAP/SAP
agreement, odd/even consistency, and the binned phase-folded curve stored in
`folds.json`.

Usage:
    python3 findings/code/toi-5705-b/verify.py [--offline]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

TIC_ID = "165625229"
PERIOD_D = 10.5998136
T0_BJD = 2459464.0450816
T0_BTJD = T0_BJD - 2457000.0
T14_D_NOM = 3.587042 / 24.0
CORE_HALF_D = 0.060
OOT_IN_D = 0.110
OOT_OUT_D = 0.350
EDGE_GUARD_D = 0.25

BETA_PDC = {
    16: 6.5418,
    22: 2.1855,
    23: 1.9171,
    24: 3.7015,
    49: 1.9325,
    50: 1.7872,
    76: 2.4986,
    77: 3.1051,
}
BETA_SAP = {
    16: 1.0346,
    22: 1.4916,
    23: 1.8613,
    24: 1.2579,
    49: 1.3391,
    50: 1.7758,
    76: 1.5016,
    77: 1.6303,
}


def build_edge_guard_mask(
    t_arr: np.ndarray, gap_thresh_d: float = 0.5, guard_d: float = EDGE_GUARD_D
) -> np.ndarray:
    ok = np.ones(len(t_arr), dtype=bool)
    if len(t_arr) == 0:
        return ok
    gaps = np.where(np.diff(t_arr) > gap_thresh_d)[0]
    starts = np.concatenate([[0], gaps + 1])
    ends = np.concatenate([gaps, [len(t_arr) - 1]])
    for s_idx, e_idx in zip(starts, ends):
        seg = t_arr[s_idx : e_idx + 1]
        if seg[-1] - seg[0] <= 2.0 * guard_d:
            ok[s_idx : e_idx + 1] = False
        else:
            ok[s_idx : e_idx + 1] = (seg >= seg[0] + guard_d) & (seg <= seg[-1] - guard_d)
    return ok


def detrend_window(dt: np.ndarray, f_w: np.ndarray, e_w: np.ndarray, deg: int = 2):
    mo = (
        (np.abs(dt) >= OOT_IN_D)
        & (np.abs(dt) <= OOT_OUT_D)
        & np.isfinite(f_w)
        & np.isfinite(e_w)
        & (e_w > 0)
    )
    if np.sum(mo & (dt < 0)) < 15 or np.sum(mo & (dt > 0)) < 15:
        return None, None
    coeff = np.polyfit(dt[mo], f_w[mo], deg)
    trend = np.polyval(coeff, dt)
    resid = f_w[mo] - trend[mo]
    mad = 1.4826 * np.median(np.abs(resid - np.median(resid)))
    if mad > 0:
        mo_clean = mo & (np.abs(f_w - trend) <= 4.5 * mad)
        if np.sum(mo_clean & (dt < 0)) >= 12 and np.sum(mo_clean & (dt > 0)) >= 12:
            coeff = np.polyfit(dt[mo_clean], f_w[mo_clean], deg)
            trend = np.polyval(coeff, dt)
    if np.any(trend <= 0):
        return None, None
    return (f_w / trend - 1.0) * 1e6, (e_w / trend) * 1e6


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text(encoding="utf-8"))
    out = {
        "slug": payload["slug"],
        "tic": payload["tic"],
        "n_clean_transits": payload["n_clean_transits"],
        "error_bar_convention": payload.get("error_bar_convention", "beta-inflated"),
        "series": {},
    }
    for s in payload["series"]:
        pts = np.asarray(s["points"], dtype=float)
        in_core = np.abs(pts[:, 0]) <= 1.3
        oot = np.abs(pts[:, 0]) >= 2.6
        w_in = 1.0 / (pts[in_core, 2] ** 2)
        depth_ppm = -float(np.sum(w_in * pts[in_core, 1]) / np.sum(w_in))
        err_beta_ppm = float(math.sqrt(1.0 / np.sum(w_in)))
        oot_mean = float(np.mean(pts[oot, 1]))
        out["series"][s["label"]] = {
            "n_bins": int(len(pts)),
            "core_depth_ppm": round(depth_ppm, 2),
            "core_err_beta_ppm": round(err_beta_ppm, 2),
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
    lc_mask = [str(fn).endswith("-s_lc.fits") for fn in prods["productFilename"]]
    selected = prods[np.array(lc_mask, dtype=bool)]
    if len(selected) == 0:
        return {"tic": TIC_ID, "error": "No public SPOC 120-s light curves found"}

    manifest = Observations.download_products(selected, mrp_only=False)
    results = {"tic": TIC_ID, "period_d": PERIOD_D, "t0_bjd": T0_BJD, "pipelines": {}}

    for flux_col, err_col, beta_map, label in [
        ("PDCSAP_FLUX", "PDCSAP_FLUX_ERR", BETA_PDC, "PDCSAP"),
        ("SAP_FLUX", "SAP_FLUX_ERR", BETA_SAP, "SAP"),
    ]:
        dt_all, ppm_all, eb_all, ew_all, parity_all = [], [], [], [], []
        n_transits = 0
        for local_path in sorted(manifest["Local Path"]):
            with fits.open(local_path) as hdul:
                sec = int(hdul[0].header["SECTOR"])
                d = hdul[1].data
                t = np.asarray(d["TIME"], dtype=float)
                f = np.asarray(d[flux_col], dtype=float)
                fe = np.asarray(d[err_col], dtype=float)
                q = np.asarray(d["QUALITY"], dtype=int)
            good = np.isfinite(t) & np.isfinite(f) & np.isfinite(fe) & (fe > 0) & (q == 0)
            t, f, fe = t[good], f[good], fe[good]
            eok = build_edge_guard_mask(t)
            beta_s = beta_map.get(sec, 2.342)

            e_min = int(math.floor((t.min() - T0_BTJD) / PERIOD_D)) - 1
            e_max = int(math.ceil((t.max() - T0_BTJD) / PERIOD_D)) + 1
            for ep in range(e_min, e_max + 1):
                tc = T0_BTJD + ep * PERIOD_D
                if np.sum((np.abs(t - tc) <= 0.5 * T14_D_NOM) & eok) < 40:
                    continue
                mw = (np.abs(t - tc) <= OOT_OUT_D) & eok
                dtw = t[mw] - tc
                rel_ppm, err_ppm = detrend_window(dtw, f[mw], fe[mw], deg=2)
                if rel_ppm is None:
                    continue
                dt_all.append(dtw * 24.0)
                ppm_all.append(rel_ppm)
                ew_all.append(err_ppm)
                eb_all.append(err_ppm * beta_s)
                parity_all.append(np.full(len(dtw), abs(ep) % 2, dtype=int))
                n_transits += 1

        dt_arr = np.concatenate(dt_all)
        ppm_arr = np.concatenate(ppm_all)
        eb_arr = np.concatenate(eb_all)
        ew_arr = np.concatenate(ew_all)
        par_arr = np.concatenate(parity_all)

        core = np.abs(dt_arr) <= CORE_HALF_D * 24.0
        w = 1.0 / (eb_arr[core] ** 2)
        depth = -float(np.sum(w * ppm_arr[core]) / np.sum(w))
        err_b = float(math.sqrt(1.0 / np.sum(w)))
        err_w = float(math.sqrt(1.0 / np.sum(1.0 / (ew_arr[core] ** 2))))

        odd_m = core & (par_arr == 1)
        even_m = core & (par_arr == 0)
        w_o, w_e = 1.0 / (eb_arr[odd_m] ** 2), 1.0 / (eb_arr[even_m] ** 2)
        d_odd = -float(np.sum(w_o * ppm_arr[odd_m]) / np.sum(w_o))
        d_even = -float(np.sum(w_e * ppm_arr[even_m]) / np.sum(w_e))
        e_odd = float(math.sqrt(1.0 / np.sum(w_o)))
        e_even = float(math.sqrt(1.0 / np.sum(w_e)))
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
    parser = argparse.ArgumentParser(description="Verify TOI-5705 b TESS SPOC transit signal.")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Verify bundled folds.json without MAST download.",
    )
    args = parser.parse_args()

    folds_path = Path(__file__).resolve().parent / "folds.json"
    if args.offline:
        print(json.dumps(verify_offline_folds(folds_path), indent=2))
    else:
        print(json.dumps(verify_live_mast(), indent=2))


if __name__ == "__main__":
    main()
