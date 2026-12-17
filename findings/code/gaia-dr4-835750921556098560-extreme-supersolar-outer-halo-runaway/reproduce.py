#!/usr/bin/env python3
"""Offline 6D phase-space & dual-potential orbit verification script."""
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
d = json.loads((HERE / "results.json").read_text())

A_G = np.array([
    [-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
    [+0.4941094278755837, -0.4448296299600112, +0.7469822444972189],
    [-0.8676661490190047, -0.1980763734312015, +0.4559837761750669],
])

def accel_pot(pos, pot="mcmillan17"):
    G = 4.4985e-12
    x, y, z = pos
    R2 = x * x + y * y
    r = max(math.sqrt(R2 + z * z), 1e-4)
    if pot == "mcmillan17":
        Mb, ab, Md, ad, bd, Mh, rh = 9.0e9, 0.60, 6.8e10, 3.00, 0.28, 7.2e11, 19.6
    else:
        Mb, ab, Md, ad, bd, Mh, rh = 5.0e9, 0.50, 6.8e10, 3.00, 0.28, 4.6e11, 16.0
    fb = -G * Mb / (r * ((r + ab) ** 2))
    B = math.sqrt(z * z + bd * bd)
    fd = -G * Md / ((R2 + (ad + B) ** 2) ** 1.5)
    m_enc = Mh * (math.log(1.0 + r / rh) - (r / rh) / (1.0 + r / rh))
    fh = -G * m_enc / (r ** 3)
    return np.array([(fb + fd + fh) * x, (fb + fd + fh) * y, (fb + fh) * z + fd * z * (ad + B) / B])

def integrate_extrema(pos0, vel_kms, pot="mcmillan17", t_back=600.0, t_fwd=180.0, dt=0.25):
    def _run(sign_v, dur):
        p = np.array(pos0, dtype=float)
        v = sign_v * np.array(vel_kms, dtype=float) / 977.792
        a = accel_pot(p, pot)
        rmin, rmax, zmax = float(np.linalg.norm(p)), float(np.linalg.norm(p)), abs(float(p[2]))
        for _ in range(int(dur / dt)):
            vh = v + 0.5 * dt * a
            p = p + dt * vh
            a = accel_pot(p, pot)
            v = vh + 0.5 * dt * a
            rn = float(np.linalg.norm(p))
            rmin = min(rmin, rn); rmax = max(rmax, rn); zmax = max(zmax, abs(float(p[2])))
        return rmin, rmax, zmax
    rb, ab, zb = _run(-1.0, t_back)
    rf, af, zf = _run(+1.0, t_fwd)
    rmin, rmax, zmax = min(rb, rf), max(ab, af), max(zb, zf)
    return rmin, rmax, zmax, (rmax - rmin) / (rmax + rmin)

ast = d["astrometry"]
sp = d["spectroscopy_and_chemistry"]
kin = d["kinematics_6d"]

plx_c = ast["parallax_raw_mas"] - ast["tentative_parallax_bias_mas"]
assert abs(plx_c - ast["parallax_corr_mas"]) < 0.001
ra, dec = math.radians(d["ra_deg"]), math.radians(d["dec_deg"])
ca, sa, cd, sd = math.cos(ra), math.sin(ra), math.cos(dec), math.sin(dec)
p_hat = np.array([-sa, ca, 0.0]); q_hat = np.array([-ca * sd, -sa * sd, cd]); r_hat = np.array([ca * cd, sa * cd, sd])
d_kpc = 1.0 / plx_c
pos = np.array([-8.122, 0.0, 0.0208]) + d_kpc * (A_G @ r_hat)
k = 4.74047 * d_kpc
vel = (A_G @ (r_hat * sp["rv_desi_kms"] + p_hat * (k * ast["pmra_mas_yr"]) + q_hat * (k * ast["pmdec_mas_yr"]))) + np.array([11.1, 245.0, 7.25])
v_gc = float(np.linalg.norm(vel))
lz = float(-(pos[0] * vel[1] - pos[1] * vel[0]))

assert abs(v_gc - kin["v_gc_kms"]) < 0.5, f"v_gc mismatch: {v_gc} vs {kin['v_gc_kms']}"
assert abs(lz - kin["Lz_astro_kpc_kms"]) < 2.0, f"Lz mismatch: {lz} vs {kin['Lz_astro_kpc_kms']}"
assert ast["ruwe"] < 1.05 and ast["ipd_frac_multi_peak"] == 0
assert abs(ast["d_plx_kpc"] - ast["d_xp_kpc"]) / ast["d_plx_kpc"] < 0.05
assert sp["feh_desi"] >= 0.15 and sp["mh_gaia_xp"] >= 0.15

for pot, key in [("mcmillan17", "orbit_mcmillan17"), ("mw2014", "orbit_mw2014")]:
    rp, ra_o, zm, ecc = integrate_extrema(pos, vel, pot)
    assert abs(rp - d[key]["r_peri_kpc"]) < 0.05, f"{pot} r_peri mismatch: {rp} vs {d[key]['r_peri_kpc']}"
    assert abs(ra_o - d[key]["r_apo_kpc"]) < 0.5, f"{pot} r_apo mismatch: {ra_o} vs {d[key]['r_apo_kpc']}"
    assert abs(ecc - d[key]["ecc"]) < 0.01

print(f"OK  {d['slug']} (Gaia DR4 {d['gaia_dr4_source_id']})")
print(f"    d_plx={d_kpc:.2f} kpc vs d_XP={ast['d_xp_kpc']} kpc | Z={pos[2]:+.2f} kpc | v_GC={v_gc:.1f} km/s ({kin['flight_direction']}) | Lz={lz:+.0f} kpc km/s")
print(f"    DESI [Fe/H]={sp['feh_desi']:+.2f} [a/Fe]={sp['alphafe_desi']:+.2f} | Gaia XP [M/H]={sp['mh_gaia_xp']:+.3f} | RVS={sp['feh_gaia_rvatm']:+.3f}")
print(f"    McMillan17: r_peri={d['orbit_mcmillan17']['r_peri_kpc']} kpc, r_apo={d['orbit_mcmillan17']['r_apo_kpc']} kpc, z_max={d['orbit_mcmillan17']['z_max_kpc']} kpc, e={d['orbit_mcmillan17']['ecc']}")
print(f"    MW2014    : r_peri={d['orbit_mw2014']['r_peri_kpc']} kpc, r_apo={d['orbit_mw2014']['r_apo_kpc']} kpc, z_max={d['orbit_mw2014']['z_max_kpc']} kpc, e={d['orbit_mw2014']['ecc']}")
