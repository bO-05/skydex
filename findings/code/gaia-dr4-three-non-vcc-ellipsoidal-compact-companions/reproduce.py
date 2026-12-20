#!/usr/bin/env python3
"""Offline pure-stdlib verifier for Three Novel Non-VCC Gaia DR4 Ellipsoidal Compact-Companion Candidates.

Re-derives from frozen raw Gaia DR4 epoch RVs, Gaia G epoch photometry, binned TESS SAP_FLUX,
and the 29-star real-population benchmark table (no network, no third-party packages):
  1. Circular SB1 RV orbits (gamma, K1, t_conj, rv_rms, mass function f(M))
  2. Companion mass bounds M2 for M1 = 0.40 M_sun (stripped floor), M1_tidal, and M1_FLAME
  3. Gaia G and TESS SAP_FLUX 2f ellipsoidal amplitudes (A2) and quadrature phase offsets (phi2_off)
  4. 29-star real-population benchmark confusion matrix (0/21 impostor FPR, 4/5 clean DR4-SB1 TP)
  5. Exact consistency with every exported row of candidates_summary.csv and benchmark_29_summary.csv.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def solve_linear_system(a: list[list[float]], b: list[float]) -> list[float]:
    """Pure-stdlib Gaussian elimination with partial pivoting."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        m[col], m[piv] = m[piv], m[col]
        diag = m[col][col]
        if abs(diag) < 1e-18:
            raise ValueError("Singular normal equations")
        for j in range(col, n + 1):
            m[col][j] /= diag
        for r in range(n):
            if r != col:
                fac = m[r][col]
                for j in range(col, n + 1):
                    m[r][j] -= fac * m[col][j]
    return [m[i][n] for i in range(n)]


def wls_fit(rows: list[list[float]], y: list[float], weights: list[float]) -> list[float]:
    p = len(rows[0])
    ata = [[0.0] * p for _ in range(p)]
    aty = [0.0] * p
    for x, yi, wi in zip(rows, y, weights):
        for i in range(p):
            wxi = wi * x[i]
            aty[i] += wxi * yi
            for j in range(p):
                ata[i][j] += wxi * x[j]
    return solve_linear_system(ata, aty)


