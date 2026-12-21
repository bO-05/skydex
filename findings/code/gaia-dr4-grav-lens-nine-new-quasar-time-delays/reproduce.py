"""Pure-stdlib reproduction script for Gaia DR4 grav_lens_observation time delays.

Reads the bundled derived light-curve, FITS deflector, and 20-control benchmark
tables in this directory, recomputes the exact Damped Random Walk (DRW) Gaussian
process marginal log-likelihood curve dlnL(dt) with linear microlensing via
exact Cholesky factorization and GLS profiling for all 9 newly measured lensed
quasars, verifies the 20-lens Raiteri+2026 blind benchmark statistics, and
checks the independent Legacy DR10 FITS arrival-order sign and SIS correlation.

No network access or third-party dependencies are required.
"""

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def cholesky_lower(A):
    n = len(A)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Li = L[i]
        for j in range(i + 1):
            Lj = L[j]
            s = Ai[j]
            for k in range(j):
                s -= Li[k] * Lj[k]
            if i == j:
                if s <= 0.0:
                    raise ValueError(f"Matrix not positive definite at index {i}")
                Li[j] = math.sqrt(s)
            else:
                Li[j] = s / Lj[j]
    return L


def cho_solve_vec(L, b):
    n = len(L)
    y = [0.0] * n
    for i in range(n):
        Li = L[i]
        s = b[i]
        for k in range(i):
            s -= Li[k] * y[k]
        y[i] = s / Li[i]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = y[i]
        for k in range(i + 1, n):
            s -= L[k][i] * x[k]
        x[i] = s / L[i][i]
    return x


def drw_log_marginal_likelihood(t, y, e, X_cols, tau, sigma_drw, sigma_jit):
    n = len(t)
    s2 = sigma_drw * sigma_drw
    j2 = sigma_jit * sigma_jit
    inv_tau = 1.0 / tau
    K = [[0.0] * n for _ in range(n)]
    for i in range(n):
        ti = t[i]
        Ki = K[i]
        Ki[i] = s2 + e[i] * e[i] + j2
        for j in range(i + 1, n):
            val = s2 * math.exp(-abs(ti - t[j]) * inv_tau)
            Ki[j] = val
            K[j][i] = val
    L = cholesky_lower(K)
    logdet = 2.0 * sum(math.log(L[i][i]) for i in range(n))

    m = len(X_cols)
    Kinv_X = [cho_solve_vec(L, col) for col in X_cols]
    Kinv_y = cho_solve_vec(L, y)

    XtKinvX = [[0.0] * m for _ in range(m)]
    XtKinvy = [0.0] * m
    for a in range(m):
        Xa = X_cols[a]
        XtKinvy[a] = sum(Xa[i] * Kinv_y[i] for i in range(n))
        for b in range(a, m):
            val = sum(Xa[i] * Kinv_X[b][i] for i in range(n))
            XtKinvX[a][b] = val
            XtKinvX[b][a] = val

    Lb = cholesky_lower(XtKinvX)
    beta = cho_solve_vec(Lb, XtKinvy)
    quad = sum(y[i] * Kinv_y[i] for i in range(n)) - sum(beta[a] * XtKinvy[a] for a in range(m))
    ll = -0.5 * (quad + logdet + n * math.log(2.0 * math.pi))
    return ll, beta


def quantile_from_cdf(q, cdf, grid):
    if q <= cdf[0]:
        return grid[0]
    for i in range(1, len(cdf)):
        if cdf[i] >= q:
            span = cdf[i] - cdf[i - 1]
            frac = 0.0 if span <= 0.0 else (q - cdf[i - 1]) / span
            return grid[i - 1] + frac * (grid[i] - grid[i - 1])
    return grid[-1]


