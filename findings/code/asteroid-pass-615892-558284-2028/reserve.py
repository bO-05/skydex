# Copyright (c) 2026 Mars Projects LLC.
"""A check of SBDB #13 and #31 on astrometry later than each last_obs.

The target comes from the saved 10-day Horizons barycentric vectors. The
observer uses ERFA's analytical Earth and an approximate, fixed station.
Run in the job root. This diagnostic does not fit or adjust any coordinates.
"""

import datetime as dt
import json
import os
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"

import erfa
import numpy as np

AU = 149597870.7  # km
DAY = 86400.
C = 299792.458  # km/s
# Approximate east longitude, geodetic latitude in degrees, height in m.
# O18 tentatively associated with the Lenghu area. No station table supplied.
SITES = {"X05": (-70.7494, -30.2452, 2660.), "O18": (93.9, 38.61, 4200.)}


def position(table, jd):
    """Degree-8 local Lagrange interpolation on regularly spaced times."""
    i = round((jd - table[0, 0]) / 10)
    assert 4 <= i < len(table) - 4
    sample = table[i - 4:i + 5]
    j = np.arange(9)
    weights = ((jd - sample[:, 0]) / 10)[None, :] / (j[:, None] - j + np.eye(9))
    np.fill_diagonal(weights, 1)
    return np.prod(weights, axis=1) @ sample[:, 1:]


def offset(table, row, shift):
    """Computed minus catalogued on local east and north axes, arcseconds."""
    moment = dt.datetime.fromisoformat(row["obstime"]) + dt.timedelta(hours=shift)
    utc = 2440587.5 + moment.timestamp() / DAY
    tai = erfa.utctai(utc, 0.)
    tt = sum(erfa.taitt(*tai))
    tdb = tt + erfa.dtdb(tt, 0., 0., 0., 0., 0.) / DAY
    earth = erfa.epv00(tdb, 0.)[1]["p"] * AU
    lon, lat, h = SITES[row["stn"]]
    site = erfa.gd2gc(1, np.deg2rad(lon), np.deg2rad(lat), h) / 1000
    rot = erfa.c2t06a(tt, 0., utc, 0., 0., 0.)  # UT1 ≈ UTC, no polar motion
    observer = earth + rot.T @ site
    emission = tdb
    for _ in range(4):
        direction = position(table, emission) - observer
        r = np.linalg.norm(direction)
        emission = tdb - r / (C * DAY)
    ra, dec = np.deg2rad([float(row["ra"]), float(row["dec"])])
    east = np.array([-np.sin(ra), np.cos(ra), 0.])
    north = np.cross(erfa.s2c(ra, dec), east)
    return np.rad2deg(np.array([east, north]) @ (direction / r)) * 3600


def check(verbose=True):
    results = {}
    for num in ("615892", "558284"):
        orbit = json.loads(Path(f"in/sbdb/{num}.json").read_bytes())["orbit"]
        rows = json.loads(Path(f"in/mpc/{num}_obs.json").read_bytes())[0]["ADES_DF"]
        assert len(rows) == len({r["obsid"] for r in rows})
        assert all(r["permid"] == num and r["Obstype"] == "optical" for r in rows)
        hold = [r for r in rows if r["obstime"][:10] > orbit["last_obs"]]
        text = Path(f"in/hz/pair_{num}.txt").read_text(encoding="utf8")
        assert f"source: JPL#{orbit['orbit_id']}" in text
        assert "Solar System Barycenter" in text and "KM-S" in text and "ICRF" in text
        records = text.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
        table = np.array([[float(row.split(",")[k]) for k in (0, 2, 3, 4)] for row in records])
        assert np.all(np.diff(table[:, 0]) == 10)
        values = np.array([[offset(table, r, h) for h in (0, 1)] for r in hold])
        separations = np.linalg.norm(values, axis=2)
        counts = (separations < 1).sum(axis=0)
        results[num] = {
            "n": len(rows), "later": len(hold),
            "max": float(max(separations[:, 0])),
            "min_control": float(min(separations[:, 1])),
            "matches": counts.tolist()
        }
        if verbose:
            print(num, orbit["last_obs"], results[num])
            print("UTC station, east and north, radial, radial at +1 h (arcsec)")
            for row, pair, dist in zip(hold, values, separations):
                print(row["obstime"], row["stn"], *(f"{x:8.3f}" for x in (*pair[0], *dist)))
    return results


if __name__ == "__main__":
    check()
