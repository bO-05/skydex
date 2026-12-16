#!/usr/bin/env python3
"""
Zero-network offline verifier for the 5 Gaia DR4 extragalactic halo brown-dwarf candidates.

Reads the unmodified ESA Gaia DR4 DataLink EPOCH_ASTROMETRY CSV files and catalog.csv
in this directory, checks multipeak/blended flags, and independently fits:
  1. 5-parameter single-star astrometric null (d_alpha*, d_delta, plx, pmra, pmdec)
  2. 9-parameter single-star + linear Thiele-Innes Keplerian orbit at each candidate's (P, e, T_p)
  3. 11-parameter orbit + odd 3*psi scan-angle LSF skewness test (resolved luminous-binary check)
  4. 4-quarter leave-one-quarter-out temporal jackknife across the 5.5-year Gaia DR4 baseline

Requirements: Python 3.9+ and numpy (no network calls, no external astro libraries).
Usage:
    python3 findings/code/gaia-dr4-extragalactic-halo-bds/verify_offline.py
"""
from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
# Gaia DR4 reference epoch: J2017.5 TCB = JD 2457936.875 (BJD_TCB)
GAIA_DR4_REF_BJD = 2457936.875
# Gaia epoch_astrometry obs_time_tcb is in nanoseconds since JD 2455197.5 (2010-01-01T00:00:00 TCB)
GAIA_OBSTIME_ZERO_BJD = 2455197.5
NS_PER_DAY = 86400.0e9


def parse_pg_array(val: str) -> list[str]:
    s = (val or "").strip()
    if s.startswith("(") and s.endswith(")"):
        s = s[1:-1]
    elif s.startswith("{") and s.endswith("}"):
        s = s[1:-1]
    if not s:
        return []
    return [tok.strip() for tok in s.split(",")]