def pearson_r(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den > 0 else 0.0


def median(vals):
    s = sorted(vals)
    n = len(s)
    mid = n // 2
    return s[mid] if n % 2 == 1 else 0.5 * (s[mid - 1] + s[mid])


def eval_system_drw(tA, mA, eA, tB, mB, eB, span, step=4.0, tau=300.0, sigma_jit=0.02):
    meanA = sum(mA) / len(mA)
    meanB = sum(mB) / len(mB)
    varA = sum((x - meanA) ** 2 for x in mA) / len(mA)
    varB = sum((x - meanB) ** 2 for x in mB) / len(mB)
    sigma_drw = max(0.06, math.sqrt(0.5 * (varA + varB)))
    nA, nB = len(tA), len(tB)
    t0 = 0.5 * (sum(tA) / nA + sum(tB) / nB)

    llA, _ = drw_log_marginal_likelihood(tA, mA, eA, [[1.0] * nA], tau, sigma_drw, sigma_jit)
    llB, _ = drw_log_marginal_likelihood(tB, mB, eB, [[1.0] * nB], tau, sigma_drw, sigma_jit)
    ll0 = llA + llB

    y = mA + mB
    e = eA + eB
    col0 = [1.0] * (nA + nB)
    col1 = [0.0] * nA + [1.0] * nB
    col2 = [0.0] * nA + [(tb - t0) / 1000.0 for tb in tB]
    X_cols = [col0, col1, col2]

    grid = []
    dt = -span
    while dt <= span + 1e-9:
        grid.append(dt)
        dt += step

    dlogL = []
    for lag in grid:
        t_comb = tA + [tb - lag for tb in tB]
        ll, _ = drw_log_marginal_likelihood(t_comb, y, e, X_cols, tau, sigma_drw, sigma_jit)
        dlogL.append(ll - ll0)

    bi = max(range(len(dlogL)), key=lambda i: dlogL[i])
    mmax = dlogL[bi]
    ws = [math.exp(max(-500.0, v - mmax)) for v in dlogL]
    tot = sum(ws)
    cdf = []
    acc = 0.0
    for w in ws:
        acc += w / tot
        cdf.append(acc)
    q16 = quantile_from_cdf(0.16, cdf, grid)
    q50 = quantile_from_cdf(0.50, cdf, grid)
    q84 = quantile_from_cdf(0.84, cdf, grid)
    i0 = min(range(len(grid)), key=lambda i: abs(grid[i]))
    return {
        "best_dt": grid[bi],
        "q16": q16,
        "q50": q50,
        "q84": q84,
        "dlogL": mmax,
        "dlogL_over_0": mmax - dlogL[i0],
    }


def main():
    # 1. Verify 20-control blind benchmark against Raiteri+2026
    with open(HERE / "benchmark20_controls.csv", encoding="utf-8") as f:
        bench = list(csv.DictReader(f))
    ours = [float(r["abs_dt_ours"]) for r in bench]
    pub = [float(r["abs_dt_raiteri"]) for r in bench]
    diffs = [o - p for o, p in zip(ours, pub)]
    zs = [abs(float(r["zscore"])) for r in bench]
    r_bench = pearson_r(ours, pub)
    med_bias = median(diffs)
    mad_diff = 1.4826 * median([abs(d - med_bias) for d in diffs])
    n_1s = sum(z <= 1.0 for z in zs)
    n_2s = sum(z <= 2.0 for z in zs)
    print(f"=== 20-LENS BLIND BENCHMARK (Gaia DR4 GLO vs Raiteri+2026) ===")
    print(f"  N={len(bench)} | Pearson r = {r_bench:.5f} | median bias = {med_bias:+.2f} d (MAD = {mad_diff:.2f} d)")
    print(f"  Within 1 sigma: {n_1s}/{len(bench)} ({100.0*n_1s/len(bench):.1f}%) | Within 2 sigma: {n_2s}/{len(bench)} ({100.0*n_2s/len(bench):.1f}%)")
    assert len(bench) == 20 and r_bench > 0.997 and n_1s == 17 and n_2s == 18

    # 2. Load binned Gaia DR4 GLO light curves and FITS/SIS table for all 9 newly measured lenses
    lc_by_name = {}
    with open(HERE / "platinum9_gaia_lc.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            lc_by_name.setdefault(row["name"], {"A": [], "B": []})[row["component"]].append(
                (float(row["t_tcb_day"]), float(row["g_mag"]), float(row["g_err"]))
            )

    with open(HERE / "platinum9_fits_and_sis.csv", encoding="utf-8") as f:
        p9 = list(csv.DictReader(f))

    print("\n=== RECOMPUTING EXACT DRW GP TIME DELAYS FOR ALL 9 NEWLY MEASURED LENSES ===")
    dt_obs_list = []
    dt_sis_list = []
    sign_ok = 0
    for r in p9:
        nm = r["name"]
        A = lc_by_name[nm]["A"]
        B = lc_by_name[nm]["B"]
        tA, mA, eA = [x[0] for x in A], [x[1] for x in A], [x[2] for x in A]
        tB, mB, eB = [x[0] for x in B], [x[1] for x in B], [x[2] for x in B]
        ref_dt = float(r["dt_q50"])
        span = 220.0 if abs(ref_dt) < 160.0 else 450.0
        res = eval_system_drw(tA, mA, eA, tB, mB, eB, span=span, step=4.0)

        dt_sis = float(r["dt_sis_H70_d"])
        dt_obs_list.append(res["q50"])
        dt_sis_list.append(dt_sis)
        match = (res["q50"] * dt_sis) > 0
        if match:
            sign_ok += 1

        # Verify recomputed median and dlogL match canonical 2-day table within discretization tolerance
        assert abs(res["q50"] - ref_dt) <= 3.0, f"{nm}: {res['q50']} vs {ref_dt}"
        assert abs(res["dlogL"] - float(r["dlogL"])) <= 0.6, f"{nm}: dlogL mismatch"

        print(
            f"  {nm:16s} sep={float(r['sep_arcsec']):.2f}\" N=({len(tA):2d},{len(tB):2d}) | "
            f"dt={res['q50']:+6.1f} [{res['q16']:+6.1f},{res['q84']:+6.1f}] d | "
            f"dlnL={res['dlogL']:+5.2f} (ov0={res['dlogL_over_0']:+5.2f}) | "
            f"p1000={float(r['p_drw_1000']):.4f} | dt_SIS={dt_sis:+6.1f} d | sign={'OK' if match else 'FAIL'}"
        )

    r_phys = pearson_r(dt_obs_list, dt_sis_list)
    p_binom = 2.0 ** (-len(p9))
    print("\n=== INDEPENDENT PHYSICAL DEFLECTOR & SIS CROSS-CHECK ===")
    print(f"  Arrival-order sign agreement: {sign_ok}/{len(p9)} (two-sided binomial p = {p_binom:.5f})")
    print(f"  Pearson r(dt_obs, dt_SIS_H70) = {r_phys:.4f}")
    assert sign_ok == 9 and r_phys > 0.88

    # 3. Verify summary.json integrity
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    assert len(summary["platinum_9_delays"]) == 9
    assert summary["benchmark_20_controls"]["n"] == 20
    print("\nALL REPRODUCTION CHECKS PASSED (EXIT 0).")


if __name__ == "__main__":
    main()
