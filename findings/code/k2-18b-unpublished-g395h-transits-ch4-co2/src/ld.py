"""Quadratic limb-darkening per 0.02 um channel with ExoTiC-LD (FROZEN.md).

Usage: python src/ld.py <star> <det> <out.csv>
Stars: k218 (PHOENIX; Teff 3457 is below the stagger grid), wasp39 (stagger 3D).
Writes wave_lo,wave_hi,u1,u2 with a white-light row (wave_lo=-1).
"""
import sys, os
import numpy as np
from exotic_ld import StellarLimbDarkening

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STARS = {"k218": dict(M_H=0.12, Teff=3457, logg=4.86, ld_model="phoenix"),
         "wasp39": dict(M_H=0.0, Teff=5400, logg=4.45, ld_model="stagger")}
CHANNELS = {"nrs1": (2.87, 3.71), "nrs2": (3.82, 5.17)}
star, det, out = sys.argv[1:4]
s = StellarLimbDarkening(ld_data_path=os.path.join(ROOT, "exotic_ld_data"), verbose=0,
                         interpolate_type="trilinear", **STARS[star])
lo, hi = CHANNELS[det]
edges = np.linspace(lo, hi, int(round((hi - lo) / 0.02)) + 1)
rows = []
u1, u2 = s.compute_quadratic_ld_coeffs([lo * 1e4, hi * 1e4], "JWST_NIRSpec_G395H")
rows.append([-1, -1, u1, u2])
for a, b in zip(edges[:-1], edges[1:]):
    u1, u2 = s.compute_quadratic_ld_coeffs([a * 1e4, b * 1e4], "JWST_NIRSpec_G395H")
    rows.append([a, b, u1, u2])
np.savetxt(out, np.array(rows), delimiter=",", fmt="%.6g", header="wave_lo,wave_hi,u1,u2", comments="")
print("wrote", out, len(rows) - 1, "channels; white u =", rows[0][2:])
