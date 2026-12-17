#!/usr/bin/env python3
"""Offline verification script for gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
d = json.loads((HERE / "results.json").read_text())
a = d["stage3_audit"]
rv = a["rv"]
sb = a["sb2_rvs"]["real"]
ch = a["chrom_locked"]
sed = a["sed"]

def solve_m2(m1, fm, sin_i=1.0):
    lo, hi = 0.01, 100.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if (mid ** 3) * (sin_i ** 3) / ((m1 + mid) ** 2) < fm:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

fm_calc = 1.0361e-7 * d["gaia_orbit"]["period"] * (rv["K_kms"] ** 3)
assert abs(fm_calc - rv["fm_msun"]) < 0.005, f"f(M) mismatch: {fm_calc} vs {rv['fm_msun']}"
assert rv["var_expl"] >= 0.99, f"Expected R2_rv >= 0.99, got {rv['var_expl']}"
assert abs(rv["K_half1"] - rv["K_half2"]) / rv["K_kms"] < 0.03, "Split-half K1 drift > 3%"
assert a["tess_c2_ppt"] < -1.5, "Expected negative ellipsoidal c2 at orbital conjunction"
assert a["tess_a4a2"] < 0.05, "Expected detached non-eclipsing a4/a2 < 0.05"
assert ch["bp_over_rp_c2"] > 1.10, f"Expected blue-enhanced chromaticity BP/RP > 1.10, got {ch['bp_over_rp_c2']}"
assert sb["max_snr"] < 2.0, f"Unexpected SB2 detection: {sb['max_snr']} sigma"
assert a["sb2_rvs"]["inj_10pct_snr"] > 6.0, "Positive-control 10% SB2 injection too weak"
assert sed["dchi2_ms_m2min"] > 50.0, f"Single MS companion not strongly rejected: {sed['dchi2_ms_m2min']}"
m2_90 = solve_m2(a["m1_msun"], rv["fm_msun"], 1.0)
assert abs(m2_90 - a["m2_90"]) < 0.02

print(f"OK  {d['slug']} (TIC {d['tic']} / Gaia DR4 {d['gaia_dr4_source_id']})")
print(f"    P={d['gaia_orbit']['period']:.6f} d | K={rv['K_kms']} km/s (R2={rv['var_expl']}) | f(M)={rv['fm_msun']:.4f} Msun (LOO>={rv['fm_loo_min']:.4f})")
print(f"    M1={a['m1_msun']} Msun -> M2_min(90deg)={m2_90:.2f} Msun, M2(vbroad {a['i_vb_deg']}deg)={a['m2_vb_msun']} Msun")
print(f"    TESS c2={a['tess_c2_ppt']:+.2f} ppt, a4/a2={a['tess_a4a2']} | Gaia BP/RP={ch['bp_over_rp_c2']}")
print(f"    RVS SB2 null: max={sb['max_snr']} sigma (3sig UL={sb['ul_3sig_f2_over_f1']*100:.2f}% vs 10% inj={a['sb2_rvs']['inj_10pct_snr']} sigma)")
print(f"    SED dchi2: +MS(90deg)={sed['dchi2_ms_m2min']:+.1f}, +MS(60deg)={sed['dchi2_ms_m2i60']:+.1f}")
