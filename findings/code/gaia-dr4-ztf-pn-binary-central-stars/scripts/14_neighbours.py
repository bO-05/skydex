"""Kill test: do Gaia DR4 neighbours within R arcsec show the candidate's period?
Downloads neighbour epoch photometry, reports GLS power at the candidate frequency and each neighbour's own top peak.

Usage: uv run python -I scripts/14_neighbours.py <source_id> <freq> <radius_arcsec> <outdir>
"""
import io, sys, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, pandas as pd, requests
import pnlib
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
sid, f0, rad, outdir = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), Path(sys.argv[4])
outdir.mkdir(parents=True, exist_ok=True)
def q(adql):
    r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}, timeout=300)
    return pd.read_csv(io.StringIO(r.text), dtype={"source_id": "int64"})
g = q(f"SELECT source_id, ra, dec FROM gaiadr4.gaia_source WHERE source_id={sid}")
ra, dec = g.ra[0], g.dec[0]
nb = q(f"SELECT source_id, phot_g_mean_mag, DISTANCE(POINT(ra,dec),POINT({ra},{dec}))*3600 AS sep FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{dec},{rad/3600})) ORDER BY sep")
ids = [int(x) for x in nb.source_id]
texts = []
for i in range(0, len(ids), 8):          # small batches: one bad id must not sink the rest
    chunk = ids[i:i + 8]
    try:
        r = requests.post("https://gea.esac.esa.int/data-server/data", data={"ID": "Gaia DR4 " + ",".join(map(str, chunk)), "RETRIEVAL_TYPE": "EPOCH_PHOTOMETRY", "DATA_STRUCTURE": "DATAMODEL_STANDARD", "FORMAT": "csv"}, timeout=600)
        if r.content[:2] == b"PK":
            with zipfile.ZipFile(io.BytesIO(r.content)) as z:
                texts += [z.read(n).decode() for n in z.namelist()]
        elif r.text.startswith("solution_id"):
            texts.append(r.text)
    except Exception:  # noqa: BLE001
        pass
for tx in texts:
    try:
        d = pd.read_csv(io.StringIO(tx), dtype={"source_id": "int64"})
    except Exception:  # noqa: BLE001
        continue
    for s, dd in d.groupby("source_id"):
        dd.to_csv(outdir / f"{s}.csv", index=False)
rows = []
for x in nb.itertuples():
    p = outdir / f"{x.source_id}.csv"
    row = dict(source_id=x.source_id, G=round(x.phot_g_mean_mag, 2), sep=round(x.sep, 2))
    if p.exists():
        t, m, e = pnlib.load_gaia(p, "g")
        row["n"] = len(t)
        if len(t) >= 20:
            fr = pnlib.freq_grid(t)
            pw = pnlib.gls_power(t, m, e, fr)
            k = np.abs(fr - f0) < 0.002
            row.update(rms=round(float(np.std(m)), 3), med_err=round(float(np.median(e)), 3), pow_at_f0=round(float(pw[k].max()), 3),
                       top_f=round(float(fr[np.nanargmax(pw)]), 5), top_pow=round(float(np.nanmax(pw)), 3))
    rows.append(row)
print(pd.DataFrame(rows).to_string(index=False))
