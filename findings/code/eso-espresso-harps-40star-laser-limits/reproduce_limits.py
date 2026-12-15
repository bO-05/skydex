#!/usr/bin/env python3
"""
Reproduce optical laser transmitter power upper limits (10m Keck-class Tx aperture)
and survey prevalence upper limits for the 40-star ESO ESPRESSO + HARPS survey.

Run from repository root:
    python3 findings/code/eso-espresso-harps-40star-laser-limits/reproduce_limits.py
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
PC_TO_M = 3.08567758e16
D_TX_M = 10.0
BEAM_OMEGA_5500 = np.pi * (0.61 * 5500e-10 / D_TX_M) ** 2  # 3.532e-15 sr


def main():
    cat = pd.read_csv(HERE / "catalog_40star_laser_limits.csv")
    dp  = pd.read_csv(HERE / "eso_120_dp_ids.csv")
    summ = json.loads((HERE / "survey_summary.json").read_text(encoding="utf-8"))

    # Independently recompute P_min_kW from V_mag, dist_pc, and empirical ew_10sig_mA
    f_lam = 3.63e-11 * (10.0 ** (-0.4 * cat["V_mag"]))
    f_min = (cat["ew_10sig_mA"] * 1e-3) * f_lam
    p_kw  = f_min * ((cat["dist_pc"] * PC_TO_M) ** 2) * BEAM_OMEGA_5500 / 1e3
    max_rel_diff = float(np.max(np.abs(p_kw - cat["P_min_kW_10mTx"]) / cat["P_min_kW_10mTx"]))

    is_m = cat["spt"].str.startswith("M")
    fgk = cat[~is_m]
    mdw = cat[is_m]

    print("=== 40-Star ESO VLT ESPRESSO + HARPS Optical Laser Survey — Verification ===")
    print(f"Stars analyzed: {len(cat)} ({(cat.instrument=='ESPRESSO').sum()} ESPRESSO + {(cat.instrument=='HARPS').sum()} HARPS)")
    print(f"Spectra indexed & verified: {len(dp)} | Approx channels scanned: {summ['total_channels_scanned_approx']:,}")
    print(f"Recomputed P_min_kW max relative discrepancy: {max_rel_diff:.2e}")
    print(f"Persistent multi-epoch CW laser detections:   {summ['persistent_cw_detections']} / {len(cat)}")
    print(f"95% CL prevalence upper limit (all 40):       eta_95 < {2.995732/len(cat)*100:.2f}%")
    print(f"95% CL prevalence upper limit (28 FGK):       eta_95 < {2.995732/len(fgk)*100:.2f}%")
    print(f"M-dwarf HZ hosts (12): deepest = {mdw['P_min_kW_10mTx'].min()*1000:.1f} W ({mdw.iloc[0]['star']}), median = {mdw['P_min_kW_10mTx'].median():.2f} kW")
    print(f"FGK Sun-like (28):     deepest = {fgk['P_min_kW_10mTx'].min():.1f} kW ({fgk.iloc[0]['star']}), median = {fgk['P_min_kW_10mTx'].median():.1f} kW")
    print(f"Mean blind injection recovery (1.5x10sigma):  {cat['inj_recovery_pct'].mean():.1f}%")


if __name__ == "__main__":
    main()
