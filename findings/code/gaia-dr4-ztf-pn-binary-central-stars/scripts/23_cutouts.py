"""Fetch Pan-STARRS1 colour cutouts (i,r,g -> R,G,B) centred on each candidate. North up, east left.
Usage: uv run python -I scripts/23_cutouts.py <outdir> "name,ra,dec" ...
"""
import sys
from pathlib import Path
import requests
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
for arg in sys.argv[2:]:
    name, ra, dec = arg.split(",")
    r = requests.get("https://ps1images.stsci.edu/cgi-bin/ps1filenames.py", params={"ra": ra, "dec": dec, "filters": "gri"}, timeout=120)
    rows = [l.split() for l in r.text.strip().splitlines()[1:]]
    fn = {x[4]: x[7] for x in rows}
    if not all(k in fn for k in "gri"):
        print(name, "missing filters", list(fn)); continue
    url = "https://ps1images.stsci.edu/cgi-bin/fitscut.cgi"
    q = requests.get(url, params={"ra": ra, "dec": dec, "size": 240, "format": "jpg", "red": fn["i"], "green": fn["r"], "blue": fn["g"], "autoscale": 99.5}, timeout=180)
    p = out / f"{name.replace(' ', '_')}_ps1_gri_60arcsec.jpg"
    p.write_bytes(q.content); print(name, len(q.content), p)