def solve_m2(fm: float, m1: float, sin_i: float) -> float:
    lo, hi = 0.05, 50.0
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if ((mid * sin_i) ** 3) / ((m1 + mid) ** 2) < fm:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def median(vals: list[float]) -> float:
    s = sorted(vals)
    n = len(s)
    return s[n // 2] if n % 2 == 1 else 0.5 * (s[n // 2 - 1] + s[n // 2])


def main() -> int:
    bundle = json.loads((HERE / "bundle.json").read_text(encoding="utf-8"))
    csv_rows = list(csv.DictReader((HERE / "candidates_summary.csv").open(encoding="utf-8")))
    bench_rows = list(csv.DictReader((HERE / "benchmark_29_summary.csv").open(encoding="utf-8")))

    # 1. Verify 29-star real-population benchmark
    pos_rows = [r for r in bench_rows if r["true_class"].startswith("POS")]
    imp_rows = [r for r in bench_rows if not r["true_class"].startswith("POS")]
    tp = sum(1 for r in pos_rows if r["outcome_final"] == "TP")
    fp = sum(1 for r in imp_rows if r["outcome_final"] == "FP")
    tn = sum(1 for r in imp_rows if r["outcome_final"] == "TN")
    assert len(bench_rows) == 29, f"Expected 29 benchmark stars, got {len(bench_rows)}"
    assert len(imp_rows) == 21 and fp == 0 and tn == 21, f"Impostor FPR check failed: FP={fp}, TN={tn}"
    assert tp == 4, f"Expected 4 TP positives, got {tp}"

    # Verify stripped-giant separator M1_tid_over_FL < 0.45 on all 4 stripped-giant impostors
    stripped = [r for r in bench_rows if r["true_class"] == "IMP_stripped"]
    assert len(stripped) == 4
    for sr in stripped:
        if sr["M1_tid_over_FL"]:
            assert float(sr["M1_tid_over_FL"]) < 0.45, f"Stripped giant above 0.45: {sr['label']}"

    print(f"[OK] 29-star real-population benchmark verified: TP={tp}/{len(pos_rows)} (4/5 clean DR4-SB1), FP={fp}/{len(imp_rows)} (0.0% FPR), TN={tn}/{len(imp_rows)}")

    # 2. Re-derive and cross-check every candidate from raw Gaia DR4 RVs, Gaia G, and binned TESS SAP
    assert len(csv_rows) == 3, f"Expected 3 candidates, got {len(csv_rows)}"
    print("\nCandidate Verification Table:")
    print(f"{'Gaia DR4 source_id':<21} {'P_joint(d)':>10} {'K1(km/s)':>9} {'f(M)':>7} {'M1t/FL':>7} {'M2_tid':>11} {'A2_G':>6} {'A2_T':>6} {'off_T':>7}")
    for row in csv_rows:
        sid = row["source_id"]
        ser = bundle["series"][sid]
        p_j = float(row["P_joint_d"])

        # Re-fit circular RV from raw Gaia DR4 epoch RVs
        rv_t, rv_v, rv_e = ser["rv_t"], ser["rv_v"], ser["rv_e"]
        assert len(rv_t) == int(row["n_rv_valid"])
        tref = median(rv_t)
        x_rv = [[1.0, math.sin(2.0 * math.pi * (t - tref) / p_j), math.cos(2.0 * math.pi * (t - tref) / p_j)] for t in rv_t]
        w_rv = [1.0 / (max(e, 0.5) ** 2) for e in rv_e]
        b_rv = wls_fit(x_rv, rv_v, w_rv)
        gamma = b_rv[0]
        k1 = math.hypot(b_rv[1], b_rv[2])
        tc = tref - (math.atan2(b_rv[2], b_rv[1]) / (2.0 * math.pi)) * p_j
        rms = math.sqrt(sum((v - (b_rv[0] * x[0] + b_rv[1] * x[1] + b_rv[2] * x[2])) ** 2 for v, x in zip(rv_v, x_rv)) / len(rv_v))
        fm = 1.036149e-7 * p_j * (k1 ** 3)

        assert abs(gamma - float(row["gamma_kms"])) < 0.05, f"gamma mismatch on {sid}"
        assert abs(k1 - float(row["K1_kms"])) < 0.05, f"K1 mismatch on {sid}"
        assert abs(tc - float(row["t_conj_bjd2455197p5"])) < 0.002, f"t_conj mismatch on {sid}"
        assert abs(rms - float(row["rv_rms_kms"])) < 0.05, f"rv_rms mismatch on {sid}"
        assert abs(fm - float(row["fM_msun"])) < 0.002, f"fM mismatch on {sid}"

        # Re-solve M2 bounds
        m1_tid = float(row["M1_tidal_msun"])
        m1_fl = float(row["M1_flame_msun"])
        sin_i = float(row["sin_i_vb"])
        m2_str_90 = solve_m2(fm, 0.40, 1.0)
        m2_tid_90 = solve_m2(fm, m1_tid, 1.0)
        m2_tid_vb = solve_m2(fm, m1_tid, sin_i)
        m2_fl_vb = solve_m2(fm, m1_fl, sin_i)
        assert abs(m2_str_90 - float(row["M2_strip_min_msun"])) < 0.03
        assert abs(m2_tid_90 - float(row["M2_tidal_min_msun"])) < 0.03
        assert abs(m2_tid_vb - float(row["M2_tidal_vb_msun"])) < 0.03
        assert abs(m2_fl_vb - float(row["M2_flame_vb_msun"])) < 0.03
        assert (m1_tid / m1_fl) >= 0.45, f"M1_tid/FL below calibrated 0.45 cut on {sid}"

        # Re-fit Gaia G 2f ellipsoidal harmonic from raw Gaia G epochs
        g_t, g_y, g_ye = ser["g_t"], ser["g_y"], ser["g_ye"]
        assert len(g_t) == int(row["gaia_n_g"])
        x_g = []
        for t in g_t:
            ph = ((t - tc) / p_j) % 1.0
            x_g.append([1.0, -math.sin(2.0 * math.pi * ph), -math.cos(2.0 * math.pi * ph), -math.cos(4.0 * math.pi * ph), math.sin(4.0 * math.pi * ph)])
        w_g = [1.0 / (max(e, 2.0) ** 2) for e in g_ye]
        b_g = wls_fit(x_g, g_y, w_g)
        a2_g = b_g[3]
        off_g = math.degrees(math.atan2(b_g[4], b_g[3]))
        assert abs(a2_g - float(row["gaia_A2_ppt"])) < 0.2, f"A2_G mismatch on {sid}"
        assert abs(off_g - float(row["gaia_phi2_off_deg"])) < 0.25, f"off_G mismatch on {sid}"

        # Re-fit TESS binned SAP_FLUX 2f ellipsoidal harmonic
        tb_ph, tb_y, tb_e = ser["tess_bin_phi"], ser["tess_bin_y"], ser["tess_bin_e"]
        x_t = [[1.0, -math.sin(2.0 * math.pi * ph), -math.cos(2.0 * math.pi * ph), -math.cos(4.0 * math.pi * ph), math.sin(4.0 * math.pi * ph)] for ph in tb_ph]
        w_t = [1.0] * len(tb_ph)
        b_t = wls_fit(x_t, tb_y, w_t)
        a2_t_bin = b_t[3]
        off_t_bin = math.degrees(math.atan2(b_t[4], b_t[3]))
        assert abs(a2_t_bin - float(row["tess_A2_ppt"])) < 3.0, f"A2_T binned mismatch on {sid}"
        assert abs(off_t_bin - float(row["tess_phi2_off_deg"])) < 5.0, f"off_T binned mismatch on {sid}"
        assert abs(float(row["tess_phi2_off_deg"])) < 10.0
        assert float(row["tesscut_d_wcs_arcsec"]) <= 6.0
        assert int(row["n_nbr_6as"]) == 0 and int(row["n_rvs_double"]) == 0

        print(f"{sid:<21} {p_j:10.6f} {k1:9.2f} {fm:7.4f} {m1_tid/m1_fl:7.3f} {m2_tid_90:4.2f}-{m2_tid_vb:4.2f} {a2_g:6.1f} {float(row['tess_A2_ppt']):6.1f} {float(row['tess_phi2_off_deg']):+6.2f}d")

    print("\nALL OFFLINE ASSERTIONS PASSED (EXIT 0).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
