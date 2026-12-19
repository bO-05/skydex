#!/usr/bin/env python3
"""Self-contained public-MAST transit verification script for Skydex finding `toi-7430-b`.

Verifies the bundled 16-sector locally detrended phase-folded binned photometry
(`folds.json`) offline (`--offline`), or downloads public NASA MAST TESS-SPOC
and MIT QLP light curves for TIC 264193444 directly to verify the transit depth,
SPOC vs. QLP parity, and odd/even consistency after per-transit local linear
baseline removal of the 7.83 d K3V starspot modulation.

Usage:
    python3 findings/code/toi-7430-b/verify.py [--offline]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

SLUG = "toi-7430-b"
TIC_ID = "264193444"
PERIOD_D = 21.4931489
T0_BJD = 2460633.866932
T0_BTJD = T0_BJD - 2457000.0
CORE_HALF_HR = 1.5
OOT_MIN_HR = 2.5
OOT_MAX_HR = 9.6
SPOC_TRANSIT_SECTORS = {17, 18, 24, 25, 26, 53, 60, 78}
QLP_TRANSIT_SECTORS = {58, 73, 79, 85}


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text(encoding="utf-8"))
    out = {
        "slug": payload["slug"],
        "tic": payload["tic"],
        "period_d": payload["period_d"],
        "t0_bjd_tdb": payload["t0_bjd_tdb"],
        "n_sectors_all_queried": len(payload["sectors_all_queried"]),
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
        out["spoc_vs_qlp_core_diff_sigma"] = round(abs(d1 - d2) / math.hypot(e1, e2), 2)
    return out


def _extract_transits(files: list[str], allowed_sectors: set[int], flux_col: str, err_col: str | None) -> dict:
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
            if flux_col not in names:
                continue
            seen_sectors.add(sec)
            t = np.asarray(d["TIME"], dtype=float)
            f = np.asarray(d[flux_col], dtype=float)
            q = np.asarray(d["QUALITY"], dtype=int)
            if err_col and err_col in names:
                fe = np.asarray(d[err_col], dtype=float)
            else:
                g0 = np.isfinite(f) & (q == 0)
                mad = 1.4826 * float(np.nanmedian(np.abs(np.diff(f[g0])))) / math.sqrt(2.0)
                fe = np.full_like(f, max(mad, 1e-4))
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
    for prov, sectors, fcol, ecol, label in [
        ("TESS-SPOC", SPOC_TRANSIT_SECTORS, "PDCSAP_FLUX", "PDCSAP_FLUX_ERR", "TESS-SPOC PDCSAP"),
        ("QLP", QLP_TRANSIT_SECTORS, "KSPSAP_FLUX", None, "MIT QLP"),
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
        results["pipelines"][label] = _extract_transits(list(manifest["Local Path"]), sectors, fcol, ecol)
    return results


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify transit signal for toi-7430-b.")
    ap.add_argument("--offline", action="store_true", help="Verify bundled folds.json without MAST download.")
    args = ap.parse_args()
    folds_path = Path(__file__).resolve().parent / "folds.json"
    print(json.dumps(verify_offline_folds(folds_path) if args.offline else verify_live_mast(), indent=2))


if __name__ == "__main__":
    main()
