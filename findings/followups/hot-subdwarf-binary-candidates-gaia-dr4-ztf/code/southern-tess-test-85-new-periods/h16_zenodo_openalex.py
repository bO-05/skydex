"""Literature check by identifier: Zenodo and OpenAlex full-text search for each star's Gaia source id and SIMBAD name.
Errors are recorded as "?" and kept apart from empty answers. A known positive (Gaia DR4 5858922535341463808, Zenodo
record 24984299) is in the list and must be found.
Usage: uv run --project ../pn-binaries python -I scripts/h16_zenodo_openalex.py
"""
import time
from pathlib import Path
import pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
u = pd.read_csv(ROOT / "results/a3_candidates.csv", dtype={"source_id": "int64"}, keep_default_na=False)
def zen(q):
    for k in range(4):
        try:
            r = requests.get("https://zenodo.org/api/records", params={"q": f'"{q}"', "size": 5}, timeout=60)
            if r.status_code == 200:
                h = r.json()["hits"]["hits"]; return " || ".join(f"{x['id']}: {x['metadata']['title'][:90]}" for x in h)
            if r.status_code == 429:
                time.sleep(30)
        except Exception:  # noqa: BLE001
            pass
        time.sleep(3)
    return "?"
def oa(q):
    for k in range(4):
        try:
            r = requests.get("https://api.openalex.org/works", params={"filter": f'fulltext.search:"{q}"', "per-page": 5}, timeout=60)
            if r.status_code == 200:
                return " || ".join(f"{x.get('publication_year')}: {(x.get('title') or '')[:90]}" for x in r.json()["results"])
        except Exception:  # noqa: BLE001
            pass
        time.sleep(3)
    return "?"
rows = []
for i, r in enumerate(u.itertuples()):
    nm = r.simbad_id if r.simbad_id and not r.simbad_id.startswith("Gaia") else ""
    row = dict(source_id=r.source_id, zenodo_id=zen(str(r.source_id)), openalex_id=oa(str(r.source_id)),
               zenodo_name=zen(nm) if nm else "", openalex_name=oa(nm) if nm else "")
    rows.append(row); time.sleep(1.2)
    if i % 20 == 0:
        print(i, len(u), flush=True)
o = pd.DataFrame(rows); o.to_csv(ROOT / "results/a3_zenodo_openalex.csv", index=False)
for c in o.columns[1:]:
    print(c, "| hits:", int(((o[c] != "") & (o[c] != "?")).sum()), "| errors:", int((o[c] == "?").sum()))
