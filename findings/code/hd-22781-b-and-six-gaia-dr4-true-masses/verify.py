#!/usr/bin/env python3
"""Self-contained offline verification for:
'HD 22781 b + 6: First-Time 3D Orbits and True Masses of Seven Nearby RV Exoplanets
Missed by Gaia DR4 NSS'

Uses ONLY the Python 3 standard library (no downloads, no numpy/scipy required).
Run from the repository root:
    python3 -I findings/code/hd-22781-b-and-six-gaia-dr4-true-masses/verify.py
"""
from __future__ import annotations

import csv
import math
import pathlib
import sys
import time

CODE_DIR = pathlib.Path(__file__).resolve().parent
CATALOG_CSV = CODE_DIR / "catalog.csv"
TRANSITS_CSV = CODE_DIR / "transit_astrometry.csv"
RVS_CSV = CODE_DIR / "hd22781_gaia_dr4_rvs.csv"

G_AU3_MSUN_DAY2 = 2.959122082855911e-4
MJUP_MSUN = 0.0009547919384243268


def solve_linear(a_in: list[list[float]], b_in: list[float]) -> list[float]:
    n = len(b_in)
    a = [row[:] + [b_in[i]] for i, row in enumerate(a_in)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(a[r][col]))
        a[col], a[piv] = a[piv], a[col]
        diag = a[col][col]
        if abs(diag) < 1e-18:
            raise ValueError("Singular normal matrix")
        inv_d = 1.0 / diag
        for j in range(col, n + 1):
            a[col][j] *= inv_d
        for r in range(n):
            if r == col:
                continue
            f = a[r][col]
            if f != 0.0:
                for j in range(col, n + 1):
                    a[r][j] -= f * a[col][j]
    return [a[i][n] for i in range(n)]


def solve_kepler(m_rad: float, ecc: float) -> float:
    m_wrap = (m_rad + math.pi) % (2.0 * math.pi) - math.pi
    if ecc < 1e-12:
        return m_wrap
    e_an = m_wrap + ecc * math.sin(m_wrap) + 0.5 * ecc * ecc * math.sin(2.0 * m_wrap)
    for _ in range(25):
        de = (e_an - ecc * math.sin(e_an) - m_wrap) / (1.0 - ecc * math.cos(e_an))
        e_an -= de
        if abs(de) < 1e-13:
            break
    return e_an


def campbell_to_ti(a0: float, inc_rad: float, w_rad: float, om_rad: float) -> tuple[float, float, float, float]:
    ci = math.cos(inc_rad)
    cw, sw = math.cos(w_rad), math.sin(w_rad)
    co, so = math.cos(om_rad), math.sin(om_rad)
    return (
        a0 * (cw * co - sw * so * ci),
        a0 * (cw * so + sw * co * ci),
        a0 * (-sw * co - cw * so * ci),
        a0 * (-sw * so + cw * co * ci),
    )


def ti_to_campbell(A: float, B: float, F: float, G: float) -> tuple[float, float, float, float]:
    u = 0.5 * (A * A + B * B + F * F + G * G)
    v = A * G - B * F
    disc = max(0.0, u * u - v * v)
    a0 = math.sqrt(max(0.0, u + math.sqrt(disc)))
    if a0 < 1e-15:
        return 0.0, 90.0, 0.0, 0.0
    cos_i = max(-1.0, min(1.0, v / (a0 * a0)))
    inc_deg = math.degrees(math.acos(cos_i))
    wp = math.atan2(B - F, A + G)
    wm = math.atan2(-B - F, A - G)
    w_deg = math.degrees(0.5 * (wp + wm)) % 360.0
    om_deg = math.degrees(0.5 * (wp - wm)) % 360.0
    return a0, inc_deg, w_deg, om_deg


