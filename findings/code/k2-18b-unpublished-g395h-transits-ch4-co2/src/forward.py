"""petitRADTRANS forward model for K2-18 b (FROZEN.md retrieval model).

Isothermal, free chemistry (log VMR of H2O, CH4, CO2, CO, NH3; no DMS opacity in pRT c-k), H2/He fill (He/H2 = 0.17),
grey opaque cloud top, correlated-k opacities (R=1000), binned to our 0.02 um channels.
"""
import os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from petitRADTRANS.config import petitradtrans_config_parser as cfg
cfg.set_input_data_path(os.path.join(ROOT, "prt_input"))
from petitRADTRANS.radtrans import Radtrans

RSUN, REARTH, MEARTH, G = 6.957e10, 6.371e8, 5.972e27, 6.674e-8
K218 = dict(Rs=0.4445 * RSUN, Rp=2.610 * REARTH, Mp=8.63 * MEARTH)
# pRT isotopologue names; DMS has no pRT correlated-k table, so it is not in the retrieval (FROZEN change 4).
PRT = {"H2O": "1H2-16O", "CH4": "12C-1H4", "CO2": "12C-16O2", "CO": "12C-16O", "NH3": "14N-1H3"}
SPECIES = list(PRT)
MMW = dict(H2O=18.015, CH4=16.04, CO2=44.01, CO=28.01, NH3=17.03, H2=2.016, He=4.0026)


class Model:
    def __init__(self, species=SPECIES, wl=(2.85, 5.2), npress=80):
        self.species = species
        self.p = np.logspace(-6, 2, npress)
        self.rt = Radtrans(pressures=self.p, line_species=[PRT[x] for x in species], rayleigh_species=["H2", "He"],
                           gas_continuum_contributors=["H2--H2", "H2--He"],
                           wavelength_boundaries=list(wl), line_opacity_mode="c-k")
        self.g = G * K218["Mp"] / K218["Rp"] ** 2

    def spectrum(self, logvmr, T=300.0, logpc=0.0, rp_ref=None):
        """logvmr: dict species -> log10 VMR. Returns (wavelength um, depth ppm)."""
        vmr = {s: 10 ** logvmr.get(s, -12) for s in self.species}
        rest = max(1 - sum(vmr.values()), 1e-6)
        vmr["H2"] = rest / 1.17; vmr["He"] = rest * 0.17 / 1.17
        mu = sum(v * MMW[k] for k, v in vmr.items())
        n = len(self.p)
        mf = {(PRT.get(k, k)): np.full(n, v * MMW[k] / mu) for k, v in vmr.items()}
        T = np.full(n, T)
        wl, r, _ = self.rt.calculate_transit_radii(
            temperatures=T, mass_fractions=mf, mean_molar_masses=np.full(n, mu),
            reference_gravity=self.g, reference_pressure=0.1,
            planet_radius=rp_ref or K218["Rp"], opaque_cloud_top_pressure=10 ** logpc)
        return wl * 1e4, (r / K218["Rs"]) ** 2 * 1e6     # cm -> um

    @staticmethod
    def bin(wl, depth, lo, hi):
        return np.array([np.mean(depth[(wl >= a) & (wl < b)]) for a, b in zip(lo, hi)])


if __name__ == "__main__":
    m = Model()
    wl, d = m.spectrum({"H2O": -2, "CH4": -2, "CO2": -2.5, "CO": -8, "NH3": -9}, T=300, logpc=-1)
    print("ok", wl.min(), wl.max(), len(wl), "depth range ppm", d.min().round(), d.max().round())
