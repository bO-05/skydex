"""Second novelty pass: the VizieR copy of VSX turned out to lack entries of the ZTF periodic catalogue (Chen et al. 2020)
and the ATLAS variable list (Heinze et al. 2018), so both are queried directly for every Tier A star not in VSX.
Usage: uv run --project ../pn-binaries python -I scripts/h03c_ztf_atlas.py
"""
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
c = pd.read_csv(ROOT / "results/candidates.csv", dtype={"source_id": "int64"})[["source_id", "ra", "dec"]]
def q(cat, out, ra, dec):
    for k in range(4):
        try:
            r = requests.get("https://vizier.idia.ac.za/viz-bin/asu-tsv", params={"-source": cat, "-c": f"{ra} {dec}", "-c.rs": "3", "-out.max": "2", "-out": out}, timeout=45)
            if r.status_code == 200 and "#" in r.text[:5]:
                lines = r.text.splitlines()
                # data rows follow a line of dashes; a units line may be blank, so do not count lines
                hits = [lines[i + 1] for i, l in enumerate(lines[:-1]) if l.startswith("---") and lines[i + 1].strip() and not lines[i + 1].startswith("#")]
                return "|".join(x.strip() for x in hits[0].split("\t")) if hits else ""
        except Exception:  # noqa: BLE001
            pass
        time.sleep(3)
    return "?"
def one(r):
    return (q("J/ApJS/249/18", "ID,Per", r.ra, r.dec), q("J/AJ/156/241/table4", "ATOID,ls-Pday,Class", r.ra, r.dec))
res = []
with ThreadPoolExecutor(4) as ex:
    for i, x in enumerate(ex.map(one, c.itertuples())):
        res.append(x)
        if i % 20 == 0:
            print("done", i, len(c), flush=True)
c["ztf_chen2020"], c["atlas_heinze2018"] = zip(*res)
c.to_csv(ROOT / "results/ztf_atlas.csv", index=False)
print("ZTF Chen 2020: hits", int(((c.ztf_chen2020 != "") & (c.ztf_chen2020 != "?")).sum()), "failed", int((c.ztf_chen2020 == "?").sum()),
      "| ATLAS: hits", int(((c.atlas_heinze2018 != "") & (c.atlas_heinze2018 != "?")).sum()), "failed", int((c.atlas_heinze2018 == "?").sum()))