def profile_logl(cols: list[list[float]], y: list[float], e: list[float], sig: float) -> tuple[float, list[float], list[float]]:
    m = len(cols)
    n = len(y)
    s2 = sig * sig
    w = [1.0 / (ek * ek + s2) for ek in e]
    xtx = [[0.0] * m for _ in range(m)]
    xty = [0.0] * m
    for i in range(m):
        ci = cols[i]
        xty[i] = sum(ci[k] * w[k] * y[k] for k in range(n))
        for j in range(i, m):
            cj = cols[j]
            val = sum(ci[k] * w[k] * cj[k] for k in range(n))
            xtx[i][j] = val
            xtx[j][i] = val
    beta = solve_linear(xtx, xty)
    chi2 = 0.0
    logdet = 0.0
    two_pi = 2.0 * math.pi
    res = []
    for k in range(n):
        pred = sum(beta[i] * cols[i][k] for i in range(m))
        rk = y[k] - pred
        res.append(rk)
        vk = e[k] * e[k] + s2
        chi2 += (rk * rk) / vk
        logdet += math.log(two_pi * vk)
    return -0.5 * (logdet + chi2), beta, res


def fit_linear_mle(cols: list[list[float]], y: list[float], e: list[float]) -> tuple[float, float, list[float], list[float]]:
    gr = 0.5 * (math.sqrt(5.0) - 1.0)
    lo, hi = -9.0, 3.0
    c = hi - gr * (hi - lo)
    d = lo + gr * (hi - lo)
    fc = profile_logl(cols, y, e, math.exp(c))[0]
    fd = profile_logl(cols, y, e, math.exp(d))[0]
    for _ in range(45):
        if fc > fd:
            hi, d, fd = d, c, fc
            c = hi - gr * (hi - lo)
            fc = profile_logl(cols, y, e, math.exp(c))[0]
        else:
            lo, c, fc = c, d, fd
            d = lo + gr * (hi - lo)
            fd = profile_logl(cols, y, e, math.exp(d))[0]
    sig_opt = math.exp(0.5 * (lo + hi))
    ll1, b1, r1 = profile_logl(cols, y, e, sig_opt)
    ll0, b0, r0 = profile_logl(cols, y, e, 1e-6)
    if ll0 >= ll1:
        return ll0, 0.0, b0, r0
    return ll1, sig_opt, b1, r1


def solve_true_mass_mjup(a0_mas: float, P_d: float, plx_mas: float, m1: float) -> float:
    a0_au = a0_mas / plx_mas
    rhs = a0_au * ((4.0 * math.pi * math.pi) / (G_AU3_MSUN_DAY2 * P_d * P_d)) ** (1.0 / 3.0)
    m2 = rhs * (m1 ** (2.0 / 3.0))
    for _ in range(25):
        m2 = rhs * ((m1 + m2) ** (2.0 / 3.0))
    return m2 / MJUP_MSUN


def ang_diff_mod180(a: float, b: float) -> float:
    d = (a - b) % 180.0
    return min(d, 180.0 - d)


