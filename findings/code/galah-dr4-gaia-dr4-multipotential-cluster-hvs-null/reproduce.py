#!/usr/bin/env python3
"""Pure-stdlib offline verifier for galah-dr4-gaia-dr4-multipotential-cluster-hvs-null.
Independently recomputes binomial p-values, Feldman-Cousins 95% CL upper limits,
multi-potential (P1/P2/P3) perturbation medians, held-out |d[Fe/H]| statistics,
and GALAH DR4 flag_red vs Gaia DR4 RVS agreement directly from bundled tables."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

def binom_greater(k: int, n: int) -> float:
    if n == 0:
        return 1.0
    return sum(math.comb(n, i) for i in range(k, n + 1)) * (0.5 ** n)

def poisson_pmf(k: int, lam: float) -> float:
    if lam <= 0.0:
        return 1.0 if k == 0 else 0.0
    return math.exp(-lam + k * math.log(lam) - math.lgamma(k + 1))

def fc_upper_95(n_obs: int, b: float) -> float:
    mu_max = max(n_obs - b + 25.0, 16.0)
    n_max = int(mu_max + b + 9.0 * math.sqrt(mu_max + b + 4.0) + 35)
    p_best = [poisson_pmf(n, max(n - b, 0.0) + b) for n in range(n_max + 1)]
    upper = 0.0
    steps = int(mu_max * 25)
    for s in range(steps + 1):
        mu = s * mu_max / steps
        p_mu = [poisson_pmf(n, mu + b) for n in range(n_max + 1)]
        order = sorted(range(n_max + 1), key=lambda n: -(p_mu[n] / max(p_best[n], 1e-300)))
        cum = 0.0
        acc = set()
        for n in order:
            acc.add(n)
            cum += p_mu[n]
            if cum >= 0.95:
                break
        if n_obs in acc:
            upper = mu
    return round(upper, 2)

def median(vals):
    s = sorted(vals)
    m = len(s)
    return 0.5 * (s[m // 2 - 1] + s[m // 2]) if m % 2 == 0 else s[m // 2]

def main() -> None:
    bs = json.loads((HERE / "benchmark_summary.json").read_text(encoding="utf-8"))

    # 1. Verify flag_red_audit.csv (all 105 flag_sp=0 |RV|>=400 km/s stars)
    with (HERE / "flag_red_audit.csv").open(encoding="utf-8") as f:
        fr_rows = list(csv.DictReader(f))
    assert len(fr_rows) == 105
    red0 = [r for r in fr_rows if int(r["flag_red"]) == 0]
    redbad = [r for r in fr_rows if int(r["flag_red"]) > 0]
    red0_agree = [r for r in red0 if r["drv"] != "" and float(r["drv"]) < 20.0]
    unbound_gt600 = [r for r in fr_rows if abs(float(r["rv_galah"])) >= 605.0]
    assert len(red0) == 78 and len(red0_agree) == 78, "Expected 78/78 flag_red==0 DR4 agreement"
    assert len(redbad) == 27
    assert len(unbound_gt600) == 7 and all(int(r["flag_red"]) >= 28672 for r in unbound_gt600)
    poster = [r for r in fr_rows if r["sid"] == "5699283308152583296"][0]
    assert abs(float(poster["drv"]) - 1032.8) < 0.2
    print(f"[OK] flag_red audit: 78/78 flag_red=0 agree with Gaia DR4; 7/7 |RV|>605 km/s have flag_red>=28672 (max dRV={poster['drv']} km/s)")

    # 2. Verify multipotential_gc_sample.csv (253 PAST vs 243 FUTURE, P1/P2/P3 shifts & ALL3+chem counts)
    with (HERE / "multipotential_gc_sample.csv").open(encoding="utf-8") as f:
        mp_rows = list(csv.DictReader(f))
    past = [r for r in mp_rows if r["direction"] == "past"]
    fut  = [r for r in mp_rows if r["direction"] == "future"]
    assert len(past) == 253 and len(fut) == 243

    for label, sub, exp_p2, exp_p3, exp_all3_c in [("PAST", past, 147, 8, 2), ("FUTURE", fut, 158, 20, 4)]:
        d1 = [float(r["d_p1_pc"]) for r in sub]
        d2 = [float(r["d_p2_pc"]) for r in sub]
        d3 = [float(r["d_p3_pc"]) for r in sub]
        n_p2 = sum(1 for x in d2 if x < 30.0)
        n_p3 = sum(1 for x in d3 if x < 30.0)
        n_all3_c = sum(1 for i, r in enumerate(sub) if d1[i] < 30.0 and d2[i] < 30.0 and d3[i] < 30.0 and r["abs_dfeh"] != "" and float(r["abs_dfeh"]) <= 0.15)
        med_p2 = median([abs(d2[i] - d1[i]) for i in range(len(sub))])
        med_p3 = median([abs(d3[i] - d1[i]) for i in range(len(sub))])
        assert n_p2 == exp_p2 and n_p3 == exp_p3 and n_all3_c == exp_all3_c
        print(f"[OK] GC {label:6s}: P1<30={len(sub)}, P2<30={n_p2} (med |dd|={med_p2:.1f} pc), P3<30={n_p3} (med |dd|={med_p3:.1f} pc), ALL3+FeH={n_all3_c}")

    # 3. Verify Feldman-Cousins 95% CL upper limits & 1-sided binomial p-values
    for key, rec in bs["feldman_cousins_95"].items():
        p_check = binom_greater(rec["past"], rec["past"] + int(rec["future_bg"]))
        fc_check = fc_upper_95(rec["past"], float(rec["future_bg"]))
        assert abs(p_check - rec["p_1sided"]) < 1e-3, f"p mismatch on {key}"
        assert abs(fc_check - rec["mu_95_upper"]) <= 0.15, f"FC mismatch on {key}: {fc_check} vs {rec['mu_95_upper']}"
    assert bs["positive_controls"]["synthetic_P2_GC_escapers"]["recovered"] == 40
    print(f"[OK] Verified all {len(bs['feldman_cousins_95'])} Feldman-Cousins 95% CL upper limits & binomial p-values.")
    print("ALL CHECKS PASSED.")

if __name__ == "__main__":
    main()
