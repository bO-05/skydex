"""Parse D. Jones's HTML list of known binary central stars into CSV.
Usage: uv run python -I scripts/02_parse_known.py data/web/bcspn.html data/catalogs
"""
import io, sys
from pathlib import Path
import pandas as pd
html = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
out = Path(sys.argv[2])
dfs = pd.read_html(io.StringIO(html))
for i, d in enumerate(dfs):
    print(i, d.shape, list(d.columns)[:10])
    print(d.head(4).to_string())
    d.to_csv(out / f"jones_bcspn_{i}.csv", index=False)