def verify_target(cat_row: dict, transits: list[dict]) -> bool:
    name = cat_row["pl_name"]
    P = float(cat_row["P_d"])
    e = float(cat_row["e"])
    Tp = float(cat_row["Tp_jd"])
    w_rv = float(cat_row["omega_rv_deg"])
    amin = float(cat_row["alpha_min_mas"])
    plx = float(cat_row["parallax_mas"])
    m1 = float(cat_row["m_star_msun"])
    inc_cat = float(cat_row["inc_deg"])
    om_cat = float(cat_row["Omega_deg"])

    n = len(transits)
    assert n == int(cat_row["n_transits"]), f"{name}: transit count mismatch"
    bjd = [float(r["bjd_tcb"]) for r in transits]
    dt = [float(r["dt_yr"]) for r in transits]
    psi = [float(r["psi_rad"]) for r in transits]
    sp = [float(r["sin_psi"]) for r in transits]
    cp = [float(r["cos_psi"]) for r in transits]
    pf = [float(r["plx_factor_al"]) for r in transits]
    y = [float(r["pos_al_mas"]) for r in transits]
    err = [float(r["err_al_mas"]) for r in transits]

    X5 = [sp, cp, pf, [d * s for d, s in zip(dt, sp)], [d * c for d, c in zip(dt, cp)]]
    X7 = X5 + [[0.5 * d * d * s for d, s in zip(dt, sp)], [0.5 * d * d * c for d, c in zip(dt, cp)]]
    Xscan = X5 + [[math.cos(2 * p) for p in psi], [math.sin(2 * p) for p in psi],
                  [math.cos(3 * p) for p in psi], [math.sin(3 * p) for p in psi]]

    ll5, _, _, res5 = fit_linear_mle(X5, y, err)
    ll7, _, _, _ = fit_linear_mle(X7, y, err)
    lls, _, _, _ = fit_linear_mle(Xscan, y, err)
    bic5 = 6 * math.log(n) - 2.0 * ll5
    bic7 = 8 * math.log(n) - 2.0 * ll7
    bics = 10 * math.log(n) - 2.0 * lls

    # Orbital X, Y
    rt = math.sqrt(max(1e-12, 1.0 - e * e))
    Xo, Yo = [], []
    for t in bjd:
        E = solve_kepler(2.0 * math.pi * (t - Tp) / P, e)
        Xo.append(math.cos(E) - e)
        Yo.append(rt * math.sin(E))

    # 1. Unconstrained 4-TI fit
    Xti = X5 + [[x * c for x, c in zip(Xo, cp)], [x * s for x, s in zip(Xo, sp)],
                [yk * c for yk, c in zip(Yo, cp)], [yk * s for yk, s in zip(Yo, sp)]]
    llti, _, bti, _ = fit_linear_mle(Xti, y, err)
    bicti = 10 * math.log(n) - 2.0 * llti
    a0_4ti, inc_4ti, w_4ti, _ = ti_to_campbell(bti[5], bti[6], bti[7], bti[8])
    dBIC_5p_4ti = bic5 - bicti
    dw = ang_diff_mod180(w_4ti, w_rv)

    # 2. Evaluate RV-coupled 2-param model at catalog (inc, Omega)
    inc_rad = math.radians(inc_cat)
    om_rad = math.radians(om_cat)
    a0_2p = amin / math.sin(inc_rad)
    A, B, F, G = campbell_to_ti(a0_2p, inc_rad, math.radians(w_rv), om_rad)
    y_sub = [y[k] - ((B * Xo[k] + G * Yo[k]) * sp[k] + (A * Xo[k] + F * Yo[k]) * cp[k]) for k in range(n)]
    ll2p, _, _, res2p = fit_linear_mle(X5, y_sub, err)
    bic2p = 8 * math.log(n) - 2.0 * ll2p
    dBIC_5p_2p = bic5 - bic2p
    dBIC_7p_2p = bic7 - bic2p
    dBIC_scan_2p = bics - bic2p
    m2 = solve_true_mass_mjup(a0_2p, P, plx, m1)
    rms5 = math.sqrt(sum(r * r for r in res5) / n)
    rms2 = math.sqrt(sum(r * r for r in res2p) / n)

    ok = (
        abs(dBIC_5p_2p - float(cat_row["dBIC_5p_2p"])) < 0.35
        and abs(dBIC_7p_2p - float(cat_row["dBIC_7p_2p"])) < 0.35
        and abs(dBIC_5p_4ti - float(cat_row["dBIC_5p_4ti"])) < 0.35
        and abs(m2 - float(cat_row["m2_mjup"])) < 0.08
    )
    status = "PASS" if ok else "DIFF"
    print(
        f"  [{status}] {name:12s} N={n:3d} | dBIC_5p={dBIC_5p_2p:6.2f} (cat {float(cat_row['dBIC_5p_2p']):6.2f}) "
        f"| dBIC_7p={dBIC_7p_2p:6.2f} | scan={dBIC_scan_2p:6.2f} | 4TI={dBIC_5p_4ti:6.2f} "
        f"| dw={dw:5.2f} deg | M2={m2:5.2f} Mj | RMS {rms5:.4f}->{rms2:.4f} mas"
    )
    return ok


