"""SIMBAD (Harvard mirror) lookup by position: identifiers, object type, references.
Usage: uv run python -I scripts/10_simbad.py "name,ra,dec" ...   [prints to stdout]
"""
import io, sys
import pandas as pd, requests
TAP = "https://simbad.harvard.edu/simbad/sim-tap/sync"
def q(adql):
    r = requests.post(TAP, data={"request": "doQuery", "lang": "adql", "format": "csv", "query": adql}, timeout=120)
    r.raise_for_status()
    return pd.read_csv(io.StringIO(r.text))
for arg in sys.argv[1:]:
    name, ra, dec = arg.split(",")
    b = q(f"SELECT oid, main_id, otype, ra, dec, DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra}, {dec}))*3600 AS sep FROM basic WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {15/3600})) ORDER BY sep")
    print("=====", name, ra, dec)
    print(b.to_string(index=False))
    for oid in b.oid.tolist()[:3]:
        ids = q(f"SELECT id FROM ident WHERE oidref={oid}")
        print("  ids:", "; ".join(ids.id.astype(str)))
        refs = q(f"SELECT bibcode, title FROM ref JOIN has_ref ON oidbibref = oidbib WHERE oidref = {oid} ORDER BY bibcode DESC")
        print(f"  refs: {len(refs)}")
        for x in refs.head(25).itertuples():
            print("   ", x.bibcode, str(x.title)[:110])
