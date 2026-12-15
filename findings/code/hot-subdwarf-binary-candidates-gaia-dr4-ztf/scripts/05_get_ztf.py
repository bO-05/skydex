"""Download ZTF public data-release light curves through the SNAD mirror (db.ztf.snad.space).

The IRSA light-curve service hung on many positions on 2026-12-14, so the same
data-release light curves are read from SNAD instead. SNAD serves only good
observations (catflags == 0).

Usage: uv run python -I scripts/05_get_ztf.py <csv> <idcol> <racol> <deccol> <outdir> [radius_arcsec] [threads]
Writes <id>.csv with columns oid,filtercode,fieldid,rcid,ra,dec,mjd,hjd,mag,magerr,catflags
(hjd holds the barycentric date BJD_TDB, computed here) or <id>.none when empty.
"""
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import astropy.units as u
import numpy as np
import pandas as pd
import requests
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time

URL = "https://db.ztf.snad.space/api/v3/data/latest/circle/full/json"
PALOMAR = EarthLocation.from_geodetic(-116.8650 * u.deg, 33.3563 * u.deg, 1712 * u.m)

src, idcol, racol, deccol, outdir = sys.argv[1:6]
radius = float(sys.argv[6]) if len(sys.argv) > 6 else 1.5
threads = int(sys.argv[7]) if len(sys.argv) > 7 else 4
outdir = Path(outdir)
outdir.mkdir(parents=True, exist_ok=True)
t = pd.read_csv(src, dtype={idcol: "Int64"})
t = t[t[idcol].notna() & (t[deccol] > -31.0)]
jobs = [(int(r[idcol]), float(r[racol]), float(r[deccol])) for _, r in t.iterrows()]
jobs = [j for j in jobs if not (outdir / f"{j[0]}.csv").exists() and not (outdir / f"{j[0]}.none").exists()]
print("todo", len(jobs), flush=True)


def fetch(job):
    sid, ra, dec = job
    params = {"ra": f"{ra:.7f}", "dec": f"{dec:.7f}", "radius_arcsec": f"{radius}"}
    for k in range(4):
        try:
            r = requests.get(URL, params=params, timeout=120)
            if r.status_code == 200:
                js = r.json()
                rows = []
                for oid, o in js.items():
                    meta = o["meta"]
                    for p in o["lc"]:
                        rows.append(
                            (oid, meta["filter"], meta["fieldid"], meta["rcid"], meta["coord"]["ra"],
                             meta["coord"]["dec"], p["mjd"], p["mag"], p["magerr"])
                        )
                if not rows:
                    (outdir / f"{sid}.none").write_text("")
                    return sid, 0
                df = pd.DataFrame(rows, columns=["oid", "filtercode", "fieldid", "rcid", "ra", "dec", "mjd", "mag", "magerr"])
                tt = Time(df["mjd"].to_numpy(float), format="mjd", scale="utc", location=PALOMAR)
                ltt = tt.light_travel_time(SkyCoord(ra * u.deg, dec * u.deg), kind="barycentric")
                df["hjd"] = (tt.tdb + ltt).jd
                df["catflags"] = 0
                df.to_csv(outdir / f"{sid}.csv", index=False)
                return sid, len(df)
        except Exception as e:  # noqa: BLE001
            err = str(e)
        time.sleep(5 * (k + 1))
    return sid, -1


done = 0
with ThreadPoolExecutor(threads) as ex:
    for sid, n in ex.map(fetch, jobs):
        done += 1
        if done % 100 == 0 or n < 0:
            print(done, sid, n, flush=True)
print("finished", flush=True)
