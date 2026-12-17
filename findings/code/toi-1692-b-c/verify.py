#!/usr/bin/env python3
"""Self-contained public-MAST transit verification script for Skydex finding `toi-1692-b-c`.

Downloads public NASA MAST TESS SPOC 120-second light curves for TIC 288636342
(TOI-1692 / TYC 4574-518-1, 29 SPOC 120-s sectors out of 36 total TESS sectors),
applies QUALITY == 0 and a 0.25-day orbit-edge guard, masks sibling transits and
the unvalidated outer candidate TOI-1692.03 (P = 85.93192 d / 171.8645 d),
performs per-transit local-linear out-of-transit detrending, and verifies transit
depths, PDCSAP/SAP agreement, odd/even consistency, and the bundled binned phase
folds in `folds.json` for both TOI-1692 b and TOI-1692 c.

Usage:
    python3 findings/code/toi-1692-b-c/verify.py [--offline]
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

TIC_ID = "288636342"
EDGE_GUARD_D = 0.25

PLANETS = {
    "TOI-1692 b": {
        "toi": "TOI-1692.01",
        "period_d": 17.7287422,
        "t0_bjd": 2459725.014130,
        "t0_btjd": 2459725.014130 - 2457000.0,
        "t14_hr": 6.557,
        "core_hr": 2.5,
        "oot_hr": 4.0,
        "beta": 1.1686,
        "offset_ppm": 0.0,
    },
    "TOI-1692 c": {
        "toi": "TOI-1692.02",
        "period_d": 32.2079012,
        "t0_bjd": 2459814.107133,
        "t0_btjd": 2459814.107133 - 2457000.0,
        "t14_hr": 7.654,
        "core_hr": 3.0,
        "oot_hr": 4.5,
        "beta": 1.1735,
        "offset_ppm": -2200.0,
    },
}

OUTER_03_MASK = {
    "period_d": 85.93192,
    "t0_btjd": 2458929.183898 - 2457000.0,
    "half_win_d": 0.35,
}


def in_ephem_window(t: np.ndarray, t0: float, per: float, half_w: float) -> np.ndarray:
    phase = ((t - t0 + 0.5 * per) % per) - 0.5 * per
    return np.abs(phase) <= half_w


def verify_offline_folds(folds_path: Path) -> dict:
    payload = json.loads(folds_path.read_text(encoding="utf-8"))
    out = {
        "slug": payload["slug"],
        "tic": payload["tic"],
        "n_spoc_120s_sectors": payload["n_spoc_120s_sectors"],
        "series": {},
    }
    for s in payload["series"]:
        pl_name = s["planet"]
        pl = PLANETS[pl_name]
        offset = float(s.get("offset_ppm", 0.0))
        pts = np.asarray(s["points"], dtype=float)
        y_corr = pts[:, 1] - offset
        in_core = np.abs(pts[:, 0]) <= pl["core_hr"]
        oot = np.abs(pts[:, 0]) >= pl["oot_hr"]
        w_in = 1.0 / (pts[in_core, 2] ** 2)
        depth_ppm = -float(np.sum(w_in * y_corr[in_core]) / np.sum(w_in))
        err_ppm = float(math.sqrt(1.0 / np.sum(w_in)))
        oot_mean = float(np.mean(y_corr[oot]))
        out["series"][s["label"]] = {
            "n_bins": int(len(pts)),
            "n_transits": int(s.get("n_transits", 0)),
            "offset_ppm": offset,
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
    results: dict = {"tic": TIC_ID, "n_files": len(manifest), "planets": {}}

    for pl_name, pl in PLANETS.items():
        sib_name = "TOI-1692 c" if pl_name == "TOI-1692 b" else "TOI-1692 b"
        sib = PLANETS[sib_name]
        per = pl["period_d"]
        t0 = pl["t0_btjd"]
        t14_d = pl["t14_hr"] / 24.0
        beta = pl["beta"]
        pl_res = {"toi": pl["toi"], "period_d": per, "t0_bjd": pl["t0_bjd"], "pipelines": {}}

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
                if len(t) < 100:
                    continue
                gaps = np.where(np.diff(t) > 0.5)[0]
                starts = np.concatenate([[0], gaps + 1])
                ends = np.concatenate([gaps, [len(t) - 1]])
                keep = np.zeros(len(t), dtype=bool)
                for s, e in zip(starts, ends):
                    seg = t[s : e + 1]
                    if seg[-1] - seg[0] > 2.0 * EDGE_GUARD_D:
                        keep[s : e + 1] = (seg >= seg[0] + EDGE_GUARD_D) & (seg <= seg[-1] - EDGE_GUARD_D)
                t, f, fe = t[keep], f[keep], fe[keep]
                if len(t) < 50:
                    continue

                mask_other = (
                    in_ephem_window(t, sib["t0_btjd"], sib["period_d"], 0.65 * (sib["t14_hr"] / 24.0))
                    | in_ephem_window(t, OUTER_03_MASK["t0_btjd"], OUTER_03_MASK["period_d"], OUTER_03_MASK["half_win_d"])
                )

                e_min = int(math.floor((t.min() - t0) / per)) - 1
                e_max = int(math.ceil((t.max() - t0) / per)) + 1
                for ep in range(e_min, e_max + 1):
                    tc = t0 + ep * per
                    w = (np.abs(t - tc) <= 0.75) & (~mask_other)
                    if np.sum(w) < 180:
                        continue
                    dt = t[w] - tc
                    fw, few = f[w], fe[w]
                    in_tr = np.abs(dt) <= 0.5 * t14_d
                    oot = np.abs(dt) >= (0.5 * t14_d + 0.03)
                    if np.sum(in_tr) < 80 or np.sum(oot & (dt < 0)) < 50 or np.sum(oot & (dt > 0)) < 50:
                        continue
                    med = float(np.median(fw[oot]))
                    yn, yen = fw / med, few / med
                    coeff = np.polyfit(dt[oot], yn[oot], 1, w=1.0 / yen[oot])
                    trend = np.polyval(coeff, dt)
                    rel_ppm = (yn / trend - 1.0) * 1e6
                    err_ppm = (yen / trend) * 1e6
                    dt_all.append(dt * 24.0)
                    ppm_all.append(rel_ppm)
                    err_all.append(err_ppm)
                    parity_all.append(np.full(len(dt), ep % 2, dtype=int))
                    n_transits += 1

            dt_arr = np.concatenate(dt_all)
            ppm_arr = np.concatenate(ppm_all)
            err_arr = np.concatenate(err_all)
            par_arr = np.concatenate(parity_all)

            core = np.abs(dt_arr) <= pl["core_hr"]
            w = 1.0 / (err_arr[core] ** 2)
            depth = -float(np.sum(w * ppm_arr[core]) / np.sum(w))
            err_w = float(math.sqrt(1.0 / np.sum(w)))
            err_b = err_w * beta

            odd_m = core & (par_arr == 1)
            even_m = core & (par_arr == 0)
            w_o, w_e = 1.0 / (err_arr[odd_m] ** 2), 1.0 / (err_arr[even_m] ** 2)
            d_odd = -float(np.sum(w_o * ppm_arr[odd_m]) / np.sum(w_o))
            d_even = -float(np.sum(w_e * ppm_arr[even_m]) / np.sum(w_e))
            e_odd = float(math.sqrt(1.0 / np.sum(w_o))) * beta
            e_even = float(math.sqrt(1.0 / np.sum(w_e))) * beta
            oe_sig = abs(d_odd - d_even) / math.hypot(e_odd, e_even)

            pl_res["pipelines"][label] = {
                "n_clean_transits": n_transits,
                "core_depth_ppm": round(depth, 2),
                "err_white_ppm": round(err_w, 2),
                "err_red_noise_ppm": round(err_b, 2),
                "snr_white": round(depth / err_w, 2),
                "snr_red_noise": round(depth / err_b, 2),
                "odd_depth_ppm": round(d_odd, 2),
                "even_depth_ppm": round(d_even, 2),
                "odd_even_diff_sigma": round(oe_sig, 2),
            }
        results["planets"][pl_name] = pl_res
    return results


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify TOI-1692 b & c transit photometry.")
    ap.add_argument(
        "--offline",
        action="store_true",
        help="Verify bundled folds.json without downloading from MAST.",
    )
    args = ap.parse_args()
    folds_path = Path(__file__).resolve().parent / "folds.json"
    if args.offline:
        print(json.dumps(verify_offline_folds(folds_path), indent=2))
    else:
        print(
            json.dumps(
                {
                    "offline_folds": verify_offline_folds(folds_path),
                    "live_mast": verify_live_mast(),
                },
                indent=2,
            )
        )


if __name__ == "__main__":
    main()
