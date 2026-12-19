#!/usr/bin/env python3
"""Pure-stdlib zero-network verification script for gwosc-o4c-multiday-coherent-bbh-null.
Recomputes background FARs, Poisson null p-values, sensitive volumes V_sens, <VT>, R_sens,
90% CL missed-BBH upper limits R_90,missed = 2.302585 / <VT>, and coherent-vs-incoherent
sensitivity gains directly from the shipped CSV tables and verifies summary.json.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    t1 = summary["track1"]
    t_live_yr = t1["searched_livetime_s"] / 31557600.0
    t_bg_yr = (t1["n_time_slides"] * t1["searched_livetime_s"]) / 31557600.0

    assert abs(t_live_yr - t1["searched_livetime_yr"]) < 1e-5
    assert abs(t_bg_yr - t1["bg_livetime_yr"]) < 1e-3

    # 1. Verify Track 1 blind positive controls and uncataloged null
    with open(HERE / "track1_zero_lag_and_controls.csv", encoding="utf-8") as fh:
        t1_rows = list(csv.DictReader(fh))

    assert t1_rows[0]["label"] == "GW250727_180329"
    assert t1_rows[1]["label"] == "GW250727_200148"
    assert int(t1_rows[0]["bg_ge_coh_34p5yr"]) == 0
    assert int(t1_rows[1]["bg_ge_coh_34p5yr"]) == 0

    uncat = [r for r in t1_rows if r["label"] == "uncataloged"]
    loud = uncat[0]
    loud_far = int(loud["bg_ge_coh_34p5yr"]) / t_bg_yr
    p_null = 1.0 - math.exp(-loud_far * t_live_yr)
    assert abs(loud_far - t1["loudest_uncat_far_yr"]) < 0.01
    assert abs(p_null - t1["loudest_uncat_p_null"]) < 0.002
    assert all(float(r["rho_coh"]) < t1["far1_rho_coh"] for r in uncat)

    # 2. Verify Track 2 whole-O4c GraceDB rescue audit
    with open(HERE / "track2_gracedb_rescue.csv", encoding="utf-8") as fh:
        t2_rows = list(csv.DictReader(fh))
    assert len(t2_rows) == 12
    t2_rec = [r for r in t2_rows if int(r["recovered_bbh"]) == 1]
    assert len(t2_rec) == 7
    assert all(float(r["far_coh_yr"]) > 1.0 and float(r["far_lam_yr"]) > 1.0 for r in t2_rec)

    # 3. Independently recompute V_sens, R_sens, <VT>, R_90,missed from 1,200 real-strain injections
    with open(HERE / "injection_sensitivity_1200.csv", encoding="utf-8") as fh:
        inj_rows = list(csv.DictReader(fh))

    tot_coh = tot_net = 0
    print("=== VERIFICATION: gwosc-o4c-multiday-coherent-bbh-null ===")
    print(f"Track 1 livetime: {t1['searched_livetime_hr']:.2f} h ({t1['searched_livetime_d']:.3f} d) | Background: {t_bg_yr:.2f} yr ({t1['n_time_slides']} slides)")
    print(f"Blind controls: #1 {t1_rows[0]['label']} (rho_coh={t1_rows[0]['rho_coh']}, FAR<{1.0/t_bg_yr:.3f}/yr), #2 {t1_rows[1]['label']} (rho_coh={t1_rows[1]['rho_coh']}, FAR<{1.0/t_bg_yr:.3f}/yr)")
    print(f"Loudest uncataloged: GPS {loud['gps']} rho_coh={loud['rho_coh']} FAR={loud_far:.2f}/yr (p_null={p_null:.3f}) -> 0 missed BBHs at FAR<=1/yr")
    print(f"Track 2 GraceDB rescues: {len(t2_rec)}/12 recovered in BBH bank, 0/12 with FAR<=1/yr (strongest S250828ch FAR_lam=13.9/yr, S250822as FAR_coh=93.0/yr)")
    print("\n1,200 Real-Strain Injection Calibration (FAR <= 1/yr, rho_coh >= 8.743):")
    for r in inj_rows:
        n_inj = int(r["n_inj"])
        n_c = int(r["n_det_coh_far1"])
        n_n = int(r["n_det_net_far1"])
        v_max = float(r["v_tilde_max_gpc3"])
        v_c = v_max * (n_c / n_inj)
        vt_c = v_c * t_live_yr
        r_sens = ((3.0 * v_c / (4.0 * math.pi)) ** (1.0 / 3.0)) * 1000.0
        r90 = 2.302585093 / vt_c
        assert abs(v_c - float(r["v_sens_coh_gpc3"])) < 0.01
        assert abs(r_sens - float(r["r_sens_coh_mpc"])) < 2.0
        assert abs(r90 - float(r["r90_missed_coh_gpc3_yr"])) < 0.2
        tot_coh += n_c
        tot_net += n_n
        print(f"  {r['bin']:9s} (M={float(r['m_tot_src_msun']):5.1f}, q={r['q_lo']}-{r['q_hi']}): det={n_c:2d}/{n_inj} R_sens={r_sens:5.0f} Mpc VT={vt_c:.4f} Gpc3*yr R90<={r90:5.1f} Gpc^-3 yr^-1")

    gain_pct = 100.0 * (tot_coh - tot_net) / float(tot_net)
    print(f"\nCoherent vs incoherent gain across 1,200 injections: {tot_coh} vs {tot_net} detections (+{gain_pct:.2f}% at fixed FAR=1/yr)")
    print("ALL ASSERTIONS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
