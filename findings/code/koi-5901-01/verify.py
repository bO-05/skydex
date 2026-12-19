#!/usr/bin/env python3
"""Self-contained public-MAST Kepler transit verification script for Skydex finding `koi-5901-01`.

Verifies the bundled 18-quarter Kepler Q0-Q17 phase-folded binned photometry (`folds.json`)
offline (`--offline`), or queries public NASA MAST Kepler Long-Cadence light curves for
KIC 11456256 directly to confirm transit depth and PDCSAP/SAP parity.

Usage:
    python3 findings/code/koi-5901-01/verify.py [--offline]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

SLUG = "koi-5901-01"
KIC_ID = "11456256"
PERIOD_D = 61.6119659
T0_BJD = 2455644.603330
T0_BKJD = T0_BJD - 2454833.0
CORE_HALF_HR = 6.0
OOT_MIN_HR = 9.0


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text(encoding="utf-8"))
    out = {
        "slug": payload["slug"],
        "kic": payload["kic"],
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
        obs_collection="Kepler",
        target_name=f"kplr0{KIC_ID}",
        dataproduct_type="timeseries",
    )
    prods = Observations.get_product_list(obs)
    lc_mask = [str(fn).endswith("_llc.fits") for fn in prods["productFilename"]]
    selected = prods[np.array(lc_mask, dtype=bool)]
    if len(selected) == 0:
        return {"kic": KIC_ID, "error": "No public Kepler Long-Cadence light curves found"}
    manifest = Observations.download_products(selected, mrp_only=False)
    results = {"slug": SLUG, "kic": KIC_ID, "period_d": PERIOD_D, "t0_bjd": T0_BJD, "pipelines": {}}
    oot_in_d = OOT_MIN_HR / 24.0
    oot_out_d = 1.5
    for col, ecol, label in [("PDCSAP_FLUX", "PDCSAP_FLUX_ERR", "PDCSAP"), ("SAP_FLUX", "SAP_FLUX_ERR", "SAP")]:
        dts, ppms, errs = [], [], []
        n_tr = 0
        for lp in sorted(manifest["Local Path"]):
            with fits.open(lp) as hdul:
                d = hdul[1].data
                t = np.asarray(d["TIME"], dtype=float)
                f = np.asarray(d[col], dtype=float)
                fe = np.asarray(d[ecol], dtype=float)
                q = np.asarray(d["SAP_QUALITY"], dtype=int)
            g = np.isfinite(t) & np.isfinite(f) & np.isfinite(fe) & (fe > 0) & (q == 0)
            t, f, fe = t[g], f[g], fe[g]
            if len(t) == 0:
                continue
            emin = int(math.floor((t.min() - T0_BKJD) / PERIOD_D)) - 1
            emax = int(math.ceil((t.max() - T0_BKJD) / PERIOD_D)) + 1
            for ep in range(emin, emax + 1):
                tc = T0_BKJD + ep * PERIOD_D
                mw = np.abs(t - tc) <= oot_out_d
                dtw = t[mw] - tc
                mo = (np.abs(dtw) >= oot_in_d) & (np.abs(dtw) <= oot_out_d)
                if np.sum(mo & (dtw < 0)) < 5 or np.sum(mo & (dtw > 0)) < 5:
                    continue
                if np.sum(np.abs(dtw) <= CORE_HALF_HR / 24.0) < 5:
                    continue
                tr = np.polyval(np.polyfit(dtw[mo], f[mw][mo], 1), dtw)
                if np.any(tr <= 0):
                    continue
                dts.append(dtw * 24.0)
                ppms.append((f[mw] / tr - 1.0) * 1e6)
                errs.append((fe[mw] / tr) * 1e6)
                n_tr += 1
        dt_a, ppm_a, err_a = map(np.concatenate, (dts, ppms, errs))
        core = np.abs(dt_a) <= CORE_HALF_HR
        w = 1.0 / (err_a[core] ** 2)
        depth = -float(np.sum(w * ppm_a[core]) / np.sum(w))
        err_w = float(math.sqrt(1.0 / np.sum(w)))
        results["pipelines"][label] = {
            "n_transits": n_tr,
            "core_depth_ppm": round(depth, 2),
            "err_white_ppm": round(err_w, 2),
            "snr_white": round(depth / err_w, 2),
        }
    return results


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify Kepler transit signal for KOI-5901.01.")
    ap.add_argument("--offline", action="store_true", help="Verify bundled folds.json without MAST download.")
    args = ap.parse_args()
    folds_path = Path(__file__).resolve().parent / "folds.json"
    print(json.dumps(verify_offline_folds(folds_path) if args.offline else verify_live_mast(), indent=2))


if __name__ == "__main__":
    main()
