"""Retry the OpenAlex lookups that errored in h16 (rate limit), slowly. Rewrites results/a3_zenodo_openalex.csv.
Usage: uv run --project ../pn-binaries python -I scripts/h16b_openalex_retry.py
"""
import time
from pathlib import Path
import pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
o = pd.read_csv(ROOT / "results/a3_zenodo_openalex.csv", dtype={"source_id": "int64"}, keep_default_na=False)
u = pd.read_csv(ROOT / "results/a3_candidates.csv", dtype={"source_id": "int64"}, keep_default_na=False).set_index("source_id")
def oa(q):
    for k in range(6):
        try:
            r = requests.get("https://api.openalex.org/works", params={"filter": f'fulltext.search:"{q}"', "per-page": 5}, timeout=60)
            if r.status_code == 200:
                return " || ".join(f"{x.get('publication_year')}: {(x.get('title') or '')[:90]}" for x in r.json()["results"])
            last = r.status_code
        except Exception as e:  # noqa: BLE001
            last = str(e)[:60]
        time.sleep(10 * (k + 1))
    print("fail", q, last, flush=True)
    return "?"
for i in o.index:
    if o.at[i, "openalex_id"] == "?":
        o.at[i, "openalex_id"] = oa(str(o.at[i, "source_id"])); time.sleep(2)
    if o.at[i, "openalex_name"] == "?":
        o.at[i, "openalex_name"] = oa(u.at[o.at[i, "source_id"], "simbad_id"]); time.sleep(2)
o.to_csv(ROOT / "results/a3_zenodo_openalex.csv", index=False)
for c in o.columns[1:]:
    print(c, "| hits:", int(((o[c] != "") & (o[c] != "?")).sum()), "| errors:", int((o[c] == "?").sum()))
