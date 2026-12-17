#!/usr/bin/env python3
"""Self-contained public-MAST transit verification script for Skydex finding `toi-863-b`.

Downloads public NASA MAST TESS SPOC 120-second light curves for TIC 238898571
(TOI-863 / CD-49 2136, Sectors 5, 6, 7, 32, 33, 34, 61, 68, 87, 88, and 98),
applies QUALITY == 0, a 0.15-day orbit-edge guard, and a 500 ppm per-transit
curved background filter, performs per-transit local quadratic out-of-transit
detrending across the 472 clean transits, and verifies transit depth, PDCSAP/SAP
agreement, odd/even consistency, and the binned phase-folded curve stored in
`folds.json`.

Usage:
    python3 findings/code/toi-863-b/verify.py [--offline]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

TIC_ID = "238898571"
PERIOD_D = 0.5251205
T0_BJD = 2459247.143678
T0_BTJD = T0_BJD - 2457000.0
T14_D_NOM = 0.048
CORE_HALF_D = 0.018
OOT_IN_D = 0.036
OOT_OUT_D = 0.150
EDGE_GUARD_D = 0.15
BKG_EXTREME_CUT_PPM = 500.0
BETA_RED_NOISE = 1.2377


def build_edge_guard_mask(t_arr: np.ndarray, gap_thresh_d: float = 0.25, guard_d: float = EDGE_GUARD_D) -> np.ndarray:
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
    mo = (np.abs(dt) >= OOT_IN_D) & (np.abs(dt) <= OOT_OUT_D) & np.isfinite(f_w) & np.isfinite(e_w) & (e_w > 0)
    if np.sum(mo & (dt < 0)) < 10 or np.sum(mo & (dt > 0)) < 10:
        return None, None
    coeff = np.polyfit(dt[mo], f_w[mo], deg)
    trend = np.polyval(coeff, dt)
    resid = f_w[mo] - trend[mo]
    mad = 1.4826 * np.median(np.abs(resid - np.median(resid)))
    if mad > 0:
        mo_clean = mo & (np.abs(f_w - trend) <= 4.5 * mad)
        if np.sum(mo_clean & (dt < 0)) >= 8 and np.sum(mo_clean & (dt > 0)) >= 8:
            coeff = np.polyfit(dt[mo_clean], f_w[mo_clean], deg)
            trend = np.polyval(coeff, dt)
    if np.any(trend <= 0):
        return None, None
    return (f_w / trend - 1.0) * 1e6, (e_w / trend) * 1e6


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text())
    out = {
        "slug": payload["slug"],
        "tic": payload["tic"],
        "n_clean_transits": payload["n_clean_transits"],
        "error_bar_convention": payload.get("error_bar_convention", "beta-inflated"),
        "series": {},
    }
    for s in payload["series"]:
        pts = np.asarray(s["points"], dtype=float)
        in_core = np.abs(pts[:, 0]) <= 0.45
        oot = np.abs(pts[:, 0]) >= 0.85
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
    lc_mask = [
        str(fn).endswith("-s_lc.fits")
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
        for local_path in sorted(manifest["Local Path"]):
            with fits.open(local_path) as hdul:
                d = hdul[1].data
                t = np.asarray(d["TIME"], dtype=float)
                f = np.asarray(d[flux_col], dtype=float)
                fe = np.asarray(d[err_col], dtype=float)
                fsap = np.asarray(d["SAP_FLUX"], dtype=float)
                bkg = np.asarray(d["SAP_BKG"], dtype=float)
                q = np.asarray(d["QUALITY"], dtype=int)
            good = np.isfinite(t) & np.isfinite(f) & np.isfinite(fe) & (fe > 0) & np.isfinite(fsap) & (q == 0)
            t, f, fe, fsap, bkg = t[good], f[good], fe[good], fsap[good], bkg[good]
            eok = build_edge_guard_mask(t)
            med_sap = float(np.nanmedian(fsap))

            e_min = int(math.floor((t.min() - T0_BTJD) / PERIOD_D)) - 1
            e_max = int(math.ceil((t.max() - T0_BTJD) / PERIOD_D)) + 1
            for ep in range(e_min, e_max + 1):
                tc = T0_BTJD + ep * PERIOD_D
                mw = (np.abs(t - tc) <= OOT_OUT_D) & eok
                if np.sum(np.abs(t[mw] - tc) <= 0.5 * T14_D_NOM) < 12:
                    continue
                dtw = t[mw] - tc
                mo_b = (np.abs(dtw) >= OOT_IN_D) & (np.abs(dtw) <= OOT_OUT_D) & np.isfinite(bkg[mw])
                mi_b = (np.abs(dtw) <= CORE_HALF_D) & np.isfinite(bkg[mw])
                bkg_shift = 0.0
                if np.sum(mo_b) >= 20 and np.sum(mi_b) >= 6:
                    cb2 = np.polyfit(dtw[mo_b], bkg[mw][mo_b], 2)
                    rb2 = bkg[mw] - np.polyval(cb2, dtw)
                    bkg_shift = float((np.mean(rb2[mi_b]) - np.mean(rb2[mo_b])) / med_sap) * 1e6
                if abs(bkg_shift) > BKG_EXTREME_CUT_PPM:
                    continue
                rel_ppm, err_ppm = detrend_window(dtw, f[mw], fe[mw], deg=2)
                if rel_ppm is None:
                    continue
                dt_all.append(dtw * 24.0)
                ppm_all.append(rel_ppm)
                err_all.append(err_ppm)
                parity_all.append(np.full(len(dtw), abs(ep) % 2, dtype=int))
                n_transits += 1

        dt_arr = np.concatenate(dt_all)
        ppm_arr = np.concatenate(ppm_all)
        err_arr = np.concatenate(err_all)
        par_arr = np.concatenate(parity_all)

        core = np.abs(dt_arr) <= CORE_HALF_D * 24.0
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
    parser = argparse.ArgumentParser(description="Verify TOI-863 b TESS SPOC transit signal.")
    parser.add_argument("--offline", action="store_true", help="Verify bundled folds.json without MAST download.")
    args = parser.parse_args()

    folds_path = Path(__file__).resolve().parent / "folds.json"
    if args.offline:
        print(json.dumps(verify_offline_folds(folds_path), indent=2))
    else:
        print(json.dumps(verify_live_mast(), indent=2))


if __name__ == "__main__":
    main()
