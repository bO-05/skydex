#!/usr/bin/env python3
"""Offline verifier for Gaia DR4 4274206214370247936 (495 pc K8V/M0V + 1.57 M_sun dark compact companion)."""
import json, math
from pathlib import Path

b = json.loads((Path(__file__).parent / "bundle.json").read_text())
f1 = b["check1_gaia_dr4_dr3_forensics"]["dr4_gaia_source"]
c2 = b["check2_orbit_mass_impostors"]["reconciliation_raw_vs_bias_corrected"]
bc = c2["bias_corr_plx_2.01985_m1_0.642"]
pub = c2["nss_masses_published"]

plx_corr = f1["parallax_mas"] - f1["tentative_parallax_bias_mas"]
d_corr = 1000.0 / plx_corr
M_G = f1["phot_g_mean_mag"] - 5.0 * math.log10(d_corr / 10.0)
print("Gaia DR4 4274206214370247936 OFFLINE VERIFICATION")
print(f"  plx_corr = {plx_corr:.4f} mas (d = {d_corr:.1f} pc) | M_G = {M_G:+.2f} (K8V-M0V)")
print(f"  Bias-corrected m2 = {bc['m2_Msun']:.3f} M_sun (ESA nss_masses = {pub['m2']:.3f} [{pub['m2_interval'][0]:.3f}, {pub['m2_interval'][1]:.3f}])")
print(f"  f_M = {bc['f_M_Msun']:.3f} M_sun | K1_pred = {bc['K1_kms']:.2f} km/s | fluxratio = {pub['fluxratio_interval']}")
assert abs(bc["m2_Msun"] - pub["m2"]) < 0.005
assert f1["blended"] == 0 and f1["ipd_frac_multi_peak"] == 0
print("ALL CHECKS PASSED")
