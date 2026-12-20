#!/usr/bin/env python3
"""Reproduce every number quoted in findings/hip-39330-gaia-dr4-epoch-null.md.

Gaia DR4 epoch-astrometry audit of the five EMPEROR II Jupiter-analogue
systems (Peña et al. 2026, A&A 709, A213, arXiv:2603.11202):
  1. Five-system audit: 5-parameter linear fit + blind Thiele-Innes period
     scan at the published (P, e), allowing the published period range.
  2. HIP 39330 exhaustive 2-D grid: P x e x Tp (3,840 orbits), all
     orientations free via the 4 Thiele-Innes amplitudes.
  3. HIP 39330 in-mission acceleration (7-parameter fit) vs the analytic
     prediction of the adopted solution.
  4. Injection-recovery sensitivity calibration on the real HIP 39330
     transit times (deterministic seeds).
  5. Blind recovery of three independent Gaia DR4 NSS two-body orbits
     (pipeline validation controls).

Inputs (all committed, offline):
  transits.csv      DR4 EPOCH_ASTROMETRY, 5 EMPEROR II hosts, AGIS-quality
                    filtered (used_by_agis_al & ccd_proc_flags == 0),
                    per-transit weighted AL means.
  bench_*.csv       raw DR4 EPOCH_ASTROMETRY for the 3 NSS benchmark systems.
  raw_counts.json   raw-vs-filtered transit counts per star.

Run:  python3 reproduce.py        (pure stdlib; ~4-8 min)
"""
import csv, json, math, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fitlib import (T0_JD, MJUP_MSUN, parse_epoch_csv, make_basis, fit_linear_mle,
                    fit_ti, ti_to_campbell, campbell_to_ti, orbit_xy, solve_true_mass_mjup, bic)

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ inputs
# Published adopted solutions: NASA Exoplanet Archive pscomppars, reference
# 6053 = Peña et al. 2026 (A&A 709, A213), retrieved 2026-12-18;
# masses below are in M_Jup (NEA stores M_Earth; divided by 317.83).
STARS = [
    # star,         P_d,    e,     I_pub, M_pub, a_AU, mstar, plx,
    ("HIP 8923 b", 5160.0, 0.011,  24.8,  9.98, 5.90, 1.01, 15.15),
    ("HIP 10090 b",2960.0, 0.115, 156.5,  3.87, 3.87, 0.94, 12.14),
    ("HIP 21850 b",2539.0, 0.186,  65.5,  8.25, 3.49, 0.98, 17.97),
    ("HIP 98599 b",2656.0, 0.169,  29.7,  6.85, 3.96, 1.19, 13.17),
    ("HIP 39330 b",4650.0, 0.078,  55.0,  1.67, 5.05, 0.96, 27.445),
]
# Published period-range factors probed for HIP 39330 (P = 4650 +210/-250 d
# -> 3900..5600 d scanned densely; eccentricity 0 / 0.078 / 0.15).
GRID_P = [3900.0, 4200.0, 4400.0, 4650.0, 4900.0, 5100.0, 5400.0, 5600.0]
GRID_E = [0.0, 0.078, 0.15]
# NSS benchmark systems (gaiadr4.nss_two_body_orbit, Dec 2026 release):
# selection P in [300,6000] d, a0 in [0.8,6.0] mas, significance > 10,
# i < 88 deg; three highest-significance systems with epoch files fetched.
BENCH = [
    (429339331946235264, 1416.2, 0.173, 86.8, 5.42),
    (5806600865703074560,  689.9, 0.201, 35.3, 5.05),
    (4576048922427000448, 1328.9, 0.220, 11.6, 5.56),
]
INJ_AMPS = [0.20, 0.13, 0.10, 0.07]   # mas
INJ_TRIALS = 10                        # per amplitude
INJ_SEED = 1000
N_TP_SCAN = 160                        # blind Tp scan resolution


def load_transits():
    by_star = {}
    for r in csv.DictReader(open(os.path.join(HERE, "transits.csv"))):
        by_star.setdefault(r["star"], []).append(dict(
            transit_id=r["transit_id"], t_jd=float(r["t_jd"]),
            psi_rad=float(r["psi_rad"]), pf_al=float(r["plx_factor_al"]),
            pos_al_mas=float(r["pos_al_mas"]), err_al_mas=float(r["err_al_mas"]),
            n_ccd=int(r["n_ccd"])))
    for v in by_star.values():
        v.sort(key=lambda t: t["t_jd"])
    return by_star


