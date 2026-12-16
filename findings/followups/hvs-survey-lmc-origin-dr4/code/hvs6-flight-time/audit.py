"""HVS 6 flight-time test by Alhwyn. Run inside the Skydex repository.
Python 3.12 with numpy, astropy and (for figure.py) matplotlib.
No network requests. All input values and the parent model checksum are below.
"""
import csv
import hashlib
import itertools
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

import astropy.units as u
import numpy as np
from astropy.coordinates import SkyCoord, Galactocentric, galactocentric_frame_defaults

HERE = Path(__file__).resolve().parent
MODEL = HERE.parents[3] / 'code' / 'hvs-survey-lmc-origin-dr4'
digest = hashlib.sha256((MODEL / 'lmcmodel.py').read_bytes()).hexdigest()
if digest != 'ada2452a8712d15d531ca32af0c0457b52c4fc9dc3181172352890706a7e0e78':
    raise ValueError('Use lmcmodel.py from Skydex commit ce52e3f1525095ba0095c801bfd9fc0a5342543d')
sys.path.insert(0, str(MODEL))
from lmcmodel import Model

N = 4096
galactocentric_frame_defaults.set('v4.0')


def initial_conditions():
    # ESA Gaia DR4 / DPAC. SELECT ra, dec, pmra, pmdec, pmra_error,
    # pmdec_error, pmra_pmdec_corr FROM gaiadr4.gaia_source
    # WHERE source_id = 3867267443277880320
    ra, dec = 166.4893783623172, 9.577637586729391
    x, y = -0.06556633076965587, -0.18622647174635812
    sx, sy, rho = 0.12411973, 0.08533623, -0.12583335
    z, w, a, b, c, d = np.random.default_rng(612103).standard_normal((6, N))
    # Han et al. 2025 Table 1 distance, then Kreuzer et al. 2020 stellar
    # parameters table. Match normal deviates, with signed error scales.
    dist = np.r_[55.36 + 6.88*z, 52 + np.where(z < 0, 5, 6)*z]
    assert dist.min() > 0
    # Han et al. heliocentric RV. Add 2 km/s and 0.02 mas/yr error floors.
    rv = 609.4 + np.hypot(6.8, 2)*w
    pmra = x + sx*a + 0.02*c
    pmdec = y + sy*(rho*a + np.sqrt(1-rho**2)*b) + 0.02*d
    sky = SkyCoord(ra=ra*u.deg, dec=dec*u.deg, distance=dist*u.kpc,
                   pm_ra_cosdec=np.tile(pmra, 2)*u.mas/u.yr,
                   pm_dec=np.tile(pmdec, 2)*u.mas/u.yr,
                   radial_velocity=np.tile(rv, 2)*u.km/u.s)
    gc = sky.transform_to(Galactocentric())
    return gc.cartesian.xyz.to_value(u.kpc).T, gc.velocity.d_xyz.to_value(u.km/u.s).T


def calculate(pair):
    mw, cloud = pair
    model = Model(mw*1e12, cloud*1e11, T=400, dt=0.05)
    pos, vel = initial_conditions()
    best = np.full(2*N, np.inf)
    when = np.zeros(2*N)
    rows = []
    for t in range(1, 401):
        out, pos, vel, _ = model.integrate(pos, vel, (t-1)*20, t*20)
        encounter = out['lmc']
        changed = encounter['r'] < best
        when[changed] = -encounter['t'][changed]
        best = np.minimum(best, encounter['r'])
        for name, r, tau in zip(('Han', 'Kreuzer'), np.split(best, 2), np.split(when, 2)):
            close = r < 5
            median = round(float(np.median(tau[close])), 3) if close.sum() >= 15 else ''
            rows.append([mw, cloud, name, t, N, round(float(r.min()), 4),
                         int((r < 1).sum()), int(close.sum()), median])
    return rows


if __name__ == '__main__':
    pairs = list(itertools.product((0.8, 1.5), (1, 2)))
    with ProcessPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(calculate, pairs))
    with (HERE / 'encounters.csv').open('w', newline='') as output:
        writer = csv.writer(output, lineterminator='\n')
        writer.writerow(['mw_1e12_msun','lmc_1e11_msun','distance','lookback_myr',
                         'n','smallest_kpc','inside_1kpc','inside_5kpc','median_close_time_myr'])
        for rows in results:
            writer.writerows(rows)
            for row in rows:
                if row[3] in (103, 144, 400):
                    print(*row)
