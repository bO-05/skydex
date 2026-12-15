"""Repair control-star ids that were rounded through float64 (bug in 07): recover the true
Gaia DR4 source_id by id range plus position, rename the ZTF files to the true ids.

Usage: uv run python -I scripts/07b_fix_control_ids.py data/catalogs/controls.csv data/ztf_ctrl
"""
import io, os, sys, time
from pathlib import Path
import numpy as np, pandas as pd, requests
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
src, zdir = sys.argv[1], Path(sys.argv[2])
c = pd.read_csv(src, dtype={"source_id": "int64", "target_source_id": "int64"})
if "rounded_id" in c.columns:
    raise SystemExit("already fixed")
parts = []
for i in range(0, len(c), 40):
    ch = c.iloc[i:i + 40]
    cond = " OR ".join(f"(source_id BETWEEN {int(s) - 2048} AND {int(s) + 2048})" for s in ch.source_id)
    q = f"SELECT source_id, ra, dec, phot_g_mean_mag FROM gaiadr4.gaia_source WHERE {cond}"
    for k in range(4):
        r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=300)
        if r.status_code == 200 and r.text.startswith("source_id"):
            parts.append(pd.read_csv(io.StringIO(r.text), dtype={"source_id": "int64"}))
            break
        time.sleep(5)
    print(i, len(parts[-1]) if parts else 0, flush=True)
g = pd.concat(parts, ignore_index=True)
true_ids = []
for r in c.itertuples():
    d = np.hypot((g.ra - r.ra) * np.cos(np.deg2rad(r.dec)), g.dec - r.dec) * 3600
    j = int(d.idxmin())
    true_ids.append(int(g.source_id[j]) if d[j] < 0.05 and abs(g.phot_g_mean_mag[j] - r.phot_g_mean_mag) < 0.01 else -1)
c["rounded_id"] = c["source_id"]
c["source_id"] = np.array(true_ids, dtype="int64")
print("recovered", (c.source_id > 0).sum(), "of", len(c), "| changed", (c.source_id != c.rounded_id).sum())
c = c[c.source_id > 0]
c.to_csv(src, index=False)
n = 0
for r in c.itertuples():
    for ext in (".csv", ".none"):
        old, new = zdir / f"{r.rounded_id}{ext}", zdir / f"{r.source_id}{ext}"
        if old.exists() and old != new:
            os.replace(old, new); n += 1
print("renamed ZTF files", n)