def load_gaia_dr4_ccds(csv_path: Path) -> dict[str, Any]:
    """Parse raw ESA Gaia DR4 DataLink EPOCH_ASTROMETRY CSV into per-CCD arrays."""
    t_bjd: list[float] = []
    psi_rad: list[float] = []
    pf_al: list[float] = []
    al_mas: list[float] = []
    err_mas: list[float] = []
    n_transits = 0
    n_multipeak = 0
    n_blended = 0

    with csv_path.open("r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            n_transits += 1
            if str(row.get("multipeak", "")).strip().lower() == "true":
                n_multipeak += 1
                continue
            if str(row.get("blended", "")).strip().lower() == "true":
                n_blended += 1
                continue
            times_ns = parse_pg_array(row["obs_time_tcb"])
            bary_ns = float(row["obs_time_bary_corr"]) if row.get("obs_time_bary_corr") not in ("", None, "NaN") else 0.0
            angles_deg = parse_pg_array(row["scan_pos_angle"])
            pos_al = parse_pg_array(row["centroid_pos_al"])
            perr_al = parse_pg_array(row["centroid_pos_error_al"])
            used_al = parse_pg_array(row["used_by_agis_al"])
            if row.get("parallax_factor_al") in ("", None, "NaN"):
                continue
            try:
                pf = float(row["parallax_factor_al"])
            except ValueError:
                continue
            if not math.isfinite(pf):
                continue
            n_ccd = min(len(times_ns), len(angles_deg), len(pos_al), len(perr_al), len(used_al))
            for i in range(n_ccd):
                if used_al[i].lower() != "true":
                    continue
                try:
                    t_ns = float(times_ns[i]) + bary_ns
                    ang = float(angles_deg[i])
                    y = float(pos_al[i])
                    sig = float(perr_al[i])
                except ValueError:
                    continue
                if not (math.isfinite(t_ns) and math.isfinite(ang) and math.isfinite(y) and math.isfinite(sig) and sig > 0):
                    continue
                t_bjd.append(GAIA_OBSTIME_ZERO_BJD + t_ns / NS_PER_DAY)
                psi_rad.append(math.radians(ang))
                pf_al.append(pf)
                al_mas.append(y)
                err_mas.append(sig)

    return {
        "n_transits_total": n_transits,
        "n_multipeak": n_multipeak,
        "n_blended": n_blended,
        "bjd": np.asarray(t_bjd, dtype=float),
        "psi": np.asarray(psi_rad, dtype=float),
        "pf": np.asarray(pf_al, dtype=float),
        "y": np.asarray(al_mas, dtype=float),
        "sig": np.asarray(err_mas, dtype=float),
    }


def solve_kepler_vec(M: np.ndarray, e: float) -> np.ndarray:
    M_w = (M + np.pi) % (2.0 * np.pi) - np.pi
    E = M_w.copy()
    for _ in range(25):
        f = E - e * np.sin(E) - M_w
        fp = 1.0 - e * np.cos(E)
        dE = f / fp
        E -= dE
        if float(np.max(np.abs(dE))) < 1e-12:
            break
    return E


def weighted_ols(X: np.ndarray, y: np.ndarray, sig: np.ndarray) -> tuple[np.ndarray, float, np.ndarray]:
    w = 1.0 / sig
    Xw = X * w[:, None]
    yw = y * w
    beta, *_ = np.linalg.lstsq(Xw, yw, rcond=None)
    resid = y - X @ beta
    chi2 = float(np.sum((resid / sig) ** 2))
    return beta, chi2, resid


def build_design_5p(bjd: np.ndarray, psi: np.ndarray, pf: np.ndarray) -> np.ndarray:
    dt_yr = (bjd - GAIA_DR4_REF_BJD) / 365.25
    sp = np.sin(psi)
    cp = np.cos(psi)
    return np.column_stack([sp, cp, pf, dt_yr * sp, dt_yr * cp])


def build_orbit_cols(bjd: np.ndarray, psi: np.ndarray, P: float, e: float, tp_bjd: float) -> np.ndarray:
    M = 2.0 * np.pi * ((bjd - tp_bjd) / P)
    E = solve_kepler_vec(M, e)
    X_orb = np.cos(E) - e
    Y_orb = math.sqrt(max(1.0 - e * e, 1e-12)) * np.sin(E)
    sp = np.sin(psi)
    cp = np.cos(psi)
    # Along-scan projection of Thiele-Innes (A, B, F, G):
    # d_alpha* = B*X + G*Y, d_delta = A*X + F*Y; AL = d_alpha* sin(psi) + d_delta cos(psi)
    return np.column_stack([X_orb * cp, X_orb * sp, Y_orb * cp, Y_orb * sp])


def thiele_innes_a0(A: float, B: float, F: float, G: float) -> float:
    u = 0.5 * (A * A + B * B + F * F + G * G)
    v = A * G - B * F
    return math.sqrt(max(u + math.sqrt(max(u * u - v * v, 0.0)), 0.0))


def verify_target(row: dict[str, str]) -> dict[str, Any]:
    sid = row["gaia_dr4_source_id"]
    csv_path = HERE / f"gaia_dr4_{sid}_epoch_astrometry.csv"
    d = load_gaia_dr4_ccds(csv_path)
    bjd, psi, pf, y, sig = d["bjd"], d["psi"], d["pf"], d["y"], d["sig"]
    n = len(y)

    P = float(row["period_d"])
    e = float(row["eccentricity"])
    tp = float(row["next_periastron_bjd"])

    X5 = build_design_5p(bjd, psi, pf)
    _, chi2_5, _ = weighted_ols(X5, y, sig)

    # Scan-angle harmonic null only (5p + 2psi + 3psi)
    H_scan = np.column_stack([np.cos(2 * psi), np.sin(2 * psi), np.cos(3 * psi), np.sin(3 * psi)])
    _, chi2_scan, _ = weighted_ols(np.hstack([X5, H_scan]), y, sig)

    # 9-parameter Keplerian orbit (5p + Thiele-Innes A, B, F, G)
    X_orb = build_orbit_cols(bjd, psi, P, e, tp)
    X9 = np.hstack([X5, X_orb])
    beta9, chi2_9, resid9 = weighted_ols(X9, y, sig)
    A, B, F, G = beta9[5], beta9[6], beta9[7], beta9[8]
    a0_mas = thiele_innes_a0(A, B, F, G)
    dchi2_orb = chi2_5 - chi2_9
    dchi2_vs_scan = chi2_scan - chi2_9
    red_chi2 = chi2_9 / max(n - 9, 1)
    rms_mas = float(np.sqrt(np.mean(resid9 ** 2)))

    # Post-orbit 3*psi LSF skewness test (adds cos(3*psi), sin(3*psi) to 9p orbit)
    H3 = np.column_stack([np.cos(3 * psi), np.sin(3 * psi)])
    beta11, chi2_11, _ = weighted_ols(np.hstack([X9, H3]), y, sig)
    dchi2_3psi = chi2_9 - chi2_11
    amp_3psi = float(math.hypot(beta11[9], beta11[10]))

    # 4-quarter leave-one-quarter-out temporal jackknife
    t_edges = np.linspace(float(bjd.min()), float(bjd.max()) + 1e-6, 5)
    jk_dchi2: list[float] = []
    for q in range(4):
        keep = ~((bjd >= t_edges[q]) & (bjd < t_edges[q + 1]))
        _, c5_q, _ = weighted_ols(X5[keep], y[keep], sig[keep])
        _, c9_q, _ = weighted_ols(X9[keep], y[keep], sig[keep])
        jk_dchi2.append(round(c5_q - c9_q, 1))

    return {
        "sid": sid,
        "name": row["designation"],
        "n_transits": d["n_transits_total"],
        "n_ccds": n,
        "multipeak": d["n_multipeak"],
        "blended": d["n_blended"],
        "P_d": P,
        "a0_mas": round(a0_mas, 3),
        "dchi2_orb": round(dchi2_orb, 1),
        "dchi2_vs_scan": round(dchi2_vs_scan, 1),
        "red_chi2": round(red_chi2, 3),
        "rms_mas": round(rms_mas, 3),
        "dchi2_3psi": round(dchi2_3psi, 2),
        "amp_3psi_mas": round(amp_3psi, 4),
        "jk_min_dchi2": min(jk_dchi2),
        "jk_all_gt_25": all(v > 25.0 for v in jk_dchi2),
    }


def main() -> None:
    cat_path = HERE / "catalog.csv"
    with cat_path.open("r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    print("=" * 108)
    print("OFFLINE RAW-CCD VERIFICATION: 5 GAIA DR4 EXTRAGALACTIC HALO BROWN-DWARF CANDIDATES (AI-ASSISTED / UNREVIEWED)")
    print("=" * 108)
    hdr = f"{'Gaia DR4 ID':<20} {'CCDs':>4} {'MP/Bl':>5} {'P [d]':>7} {'a0[mas]':>7} {'dChi2':>8} {'vsScan':>8} {'rChi2':>6} {'3psi dC2':>8} {'3psi[mas]':>9} {'JK min':>8}"
    print(hdr)
    print("-" * 108)
    all_ok = True
    for row in rows:
        res = verify_target(row)
        mp_bl = f"{res['multipeak']}/{res['blended']}"
        print(
            f"{res['sid']:<20} {res['n_ccds']:>4d} {mp_bl:>5} {res['P_d']:>7.2f} "
            f"{res['a0_mas']:>7.3f} {res['dchi2_orb']:>8.1f} {res['dchi2_vs_scan']:>8.1f} "
            f"{res['red_chi2']:>6.3f} {res['dchi2_3psi']:>8.2f} {res['amp_3psi_mas']:>9.4f} {res['jk_min_dchi2']:>8.1f}"
        )
        if res["multipeak"] != 0 or res["blended"] != 0 or res["dchi2_orb"] < 50.0 or not res["jk_all_gt_25"] or res["dchi2_3psi"] > 10.0:
            all_ok = False
    print("-" * 108)
    print("STATUS:", "ALL 5/5 PASSED OFFLINE RAW-CCD, 3-PSI LSF, & 4-QUARTER JACKKNIFE CHECKS" if all_ok else "CHECK WARNINGS")
    if not all_ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
