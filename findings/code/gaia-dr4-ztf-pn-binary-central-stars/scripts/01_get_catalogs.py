"""Fetch the central-star catalogue (Chornay & Walton 2021, Gaia EDR3) from VizieR TAP
and parse the public list of known binary central stars (D. Jones) saved as HTML.

Usage: uv run python -I scripts/01_get_catalogs.py data/catalogs data/web/bcspn.html
"""
import io
import sys
from pathlib import Path

import pandas as pd
import pyvo

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

tap = pyvo.dal.TAPService("https://tapvizier.cds.unistra.fr/TAPVizieR/tap")
tabs = tap.search(
    "SELECT table_name FROM TAP_SCHEMA.tables WHERE table_name LIKE 'J/A+A/656/A110%'"
).to_table()
print(tabs)
for name in tabs["table_name"]:
    t = tap.search(f'SELECT * FROM "{name}"', maxrec=200000).to_table()
    fn = out / (str(name).replace("/", "_").replace("+", "") + ".csv")
    t.to_pandas().to_csv(fn, index=False)
    print(name, len(t), t.colnames)

if len(sys.argv) > 2:
    html = Path(sys.argv[2]).read_text(encoding="utf-8", errors="replace")
    dfs = pd.read_html(io.StringIO(html))
    for i, d in enumerate(dfs):
        print(i, d.shape, list(d.columns)[:8])
        d.to_csv(out / f"jones_bcspn_{i}.csv", index=False)
