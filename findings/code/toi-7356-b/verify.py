#!/usr/bin/env python3
"""Independent transit photometry verifier for TOI-7356 b (TIC 402992891).

Default mode downloads public MAST TESS SPOC (Sector 56, 120-s) and TESS-SPOC
(Sector 83, 200-s) light curves and recomputes the local-quadratic phase-folded
depth, red-noise-scaled S/N, and odd/even parity after masking the separate
8.005858 d out-of-transit signal. Pass --offline to verify the bundled
folds.json without network access.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

TIC_ID = 402992891
PERIOD_D = 17.3984012
T0_BJD = 2460356.557373
T0_BTJD = T0_BJD - 2457000.0
T14_D = 3.7704 / 24.0
CORE_HALF_HR = 1.60
EDGE_GUARD_D = 0.25
BETA_RED_NOISE = 1.5683

OTHER_P_D = 8.005858
OTHER_T0_BTJD = 2825.64404
OTHER_HALF_DUR_D = 0.125


def verify_offline_folds(folds_path: Path) -> dict[str, Any]:
    data = json.loads(folds_path.read_text(encoding="utf-8"))
    out: dict[str, Any] = {
        "mode": "offline",
        "target": data["target"],
        "tic": data["tic"],
        "period_d": data["ephemeris"]["period_d"],
        "t0_bjd_tdb": data["ephemeris"]["t0_bjd_tdb"],
        "series_summary": {},
    }
    for s in data["series"]:
        label = s["label"]
        pts = s["points"]
        in_pts = [p for p in pts if abs(p[0]) <= CORE_HALF_HR]
        oot_pts = [p for p in pts if abs(p[0]) >= 2.2]
        w_in = [1.0 / (p[2] ** 2) for p in in_pts]
        w_oot = [1.0 / (p[2] ** 2) for p in oot_pts]
        mean_in = sum(w * p[1] for w, p in zip(w_in, in_pts)) / sum(w_in)
        mean_oot = sum(w * p[1] for w, p in zip(w_oot, oot_pts)) / sum(w_oot)
        err_in = math.sqrt(1.0 / sum(w_in))
        err_oot = math.sqrt(1.0 / sum(w_oot))
        depth = mean_oot - mean_in
        err_w = math.hypot(err_in, err_oot)
        err_b = err_w * BETA_RED_NOISE
        out["series_summary"][label] = {
            "n_bins_total": len(pts),
            "n_bins_core": len(in_pts),
            "n_bins_oot": len(oot_pts),
            "oot_baseline_ppm": round(mean_oot, 1),
            "core_depth_ppm": round(depth, 1),
            "err_white_ppm": round(err_w, 1),
            "err_red_noise_ppm": round(err_b, 1),
            "snr_white": round(depth / err_w, 2),
            "snr_red_noise": round(depth / err_b, 2),
        }
    return out


def verify_live_mast() -> dict[str, Any]:
    import numpy as np
    from astropy.io import fits
    from astroquery.mast import Observations

    obs = Observations.query_criteria(
        objectname=f"TIC {TIC_ID}",
        obs_collection=["TESS", "HLSP"],
        provenance_name=["SPOC", "TESS-SPOC"],
    )
    prods = Observations.get_product_list(obs)
    lc_mask = [
        str(fn).endswith("_lc.fits")
        and ("s0056" in str(fn) or "s0083" in str(fn))
        for fn in prods["productFilename"]
    ]
    selected = prods[np.array(lc_mask, dtype=bool)]
    if len(selected) == 0:
        return {"tic": TIC_ID, "error": "No public SPOC/TESS-SPOC light curves found"}

    manifest = Observations.download_products(selected, mrp_only=False)
    results: dict[str, Any] = {
        "mode": "live_mast",
        "tic": TIC_ID,
        "period_d": PERIOD_D,
        "t0_bjd_tdb": T0_BJD,
        "pipelines": {},
    }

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
            for s, e in zip(starts, ends):
                seg = t[s : e + 1]
                if seg[-1] - seg[0] > 2.0 * EDGE_GUARD_D:
                    keep[s : e + 1] = (seg >= seg[0] + EDGE_GUARD_D) & (
                        seg <= seg[-1] - EDGE_GUARD_D
                    )
            t, f, fe = t[keep], f[keep], fe[keep]

            phase_other = ((t - OTHER_T0_BTJD + 0.5 * OTHER_P_D) % OTHER_P_D) - 0.5 * OTHER_P_D
            other_mask = np.abs(phase_other) <= OTHER_HALF_DUR_D

            e_min = int(math.floor((t.min() - T0_BTJD) / PERIOD_D)) - 1
            e_max = int(math.ceil((t.max() - T0_BTJD) / PERIOD_D)) + 1
            for ep in range(e_min, e_max + 1):
                tc = T0_BTJD + ep * PERIOD_D
                w = np.abs(t - tc) <= 0.50
                if np.sum(w) < 80:
                    continue
                dt = t[w] - tc
                fw, few, om = f[w], fe[w], other_mask[w]
                in_tr = np.abs(dt) <= 0.5 * T14_D
                oot = (np.abs(dt) >= (0.5 * T14_D + 0.02)) & (~om)
                if (
                    np.sum(in_tr) < 40
                    or np.sum(oot & (dt < 0)) < 25
                    or np.sum(oot & (dt > 0)) < 25
                ):
                    continue
                med = np.median(fw[oot])
                yn, yen = fw / med, few / med
                coeff = np.polyfit(dt[oot], yn[oot], 2, w=1.0 / yen[oot])
                trend = np.polyval(coeff, dt)
                rel_ppm = (yn / trend - 1.0) * 1e6
                err_ppm = (yen / trend) * 1e6
                keep_w = (~om) | in_tr
                dt_all.append(dt[keep_w] * 24.0)
                ppm_all.append(rel_ppm[keep_w])
                err_all.append(err_ppm[keep_w])
                parity_all.append(np.full(int(np.sum(keep_w)), abs(ep) % 2, dtype=int))
                n_transits += 1

        dt_arr = np.concatenate(dt_all)
        ppm_arr = np.concatenate(ppm_all)
        err_arr = np.concatenate(err_all)
        par_arr = np.concatenate(parity_all)

        core = np.abs(dt_arr) <= CORE_HALF_HR
        w = 1.0 / (err_arr[core] ** 2)
        depth = -float(np.sum(w * ppm_arr[core]) / np.sum(w))
        err_w = float(math.sqrt(1.0 / np.sum(w)))
        err_b = err_w * BETA_RED_NOISE

        odd_m = core & (par_arr == 1)
        even_m = core & (par_arr == 0)
        wo, we = 1.0 / (err_arr[odd_m] ** 2), 1.0 / (err_arr[even_m] ** 2)
        d_odd = -float(np.sum(wo * ppm_arr[odd_m]) / np.sum(wo))
        d_even = -float(np.sum(we * ppm_arr[even_m]) / np.sum(we))
        e_odd = float(math.sqrt(1.0 / np.sum(wo))) * BETA_RED_NOISE
        e_even = float(math.sqrt(1.0 / np.sum(we))) * BETA_RED_NOISE
        oe_sig = abs(d_odd - d_even) / math.hypot(e_odd, e_even)

        results["pipelines"][label] = {
            "n_clean_transits": n_transits,
            "core_depth_ppm": round(depth, 1),
            "err_white_ppm": round(err_w, 1),
            "err_red_noise_ppm": round(err_b, 1),
            "snr_white": round(depth / err_w, 2),
            "snr_red_noise": round(depth / err_b, 2),
            "odd_depth_ppm": round(d_odd, 1),
            "even_depth_ppm": round(d_even, 1),
            "odd_even_diff_sigma_red": round(oe_sig, 2),
        }
    return results


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify TOI-7356 b transit photometry.")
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