def verify_hd22781_rvs() -> bool:
    with open(RVS_CSV) as f:
        rows = list(csv.DictReader(f))
    P, e, Tp, w_rad, K_kms = 528.07, 0.8191, 2454881.4, math.radians(315.92), 0.7264
    s1, s2 = math.sqrt(1.0 + e), math.sqrt(1.0 - e)
    ecw = e * math.cos(w_rad)
    v_obs, v_err, v_pred = [], [], []
    for r in rows:
        t = float(r["bjd_tcb"])
        E = solve_kepler(2.0 * math.pi * (t - Tp) / P, e)
        nu = 2.0 * math.atan2(s1 * math.sin(0.5 * E), s2 * math.cos(0.5 * E))
        v_pred.append(K_kms * (math.cos(nu + w_rad) + ecw))
        v_obs.append(float(r["radial_velocity"]))
        v_err.append(float(r["radial_velocity_error"]))
    w = [1.0 / (s * s) for s in v_err]
    wsum = sum(w)
    g_null = sum(wk * vk for wk, vk in zip(w, v_obs)) / wsum
    chi2_null = sum(wk * (vk - g_null) ** 2 for wk, vk in zip(w, v_obs))
    g_pred = sum(wk * (vk - vp) for wk, vk, vp in zip(w, v_obs, v_pred)) / wsum
    chi2_pred = sum(wk * (vk - g_pred - vp) ** 2 for wk, vk, vp in zip(w, v_obs, v_pred))
    g_opp = sum(wk * (vk + vp) for wk, vk, vp in zip(w, v_obs, v_pred)) / wsum
    chi2_opp = sum(wk * (vk - g_opp + vp) ** 2 for wk, vk, vp in zip(w, v_obs, v_pred))
    dchi2_null = chi2_null - chi2_pred
    dchi2_node = chi2_opp - chi2_pred
    sig_null = math.sqrt(max(0.0, dchi2_null))
    sig_node = math.sqrt(max(0.0, dchi2_node))
    ok = (len(rows) == 13 and abs(dchi2_null - 40.64) < 0.2 and abs(dchi2_node - 121.62) < 0.2)
    print(
        f"\n  [{'PASS' if ok else 'DIFF'}] HD 22781 Gaia DR4 RVS (N={len(rows)}): "
        f"chi2_null={chi2_null:.2f} -> chi2_orbit={chi2_pred:.2f} (dchi2=+{dchi2_null:.2f}, {sig_null:.1f} sigma) | "
        f"chi2_opp_node={chi2_opp:.2f} (dchi2=+{dchi2_node:.2f}, {sig_node:.1f} sigma node lock)"
    )
    return ok


def main() -> int:
    t0 = time.time()
    with open(CATALOG_CSV) as f:
        catalog = list(csv.DictReader(f))
    by_pl: dict[str, list[dict]] = {}
    with open(TRANSITS_CSV) as f:
        for r in csv.DictReader(f):
            by_pl.setdefault(r["pl_name"], []).append(r)

    print(f"Verifying {len(catalog)} novel Gaia DR4 RV exoplanet orbits offline (stdlib only):")
    all_ok = True
    for row in catalog:
        ok = verify_target(row, by_pl[row["pl_name"]])
        all_ok = all_ok and ok

    all_ok = verify_hd22781_rvs() and all_ok
    dt = time.time() - t0
    print(f"\nOffline verification {'PASSED' if all_ok else 'FAILED'} in {dt:.2f} s.")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
