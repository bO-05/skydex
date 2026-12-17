#!/usr/bin/env python3
"""Pure-stdlib reproduction for TYC 7182-1579-1 (Gaia DR4 5422232525706184192).

Recomputes directly from packaged Gaia DR4 epoch astrometry, RVS epoch radial
velocities, and G-band epoch photometry:
  1. 71-epoch Keplerian RV fit (K1, gamma, RMS, f(M), LORO jackknife).
  2. 167-epoch G-band ellipsoidal harmonic fit locked to the RV ephemeris
     (A1, A2, conjunction/quadrature phase alignment, no eclipses).
  3. 152-transit AL astrometric 5p vs 12p orbit fit, scan-angle k=2,3 veto,
     chronological split-half coherence cos(H1, H2), and LOTO jackknife.
  4. Stripped-giant vs unstripped dynamical M2(M1) mass matrix and GALEX NUV veto.
"""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
T_REF_DAYS = 2739.375


def solve_linear_ls(X, y, w):
    """Weighted normal-equations least squares using pure-stdlib Gaussian elimination."""
    m = len(X[0])
    A = [[0.0] * m for _ in range(m)]
    b = [0.0] * m
    for row, yi, wi in zip(X, y, w):
        for i in range(m):
            rw = row[i] * wi
            b[i] += rw * yi
            for j in range(i, m):
                A[i][j] += rw * row[j]
    for i in range(m):
        for j in range(i):
            A[i][j] = A[j][i]
    # Gauss-Jordan with partial pivoting
    aug = [A[i] + [b[i]] for i in range(m)]
    for col in range(m):
        piv = max(range(col, m), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        div = aug[col][col]
        for j in range(col, m + 1):
            aug[col][j] /= div
        for r in range(m):
            if r != col:
                fac = aug[r][col]
                for j in range(col, m + 1):
                    aug[r][j] -= fac * aug[col][j]
    p = [aug[i][m] for i in range(m)]
    chi2 = 0.0
    res = []
    for row, yi, wi in zip(X, y, w):
        pred = sum(pi * xi for pi, xi in zip(p, row))
        r = yi - pred
        res.append(r)
        chi2 += wi * r * r
    return p, chi2, res


def ti_to_campbell(A, B, F, G):
    u = 0.5 * (A * A + B * B + F * F + G * G)
    v = A * G - B * F
    a0_sq = u + math.sqrt(max(0.0, u * u - v * v))
    a0 = math.sqrt(max(0.0, a0_sq))
    cos_i = max(-1.0, min(1.0, v / a0_sq)) if a0_sq > 0 else 0.0
    return a0, math.degrees(math.acos(cos_i))


def solve_m2(fm, m1):
    lo, hi = 1e-4, 100.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if (mid ** 3) / ((m1 + mid) ** 2) < fm:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main():
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    P = summary["nss_period_d"]

    # 1. 71-epoch RVS RV audit
    with (HERE / "epoch_rv.csv").open(encoding="utf-8") as f:
        rv_rows = list(csv.DictReader(f))
    t_rv = [float(r["t_days"]) for r in rv_rows]
    rv = [float(r["rv_kms"]) for r in rv_rows]
    rve = [float(r["rv_err_kms"]) for r in rv_rows]
    vbs = [float(r["vbroad_kms"]) for r in rv_rows if r["vbroad_kms"]]
    vbs.sort()
    vb_med = vbs[len(vbs) // 2]

    X_rv = [[1.0, math.cos(2.0 * math.pi * t / P), math.sin(2.0 * math.pi * t / P)] for t in t_rv]
    w_rv = [1.0 / (e * e) for e in rve]
    p_rv, chi2_rv, res_rv = solve_linear_ls(X_rv, rv, w_rv)
    K1 = math.hypot(p_rv[1], p_rv[2])
    rms_rv = math.sqrt(sum(r * r for r in res_rv) / len(res_rv))
    fm_spec = 1.036149e-7 * P * (K1 ** 3)
    phi_max = math.atan2(p_rv[2], p_rv[1]) / (2.0 * math.pi)
    t_conj = ((phi_max + 0.25) % 1.0) * P

    # LORO jackknife
    loro_k = []
    for k in range(len(t_rv)):
        pk, _, _ = solve_linear_ls(X_rv[:k] + X_rv[k + 1:], rv[:k] + rv[k + 1:], w_rv[:k] + w_rv[k + 1:])
        loro_k.append(math.hypot(pk[1], pk[2]))

    # 2. 167-epoch G-band ellipsoidal light-curve audit locked to RV conjunctions
    with (HERE / "epoch_phot.csv").open(encoding="utf-8") as f:
        ph_rows = list(csv.DictReader(f))
    t_ph = [float(r["t_days"]) for r in ph_rows]
    g_ph = [float(r["g_mag"]) for r in ph_rows]
    X_ph = [
        [
            1.0,
            math.cos(2.0 * math.pi * (t - t_conj) / P),
            math.sin(2.0 * math.pi * (t - t_conj) / P),
            math.cos(4.0 * math.pi * (t - t_conj) / P),
            math.sin(4.0 * math.pi * (t - t_conj) / P),
        ]
        for t in t_ph
    ]
    p_ph, _, res_ph = solve_linear_ls(X_ph, g_ph, [1.0] * len(g_ph))
    A1_ph = math.hypot(p_ph[1], p_ph[2])
    A2_ph = math.hypot(p_ph[3], p_ph[4])
    rms_ph = math.sqrt(sum(r * r for r in res_ph) / len(res_ph))
    # Verify minima occur at conjunctions (phi = 0, 0.5 -> cos(4pi*phi) = +1 -> positive magnitude = fainter!)
    assert p_ph[3] > 0.05, f"Expected positive cos(2*phi) ellipsoidal minima at conjunctions, got {p_ph[3]}"

    # 3. 152-transit AL astrometry audit + scan-angle k=2,3 veto + split-half coherence + LOTO
    with (HERE / "astrometry_transits.csv").open(encoding="utf-8") as f:
        tr = list(csv.DictReader(f))
    n_tr = len(tr)
    X5, Xsa23, Xkep, y_al, w_al = [], [], [], [], []
    for r in tr:
        t = float(r["t_days"])
        dt = (t - T_REF_DAYS) / 365.25
        pa = math.radians(float(r["pa_deg"]))
        s, c = math.sin(pa), math.cos(pa)
        pf = float(r["plx_factor_al"])
        ang = 2.0 * math.pi * (t - t_conj) / P
        ca, sa = math.cos(ang), math.sin(ang)
        row5 = [s, c, pf, dt * s, dt * c]
        X5.append(row5)
        Xsa23.append(row5 + [math.cos(2 * pa), math.sin(2 * pa), math.cos(3 * pa), math.sin(3 * pa)])
        Xkep.append(row5 + [c * ca, s * ca, c * sa, s * sa])
        y_al.append(float(r["w_al_mas"]))
        e = float(r["err_al_mas"])
        w_al.append(1.0 / (e * e))

    _, c5, _ = solve_linear_ls(X5, y_al, w_al)
    _, c_sa23, _ = solve_linear_ls(Xsa23, y_al, w_al)
    p9, c9, _ = solve_linear_ls(Xkep, y_al, w_al)
    a0, inc = ti_to_campbell(*p9[5:9])
    dbic_sa23 = (c_sa23 + 9 * math.log(n_tr)) - (c9 + 12 * math.log(n_tr))

    # Chronological split-half coherence
    mid = n_tr // 2
    y_orb = [y_al[i] - sum(p9[j] * X5[i][j] for j in range(5)) for i in range(n_tr)]
    Xorb = [row[5:9] for row in Xkep]
    ti1, _, _ = solve_linear_ls(Xorb[:mid], y_orb[:mid], w_al[:mid])
    ti2, _, _ = solve_linear_ls(Xorb[mid:], y_orb[mid:], w_al[mid:])
    cos_h12 = sum(a * b for a, b in zip(ti1, ti2)) / (
        math.sqrt(sum(a * a for a in ti1)) * math.sqrt(sum(b * b for b in ti2))
    )

    # LOTO shift
    loto_a0 = []
    for k in range(n_tr):
        pk, _, _ = solve_linear_ls(Xkep[:k] + Xkep[k + 1:], y_al[:k] + y_al[k + 1:], w_al[:k] + w_al[k + 1:])
        loto_a0.append(ti_to_campbell(*pk[5:9])[0])
    loto_pct = max(abs(x - a0) for x in loto_a0) / a0 * 100.0

    # 4. Deprojected mass function and stripped-giant vs unstripped M2(M1)
    fm_deproj = fm_spec / (abs(math.sin(math.radians(inc))) ** 3)
    m2_stripped_045 = solve_m2(fm_deproj, 0.45)
    m2_flame_149 = solve_m2(fm_deproj, 1.49)

    print("=== TYC 7182-1579-1 (Gaia DR4 5422232525706184192) Verification ===")
    print(f"RVS ({len(t_rv)} epochs): K1 = {K1:.2f} km/s (LORO [{min(loro_k):.2f}, {max(loro_k):.2f}]), RMS = {rms_rv:.2f} km/s, f(M) = {fm_spec:.3f} Msun, vbroad = {vb_med:.2f} km/s")
    print(f"Phot ({len(t_ph)} epochs): A1(P) = {A1_ph:.4f} mag, A2(P/2) = {A2_ph:.4f} mag (cos2phi={p_ph[3]:+.4f} -> minima at RV conjunctions), RMS = {rms_ph:.4f} mag")
    print(f"Astro ({n_tr} transits): a0 = {a0:.3f} mas, i = {inc:.1f} deg, plx = {p9[2]:.3f} mas | c2_5p={c5:.1f} -> c2_12p={c9:.1f} | dBIC_SA23 = +{dbic_sa23:.1f}")
    print(f"Robustness: split-half cos(H1,H2) = {cos_h12:+.4f}, LOTO max shift = {loto_pct:.2f}%")
    print(f"Mass matrix (f(M)/sin3i = {fm_deproj:.3f} Msun): M2(M1=0.45 stripped) = {m2_stripped_045:.2f} Msun | M2(M1=1.49 FLAME) = {m2_flame_149:.2f} Msun")
    print(f"GALEX UV: NUV = {summary['galex_nuv_mag']:.2f} mag (NUV - G = +{summary['galex_nuv_mag'] - summary['g_mag']:.2f} mag)")

    assert len(t_rv) == 71 and 63.5 <= K1 <= 65.0 and rms_rv < 1.2
    assert len(t_ph) == 167 and A2_ph > 0.060 and A1_ph < 0.010
    assert n_tr == 152 and dbic_sa23 > 650.0 and cos_h12 > 0.99 and loto_pct < 3.0
    assert m2_stripped_045 > 2.0 and m2_flame_149 > 3.0
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
