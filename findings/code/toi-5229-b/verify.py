#!/usr/bin/env python3
"""Self-contained public-MAST transit verification script for Skydex finding `toi-5229-b`.

Verifies the bundled 39-sector locally detrended phase-folded binned photometry
(`folds.json`) offline (`--offline`), or downloads public NASA MAST SPOC 120 s
and TESS-SPOC FFI light curves for TIC 288428649 directly to verify the transit
depth, SPOC vs. TESS-SPOC FFI parity, and odd/even consistency.

Usage:
    python3 findings/code/toi-5229-b/verify.py [--offline]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

SLUG = "toi-5229-b"
TIC_ID = "288428649"
PERIOD_D = 5.9184647
T0_BJD = 2460362.700542
T0_BTJD = T0_BJD - 2457000.0
CORE_HALF_HR = 1.35
OOT_MIN_HR = 2.0
OOT_MAX_HR = 9.0
SPOC_120S_SECTORS = {57, 58, 59, 60, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 84, 85, 86}
FFI_SECTORS = {14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 40, 41, 47, 48, 49, 50, 51, 52, 53, 54, 55}


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text(encoding="utf-8"))
    out = {
        "slug": payload["slug"],
        "tic": payload["tic"],
        "period_d": payload["period_d"],
        "t0_bjd_tdb": payload["t0_bjd_tdb"],
        "n_sectors_all_transit_bearing": len(payload["sectors_all_transit_bearing"]),
        "n_clean_transits_total": payload["n_clean_transits_total"],
        "error_bar_convention": payload["error_bar_convention"],
        "series": {},
    }
    depths = []
    for s in payload["series"]:
        pts = np.asarray(s["points"], dtype=float)
        in_core = np.abs(pts[:, 0]) <= CORE_HALF_HR
        oot = np.abs(pts[:, 0]) >= OOT_MIN_HR
        w_in = 1.0 / (pts[in_core, 2] ** 2)
        depth_ppm = -float(np.sum(w_in * pts[in_core, 1]) / np.sum(w_in))
        err_ppm = float(math.sqrt(1.0 / np.sum(w_in)))
        oot_mean = float(np.mean(pts[oot, 1]))
        depths.append((depth_ppm, err_ppm))
        out["series"][s["label"]] = {
            "n_bins": int(len(pts)),
            "core_depth_ppm": round(depth_ppm, 2),
            "core_err_ppm": round(err_ppm, 2),
            "core_snr": round(depth_ppm / err_ppm, 2),
            "oot_mean_ppm": round(oot_mean, 2),
        }
    if len(depths) == 2:
        d1, e1 = depths[0]
        d2, e2 = depths[1]
        out["spoc_vs_ffi_core_diff_sigma"] = round(abs(d1 - d2) / math.hypot(e1, e2), 2)
    return out


def _extract_transits(files: list[str], allowed_sectors: set[int]) -> dict:
    from astropy.io import fits

    dts, ppms, errs, pars = [], [], [], []
    seen_sectors: set[int] = set()
    n_tr = 0
    for lp in sorted(files):
        with fits.open(lp) as hdul:
            sec = int(hdul[0].header.get("SECTOR", -1))
            if sec not in allowed_sectors or sec in seen_sectors:
                continue
            d = hdul[1].data
            names = set(d.columns.names)
            if "PDCSAP_FLUX" not in names or "PDCSAP_FLUX_ERR" not in names:
                continue
            seen_sectors.add(sec)
            t = np.asarray(d["TIME"], dtype=float)
            f = np.asarray(d["PDCSAP_FLUX"], dtype=float)
            fe = np.asarray(d["PDCSAP_FLUX_ERR"], dtype=float)
            q = np.asarray(d["QUALITY"], dtype=int)
        g = np.isfinite(t) & np.isfinite(f) & np.isfinite(fe) & (fe > 0) & (q == 0)
        t, f, fe = t[g], f[g], fe[g]
        if len(t) == 0:
            continue
        emin = int(math.floor((t.min() - T0_BTJD) / PERIOD_D)) - 1
        emax = int(math.ceil((t.max() - T0_BTJD) / PERIOD_D)) + 1
        for ep in range(emin, emax + 1):
            tc = T0_BTJD + ep * PERIOD_D
            mw = np.abs(t - tc) <= (OOT_MAX_HR / 24.0)
            dtw_hr = (t[mw] - tc) * 24.0
            mo = (np.abs(dtw_hr) >= OOT_MIN_HR) & (np.abs(dtw_hr) <= OOT_MAX_HR)
            ml = mo & (dtw_hr < 0)
            mr = mo & (dtw_hr > 0)
            if np.sum(ml) < 3 or np.sum(mr) < 3 or np.sum(np.abs(dtw_hr) <= CORE_HALF_HR) < 2:
                continue
            tr = np.polyval(np.polyfit(dtw_hr[mo], f[mw][mo], 1), dtw_hr)
            if np.any(tr <= 0):
                continue
            fnorm = f[mw] / tr
            enorm = fe[mw] / tr
            dts.append(dtw_hr)
            ppms.append((fnorm - 1.0) * 1e6)
            errs.append(enorm * 1e6)
            pars.append(np.full(len(dtw_hr), abs(ep) % 2, dtype=int))
            n_tr += 1
    if not dts:
        return {"n_sectors": 0, "n_transits": 0}
    dt_a, ppm_a, err_a, par_a = map(np.concatenate, (dts, ppms, errs, pars))
    core = np.abs(dt_a) <= CORE_HALF_HR
    w = 1.0 / (err_a[core] ** 2)
    depth = -float(np.sum(w * ppm_a[core]) / np.sum(w))
    err_w = float(math.sqrt(1.0 / np.sum(w)))
    om, em = core & (par_a == 1), core & (par_a == 0)
    out = {
        "n_sectors": len(seen_sectors),
        "n_transits": n_tr,
        "core_depth_ppm": round(depth, 2),
        "err_white_ppm": round(err_w, 2),
        "snr_white": round(depth / err_w, 2),
    }
    if np.any(om) and np.any(em):
        w_odd, w_even = 1.0 / (err_a[om] ** 2), 1.0 / (err_a[em] ** 2)
        do = -float(np.sum(w_odd * ppm_a[om]) / np.sum(w_odd))
        de = -float(np.sum(w_even * ppm_a[em]) / np.sum(w_even))
        eo, ee = math.sqrt(1.0 / np.sum(w_odd)), math.sqrt(1.0 / np.sum(w_even))
        out["odd_depth_ppm"] = round(do, 2)
        out["even_depth_ppm"] = round(de, 2)
        out["odd_even_white_sigma"] = round(abs(do - de) / math.hypot(eo, ee), 2)
    return out


def verify_live_mast() -> dict:
    from astroquery.mast import Observations

    results = {"slug": SLUG, "tic": TIC_ID, "period_d": PERIOD_D, "t0_bjd": T0_BJD, "pipelines": {}}
    for prov, sectors, label in [
        ("SPOC", SPOC_120S_SECTORS, "SPOC 120 s PDCSAP"),
        ("TESS-SPOC", FFI_SECTORS, "TESS-SPOC FFI PDCSAP"),
    ]:
        obs = Observations.query_criteria(
            target_name=TIC_ID,
            provenance_name=prov,
            dataproduct_type="timeseries",
        )
        if len(obs) == 0:
            results["pipelines"][label] = {"error": f"No public {prov} light curves found"}
            continue
        prods = Observations.get_product_list(obs)
        lc_mask = [str(fn).endswith("_lc.fits") for fn in prods["productFilename"]]
        selected = prods[np.array(lc_mask, dtype=bool)]
        if len(selected) == 0:
            results["pipelines"][label] = {"error": f"No FITS light curves for {prov}"}
            continue
        manifest = Observations.download_products(selected, mrp_only=False)
        results["pipelines"][label] = _extract_transits(list(manifest["Local Path"]), sectors)
    return results


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify transit signal for toi-5229-b.")
    ap.add_argument("--offline", action="store_true", help="Verify bundled folds.json without MAST download.")
    args = ap.parse_args()
    folds_path = Path(__file__).resolve().parent / "folds.json"
    print(json.dumps(verify_offline_folds(folds_path) if args.offline else verify_live_mast(), indent=2))


if __name__ == "__main__":
    main()
