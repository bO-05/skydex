"""Extra novelty checks for screen passes not in VSX: Gaia DR3 variability tables, hot-subdwarf binary lists on VizieR,
the known-hot-subdwarf table of Culpan et al., and Skydex.
Usage: uv run --project ../pn-binaries python -I scripts/h03_novelty.py
"""
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
n = pd.read_csv(ROOT / "results/candidates.csv", dtype={"source_id": "int64"}, keep_default_na=False)[["source_id", "ra", "dec"]].copy()   # the Tier A stars not in VSX
CATS = {"gaia_dr3_classifier": "I/358/vclassre", "gaia_dr3_eb": "I/358/veb", "ztf_periodic_chen2020": "J/ApJS/249/18", "tess_eb_prsa2022": "J/ApJS/258/16",
        "schaffenroth2022_tess_sdb": "J/A+A/666/A182", "barlow2022_sdb": "J/ApJ/928/20", "culpan_known_hsd": "J/A+A/662/A40/knownhsd"}
def q(cat, ra, dec):
    for k in range(2):
        try:
            r = requests.get("https://vizier.idia.ac.za/viz-bin/asu-tsv", params={"-source": cat, "-c": f"{ra} {dec}", "-c.rs": "3", "-out.max": "2"}, timeout=20)
            if r.status_code == 200:
                rows = [l for l in r.text.splitlines() if l and not l.startswith("#")]
                return "|".join(x.strip() for x in rows[3].split("\t")[:9])[:160] if len(rows) > 3 else ""
        except Exception:  # noqa: BLE001
            pass
        time.sleep(2)
    return "?"
def one(r):
    return {k: q(c, r.ra, r.dec) for k, c in CATS.items()}
res = []
with ThreadPoolExecutor(4) as ex:
    for i, x in enumerate(ex.map(one, n.itertuples())):
        res.append(x)
        if i % 20 == 0:
            print("novelty", i, len(n), flush=True)
for k in CATS:
    n[k] = [x[k] for x in res]
sky = open(ROOT.parent / "pn-binaries/data/web/llms_3.txt", encoding="utf-8", errors="replace").read()
n["on_skydex"] = n.source_id.map(lambda s: str(s) in sky)
n.to_csv(ROOT / "results/novelty.csv", index=False)
print("stars:", len(n))
for k in list(CATS) + ["on_skydex"]:
    col = n[k]
    print(f"  {k}: hits {int(((col != '') & (col != '?') & (col != False)).sum())}, failed {int((col == '?').sum())}")