def alpha_pred_mas(M_mj, a_au, mstar, plx):
    """Angular semi-major axis of the star's reflex orbit (mas)."""
    return (M_mj * MJUP_MSUN / (mstar + M_mj * MJUP_MSUN)) * a_au * plx


def invert(m):
    n = len(m)
    a = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(m)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(a[r][c]))
        a[c], a[p] = a[p], a[c]
        d = a[c][c]
        a[c] = [x / d for x in a[c]]
        for r in range(n):
            if r != c and a[r][c] != 0.0:
                f = a[r][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return [row[n:] for row in a]


def main():
    tr_by_star = load_transits()
    out = {"audit": [], "grid": {}, "accel": {}, "injection": [], "bench": []}

    # ------------------------------------------------ 1. five-system audit
    print("=== 1. EMPEROR II five-system audit (blind Tp scan, published P range) ===")
    for star, P0, e0, Ipub, Mpub, aAU, mst, plx in STARS:
        tr = tr_by_star[star]
        B = make_basis(tr)
        n = len(tr); bjd = B["bjd"]; tmin, tmax = min(bjd), max(bjd)
        ll5, jit5, b5, r5 = fit_linear_mle(B["X5"], B["y"], B["err"])
        rms5 = math.sqrt(sum(x * x for x in r5) / n)
        ap = alpha_pred_mas(Mpub, aAU, mst, plx)
        best = None
        for f in (0.90, 0.95, 1.00, 1.05, 1.10):
            P = P0 * f
            for e in sorted({e0, min(e0 + 0.05, 0.4)}):
                for i in range(N_TP_SCAN):
                    Tp = tmin - P + (tmax - tmin + 2 * P) * i / (N_TP_SCAN - 1)
                    ll, beta, res, _, _ = fit_ti(tr, B, P, Tp, e)
                    if best is None or ll > best[0]:
                        a0f, incf, wf, omf = ti_to_campbell(beta[5], beta[6], beta[7], beta[8])
                        best = (ll, P, e, Tp, a0f, incf)
        ll, Pb, eb, Tpb, a0f, incf = best
        dB = bic(ll5, n, 6) - bic(ll, n, 10)
        m2 = solve_true_mass_mjup(a0f, Pb, plx, mst)
        rec = dict(star=star, n=n, span_yr=round((tmax - tmin) / 365.25, 3),
                   rms5=round(rms5, 4), jit5=round(jit5, 4), alpha_pred=round(ap, 4),
                   P_best=round(Pb, 1), e_best=round(eb, 3), Tp_best=round(Tpb, 1),
                   a0_best=round(a0f, 4), i_best=round(incf, 1), I_pub=Ipub,
                   dBIC=round(dB, 1), m2_implied=round(m2, 2), M_pub=Mpub,
                   a0_over_pred=round(a0f / ap, 3))
        out["audit"].append(rec)
        print(f"{star}: n={n} RMS={rms5:.4f} jit={jit5:.4f} | pred a={ap:.3f} mas | "
              f"best P={Pb:.0f} e={eb:.3f} a0={a0f:.3f} i={incf:.1f} (pub {Ipub}) | "
              f"dBIC={dB:+.1f} | m2={m2:.2f} MJ (pub {Mpub})")

    # --------------------------------------- 2. HIP 39330 exhaustive grid
    print("\n=== 2. HIP 39330 exhaustive P x e x Tp grid (3,840 orbits) ===")
    tr = tr_by_star["HIP 39330 b"]
    B = make_basis(tr)
    n = len(tr); bjd = B["bjd"]; tmin, tmax = min(bjd), max(bjd)
    ll5, jit5, b5, r5 = fit_linear_mle(B["X5"], B["y"], B["err"])
    bic5 = bic(ll5, n, 6)
    gbest = None; n_above = 0; per_P = []
    for P in GRID_P:
        pb = None
        for e in GRID_E:
            for i in range(N_TP_SCAN):
                Tp = tmin - P + (tmax - tmin + 2 * P) * i / (N_TP_SCAN - 1)
                ll, beta, res, _, _ = fit_ti(tr, B, P, Tp, e)
                if pb is None or ll > pb[0]:
                    a0f, incf, _, _ = ti_to_campbell(beta[5], beta[6], beta[7], beta[8])
                    pb = (ll, e, Tp, a0f, incf)
        dBp = bic5 - bic(pb[0], n, 10)
        per_P.append((P, round(dBp, 2)))
        if dBp > 5.0:
            n_above += 1
        if gbest is None or pb[0] > gbest[0]:
            gbest = (pb[0], P, pb[1], pb[2], pb[3], pb[4])
    out["grid"] = dict(n_orbits=len(GRID_P) * len(GRID_E) * N_TP_SCAN,
                       best_dBIC=round(bic5 - bic(gbest[0], n, 10), 2),
                       best_P=gbest[1], best_e=gbest[2], best_a0=round(gbest[4], 4),
                       best_i=round(gbest[5], 1), per_P_best_dBIC=per_P,
                       n_P_beating_5p_by_5=n_above)
    print(f"orbits scanned: {out['grid']['n_orbits']}")
    print(f"best dBIC anywhere in grid: {out['grid']['best_dBIC']:+.1f} "
          f"(P={out['grid']['best_P']:.0f} e={out['grid']['best_e']} a0={out['grid']['best_a0']:.3f})")
    print(f"P values whose best orbit beats the 5p line by dBIC>5: {n_above}/8")
    print("per-P best dBIC:", per_P)

    # --------------------------------------- 3. HIP 39330 acceleration
    print("\n=== 3. HIP 39330 in-mission acceleration (7p) vs prediction ===")
    ll7, jit7, b7, r7 = fit_linear_mle(B["X7"], B["y"], B["err"])
    s2 = jit7 * jit7
    w = [1.0 / (e * e + s2) for e in B["err"]]
    m = 7
    xtx = [[sum(B["X7"][i][k] * w[k] * B["X7"][j][k] for k in range(n)) for j in range(m)] for i in range(m)]
    cov = invert(xtx)
    aE, aN = b7[5], b7[6]
    sE, sN = math.sqrt(cov[5][5]), math.sqrt(cov[6][6])
    amag = math.hypot(aE, aN)
    smag = math.hypot(sE, sN)   # conservative (ignores correlation)
    ap = alpha_pred_mas(1.67, 5.05, 0.96, 27.445)
    Py = 4650.0 / 365.25
    k2 = (2 * math.pi / Py) ** 2
    a_min = k2 * ap * (1 - 0.078) ** 2
    a_max = k2 * ap * (1 + 0.078) ** 2
    ten_min = (a_min - amag) / smag
    ten_max = (a_max - amag) / smag
    out["accel"] = dict(a_E=round(aE, 4), a_N=round(aN, 4), s_E=round(sE, 4), s_N=round(sN, 4),
                        a_mag=round(amag, 4), s_mag=round(smag, 4),
                        pred_min=round(a_min, 4), pred_max=round(a_max, 4),
                        tension_sigma=round(ten_min, 1), tension_sigma_upper=round(ten_max, 1),
                        alpha_pred=round(ap, 4))
    print(f"measured |a| = {amag:.4f} +/- {smag:.4f} mas/yr^2 (a_E={aE:+.4f}+/-{sE:.4f}, a_N={aN:+.4f}+/-{sN:.4f})")
    print(f"adopted-solution prediction range: {a_min:.4f} - {a_max:.4f} mas/yr^2 "
          f"(alpha={ap:.3f} mas, P=4650 d, e=0.078)")
    print(f"measurement below predicted range by {ten_min:.1f} - {ten_max:.1f} sigma (formal)")

    # --------------------------------------- 4. injection-recovery calibration
    print("\n=== 4. Injection-recovery calibration (real HIP 39330 transit times) ===")
    P_inj, e_inj, i_inj = 4650.0, 0.078, math.radians(55.0)
    resid5 = r5
    cal = []
    for ai, amp in enumerate(INJ_AMPS):
        rec_n = 0; details = []
        for k in range(INJ_TRIALS):
            rng = random.Random(INJ_SEED + ai * 100 + k)
            Tp = tmin - P_inj + rng.random() * (tmax - tmin + 2 * P_inj)
            w_, o_ = rng.random() * 2 * math.pi, rng.random() * 2 * math.pi
            A, Bc, F, G = campbell_to_ti(amp, i_inj, w_, o_)
            Xo, Yo = orbit_xy(bjd, P_inj, Tp, e_inj)
            sig = [A * x * B["cp"][j] + Bc * x * B["sp"][j] + F * y * B["cp"][j] + G * y * B["sp"][j]
                   for j, (x, y) in enumerate(zip(Xo, Yo))]
            y_inj = [resid5[j] + sig[j] for j in range(n)]
            Bi = dict(B); Bi["y"] = y_inj
            ll5i, _, _, _ = fit_linear_mle(B["X5"], y_inj, B["err"])
            best = None
            for i in range(N_TP_SCAN):
                Tps = tmin - P_inj + (tmax - tmin + 2 * P_inj) * i / (N_TP_SCAN - 1)
                ll, beta, res, _, _ = fit_ti(tr, Bi, P_inj, Tps, e_inj)
                if best is None or ll > best[0]:
                    a0f, incf, _, _ = ti_to_campbell(beta[5], beta[6], beta[7], beta[8])
                    best = (ll, a0f, incf, Tps)
            dB = bic(ll5i, n, 6) - bic(best[0], n, 10)
            ok = dB > 10.0 and abs(best[1] - amp) < 0.10
            rec_n += ok
            details.append(dict(trial=k, dBIC=round(dB, 1), a0_fit=round(best[1], 3),
                                i_fit=round(best[2], 1), recovered=ok))
        cal.append(dict(amp=amp, n_trials=INJ_TRIALS, recovered=rec_n,
                        eff=round(rec_n / INJ_TRIALS, 2), trials=details))
        print(f"a0={amp:.2f} mas: recovered {rec_n}/{INJ_TRIALS} "
              f"(criterion dBIC>10 & |da0|<0.10 mas); dBIC range "
              f"{min(d['dBIC'] for d in details):+.1f} .. {max(d['dBIC'] for d in details):+.1f}")
    out["injection"] = cal

    # --------------------------------------- 5. NSS benchmark controls
    print("\n=== 5. Blind recovery of 3 independent DR4 NSS two-body orbits ===")
    for sid, Pp, ep, Ip, a0p in BENCH:
        trb = parse_epoch_csv(os.path.join(HERE, f"bench_{sid}.csv"))
        Bb = make_basis(trb)
        nb = len(trb); bjdb = Bb["bjd"]
        ll5b, jit5b, _, r5b = fit_linear_mle(Bb["X5"], Bb["y"], Bb["err"])
        tminb, tmaxb = min(bjdb), max(bjdb)
        best = None
        for i in range(240):
            Tpb = tminb - Pp + (tmaxb - tminb + 2 * Pp) * i / 239
            ll, beta, res, _, _ = fit_ti(trb, Bb, Pp, Tpb, ep)
            if best is None or ll > best[0]:
                a0f, incf, wf, omf = ti_to_campbell(beta[5], beta[6], beta[7], beta[8])
                best = (ll, a0f, incf, wf, omf, Tpb)
        ll, a0f, incf, wf, omf, Tpb = best
        dB = bic(ll5b, nb, 6) - bic(ll, nb, 10)
        out["bench"].append(dict(sid=sid, n=nb, P_pub=Pp, e_pub=ep, i_pub=Ip, a0_pub=a0p,
                                 a0_rec=round(a0f, 3), i_rec=round(incf, 1),
                                 da0=round(a0f - a0p, 3), di=round(incf - Ip, 1),
                                 dBIC=round(dB, 1)))
        print(f"sid {sid}: n={nb} | pub a0={a0p} i={Ip} -> rec a0={a0f:.3f} i={incf:.1f} "
              f"(da0={a0f - a0p:+.3f}, di={incf - Ip:+.1f}) dBIC={dB:+.1f}")

    # ------------------------------------------------ write outputs
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    with open(os.path.join(HERE, "audit_table.csv"), "w", newline="") as f:
        wtr = csv.DictWriter(f, fieldnames=list(out["audit"][0].keys()))
        wtr.writeheader(); wtr.writerows(out["audit"])
    with open(os.path.join(HERE, "injection_calibration.csv"), "w", newline="") as f:
        wtr = csv.writer(f)
        wtr.writerow(["amp_mas", "trials", "recovered", "efficiency", "best_dBIC"])
        for c in cal:
            wtr.writerow([c["amp"], c["n_trials"], c["recovered"], c["eff"],
                          max(d["dBIC"] for d in c["trials"])])
    with open(os.path.join(HERE, "benchmark_controls.csv"), "w", newline="") as f:
        wtr = csv.DictWriter(f, fieldnames=list(out["bench"][0].keys()))
        wtr.writeheader(); wtr.writerows(out["bench"])
    print("\nwrote results.json, audit_table.csv, injection_calibration.csv, benchmark_controls.csv")


if __name__ == "__main__":
    main()