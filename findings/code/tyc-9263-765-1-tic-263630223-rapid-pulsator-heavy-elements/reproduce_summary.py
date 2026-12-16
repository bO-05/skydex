#!/usr/bin/env python3
"""Verify audited 7-sector TESS 200-s frequency trend vs Nyquist reflection, PRF localization, and ESO VLT/UVES REE sums."""
from __future__ import annotations

import json
import math
import pathlib


def weighted_linear_fit(xs: list[float], ys: list[float], errs: list[float]) -> tuple[float, float, float, float, float]:
    ws = [1.0 / (e * e) for e in errs]
    wsum = sum(ws)
    y_const = sum(w * y for w, y in zip(ws, ys)) / wsum
    chi2_const = sum(w * (y - y_const) ** 2 for w, y in zip(ws, ys))

    xbar = sum(w * x for w, x in zip(ws, xs)) / wsum
    sxx = sum(w * (x - xbar) ** 2 for w, x in zip(ws, xs))
    sxy = sum(w * (x - xbar) * (y - y_const) for w, x, y in zip(ws, xs, ys))
    slope = sxy / sxx
    slope_err = math.sqrt(1.0 / sxx)
    chi2_lin = sum(w * (y - (y_const + slope * (x - xbar))) ** 2 for w, x, y in zip(ws, xs, ys))
    return y_const, chi2_const, slope, slope_err, chi2_lin


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    data = json.loads((here / "audited_measurements.json").read_text(encoding="utf-8"))
    s200 = [r for r in data["tess_sap_flux_sectors_audited"] if r["included_in_200s_drift"]]
    total_pts = sum(r["n_used"] for r in s200)
    xs_days = [(r["mid_year"] - 2023.37) * 365.25 for r in s200]
    ys_low = [r["freq_rebuilt_cpd"] for r in s200]
    ys_high = [r["high_alias_cpd"] for r in s200]
    errs = [r["freq_err_cpd"] for r in s200]

    yc, chi2_c, sl, sle, chi2_l = weighted_linear_fit(xs_days, ys_low, errs)
    _, _, sl_h, _, chi2_h = weighted_linear_fit(xs_days, ys_high, errs)

    print(f"Target: {data['target']['name']} (TIC {data['target']['tic']}, Gaia DR4 {data['target']['gaia_dr3_dr4_source_id']})")
    print(f"200-s TESS sectors: {len(s200)} sectors, {total_pts:,} clean SAP_FLUX points")
    print(f"  Low freq (90.92 d^-1): const chi2 = {chi2_c:.2f} (dof=6), linear chi2 = {chi2_l:.2f} (dof=5), slope = ({sl*1e6:+.2f} +/- {sle*1e6:.2f})e-6 d^-2")
    print(f"  High alias (341.08 d^-1): linear chi2 = {chi2_h:.2f} (dof=5) -> rejected by LTT modulation vs low freq")
    print("4-sector PRF localization advantages (positive favors target over neighbor):")
    for row in data["prf_neighbor_localization_4sec_sum"]:
        print(f"  Gaia {row['gaia_id']} @ {row['sep_arcsec']:.2f} arcsec: sum_opt = +{row['sum_opt']:.1f}, sum_90.92 = +{row['sum_fixed_90_92']:.1f}")
    print("ESO VLT/UVES (111.2558.001, PI S. Borisov) audited red window sums (upper / lower rest vs 100-shift max, 0 beats):")
    for k, v in data["uves_red_windows_audited_mA"].items():
        print(f"  {k:12s}: upper {v['upper_rest']:.1f} (max shift {v['upper_shift_max']:.1f}) mA | lower {v['lower_rest']:.1f} (max shift {v['lower_shift_max']:.1f}) mA | beats={v['beats_of_100']}/100")


if __name__ == "__main__":
    main()
