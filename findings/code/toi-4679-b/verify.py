#!/usr/bin/env python3
"""Self-contained public-MAST transit verification script for Skydex finding `toi-4679-b`.

Verifies the bundled phase-folded binned photometry (`folds.json`) offline (`--offline`),
or queries public NASA MAST TESS light curves for TIC 283605976 directly to confirm the
transit depth, PDCSAP/SAP parity, and odd/even consistency across 7 transit-bearing sectors.

Usage:
    python3 findings/code/toi-4679-b/verify.py [--offline]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

SLUG = "toi-4679-b"
TIC_ID = "283605976"
PERIOD_D = 6.8171168
T0_BJD = 2459543.1450298
T0_BTJD = T0_BJD - 2457000.0
CORE_HALF_HR = 1.5
OOT_MIN_HR = 2.6
OOT_MAX_HR = 8.4
TRANSIT_SECTORS = {5, 32, 42, 43, 44, 70, 71}


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text(encoding="utf-8"))
    out = {
        "slug": payload["slug"],
        "tic": payload["tic"],
        "n_clean_transits": payload["n_clean_transits"],
        "error_bar_convention": payload.get("error_bar_convention", "red-noise-scaled"),
        "series": {},
    }
    for s in payload["series"]:
        pts = np.asarray(s["points"], dtype=float)
        in_core = np.abs(pts[:, 0]) <= CORE_HALF_HR
        oot = np.abs(pts[:, 0]) >= OOT_MIN_HR
        w_in = 1.0 / (pts[in_core, 2] ** 2)
        depth_ppm = -float(np.sum(w_in * pts[in_core, 1]) / np.sum(w_in))
        err_ppm = float(math.sqrt(1.0 / np.sum(w_in)))
        oot_mean = float(np.mean(pts[oot, 1]))
        out["series"][s["label"]] = {
            "n_bins": int(len(pts)),
            "core_depth_ppm": round(depth_ppm, 2),
            "core_err_ppm": round(err_ppm, 2),
            "core_snr": round(depth_ppm / err_ppm, 2),
            "oot_mean_ppm": round(oot_mean, 2),
        }
    return out


def verify_live_mast() -> dict:
    from astropy.io import fits
    from astroquery.mast import Observations

    obs = Observations.query_criteria(
        target_name=TIC_ID,
        provenance_name=["SPOC", "TESS-SPOC"],
        dataproduct_type="timeseries",
    )
    prods = Observations.get_product_list(obs)
    lc_mask = [str(fn).endswith("_lc.fits") for fn in prods["productFilename"]]
    selected = prods[np.array(lc_mask, dtype=bool)]
    if len(selected) == 0:
        return {"tic": TIC_ID, "error": "No public SPOC/TESS-SPOC light curves found"}
    manifest = Observations.download_products(selected, mrp_only=False)
    results = {"slug": SLUG, "tic": TIC_ID, "period_d": PERIOD_D, "t0_bjd": T0_BJD, "pipelines": {}}
    for col, ecol, label in [("PDCSAP_FLUX", "PDCSAP_FLUX_ERR", "PDCSAP"), ("SAP_FLUX", "SAP_FLUX_ERR", "SAP")]:
        dts, ppms, errs, pars = [], [], [], []
        n_tr = 0
        for lp in sorted(manifest["Local Path"]):
            with fits.open(lp) as hdul:
                sec = int(hdul[0].header.get("SECTOR", -1))
                if sec not in TRANSIT_SECTORS:
                    continue
                d = hdul[1].data
                t = np.asarray(d["TIME"], dtype=float)
                f = np.asarray(d[col], dtype=float)
                fe = np.asarray(d[ecol], dtype=float)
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
                if np.sum(mo) < 6 or np.sum(np.abs(dtw_hr) <= CORE_HALF_HR) < 2:
                    continue
                if np.sum(mo & (dtw_hr < 0)) >= 3 and np.sum(mo & (dtw_hr > 0)) >= 3:
                    tr = np.polyval(np.polyfit(dtw_hr[mo], f[mw][mo], 1), dtw_hr)
                else:
                    tr = np.full_like(dtw_hr, np.median(f[mw][mo]))
                if np.any(tr <= 0):
                    continue
                dts.append(dtw_hr)
                ppms.append((f[mw] / tr - 1.0) * 1e6)
                errs.append((fe[mw] / tr) * 1e6)
                pars.append(np.full(len(dtw_hr), abs(ep) % 2, dtype=int))
                n_tr += 1
        dt_a, ppm_a, err_a, par_a = map(np.concatenate, (dts, ppms, errs, pars))
        core = np.abs(dt_a) <= CORE_HALF_HR
        w = 1.0 / (err_a[core] ** 2)
        depth = -float(np.sum(w * ppm_a[core]) / np.sum(w))
        err_w = float(math.sqrt(1.0 / np.sum(w)))
        om, em = core & (par_a == 1), core & (par_a == 0)
        w_odd, w_even = 1.0 / (err_a[om] ** 2), 1.0 / (err_a[em] ** 2)
        do = -float(np.sum(w_odd * ppm_a[om]) / np.sum(w_odd))
        de = -float(np.sum(w_even * ppm_a[em]) / np.sum(w_even))
        eo, ee = math.sqrt(1.0 / np.sum(w_odd)), math.sqrt(1.0 / np.sum(w_even))
        results["pipelines"][label] = {
            "n_transits": n_tr,
            "core_depth_ppm": round(depth, 2),
            "err_white_ppm": round(err_w, 2),
            "snr_white": round(depth / err_w, 2),
            "odd_depth_ppm": round(do, 2),
            "even_depth_ppm": round(de, 2),
            "odd_even_sigma": round(abs(do - de) / math.hypot(eo, ee), 2),
        }
    return results


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify transit signal for toi-4679-b.")
    ap.add_argument("--offline", action="store_true", help="Verify bundled folds.json without MAST download.")
    args = ap.parse_args()
    folds_path = Path(__file__).resolve().parent / "folds.json"
    print(json.dumps(verify_offline_folds(folds_path) if args.offline else verify_live_mast(), indent=2))


if __name__ == "__main__":
    main()
