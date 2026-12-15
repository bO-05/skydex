"""(a) Cross-match D. Jones's known-binary tables to the target list.
(b) Pick one field comparison star per target from Gaia DR4.

Usage: uv run python -I scripts/07_known_and_controls.py data/catalogs
"""
import io
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import astropy.units as u
import numpy as np
import pandas as pd
import requests
from astropy.coordinates import SkyCoord

cdir = Path(sys.argv[1])
tg = pd.read_csv(cdir / "targets.csv", dtype={"source_id": "Int64", "GaiaEDR3": "Int64"})

# ---------- (a) known binaries
labels = {0: "close_binary", 1: "extragalactic", 2: "composite", 3: "pre_PN", 4: "long_period",
          5: "IR_excess", 6: "visual", 7: "possible_PN", 8: "triple", 9: "chance_MS_binary", 10: "non_detection"}
rows = []
for i, lab in labels.items():
    d = pd.read_csv(cdir / f"jones_bcspn_{i}.csv")
    pcol = next((c for c in d.columns if "eriod" in c and "econdary" not in c and "otation" not in c), None)
    for _, r in d.iterrows():
        try:
            c = SkyCoord(str(r["RA"]).strip(), str(r["Dec"]).strip(), unit=(u.hourangle, u.deg))
        except Exception:  # noqa: BLE001
            continue
        rows.append(dict(table=lab, name=str(r["PN"]).strip(), ra=c.ra.deg, dec=c.dec.deg,
                         period=str(r[pcol]).strip() if pcol else "",
                         ref=str(r.get("References", r.get("Reference", ""))).strip()))
kn = pd.DataFrame(rows)
kn["period_d"] = pd.to_numeric(kn["period"].str.replace("~", "").str.replace("?", ""), errors="coerce")
ok = tg["ra"].notna()
tc = SkyCoord(tg.loc[ok, "ra"].to_numpy() * u.deg, tg.loc[ok, "dec"].to_numpy() * u.deg)
# also match on the nebula position: literature coordinates are often the nebula centre
pc = SkyCoord(tg.loc[ok, "pnRAdeg"].to_numpy() * u.deg, tg.loc[ok, "pnDEdeg"].to_numpy() * u.deg)
kc = SkyCoord(kn.ra.to_numpy() * u.deg, kn.dec.to_numpy() * u.deg)
i1, d1, _ = kc.match_to_catalog_sky(tc)
i2, d2, _ = kc.match_to_catalog_sky(pc)
use2 = d2 < d1
idx = np.where(use2, i2, i1)
sep = np.where(use2, d2.arcsec, d1.arcsec)
sub = tg.loc[ok].reset_index(drop=True)
kn["sep_arcsec"] = sep
kn["source_id"] = sub.loc[idx, "source_id"].to_numpy()
kn["PNG"] = sub.loc[idx, "PNG"].to_numpy()
kn["cat_name"] = sub.loc[idx, "Name"].to_numpy()
kn["matched"] = kn.sep_arcsec < 10
kn.to_csv(cdir / "known.csv", index=False)
print(kn.groupby("table").matched.agg(["size", "sum"]))

# ---------- (b) field comparison stars
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"


def ctrl(row):
    sid, ra, dec, g = row
    q = f"""SELECT TOP 1 source_id, ra, dec, phot_g_mean_mag, bp_rp,
            DISTANCE(POINT(ra, dec), POINT({ra}, {dec})) AS d
            FROM gaiadr4.gaia_source
            WHERE 1 = CONTAINS(POINT(ra, dec), CIRCLE({ra}, {dec}, {120 / 3600}))
              AND phot_g_mean_mag BETWEEN {g - 0.5} AND {g + 0.5}
              AND DISTANCE(POINT(ra, dec), POINT({ra}, {dec})) > {20 / 3600}
            ORDER BY d ASC"""
    for k in range(4):
        try:
            r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=120)
            if r.status_code == 200 and r.text.startswith("source_id"):
                d = pd.read_csv(io.StringIO(r.text), dtype={"source_id": "int64"})
                if len(d) == 0:
                    return None
                x = d.iloc[0].to_dict()
                x["source_id"] = int(d["source_id"].iloc[0])  # keep the integer: a mixed-type row is cast to float
                x["target_source_id"] = sid
                return x
        except Exception:  # noqa: BLE001
            pass
        time.sleep(3 * (k + 1))
    return dict(target_source_id=sid, source_id=-1)


sel = tg[tg.source_id.notna() & tg.phot_g_mean_mag.notna()]
jobs = [(int(r.source_id), float(r.ra), float(r.dec), float(r.phot_g_mean_mag)) for r in sel.itertuples()]
out = []
with ThreadPoolExecutor(4) as ex:
    for k, x in enumerate(ex.map(ctrl, jobs)):
        if x is not None:
            out.append(x)
        if k % 200 == 0:
            print(k, len(jobs), flush=True)
c = pd.DataFrame(out)
c["source_id"] = c["source_id"].astype("int64")
c["target_source_id"] = c["target_source_id"].astype("int64")
print("controls", len(c), "failed", (c.source_id < 0).sum())
c[c.source_id > 0].to_csv(cdir / "controls.csv", index=False)
