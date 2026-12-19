"""Download MAST rateints for one JWST TSO visit into data/<visit>/.
Usage: python src/download.py jw01366-o003 [RATEINTS]"""
import sys, os
from astroquery.mast import Observations
visit = sys.argv[1]; sub = sys.argv[2] if len(sys.argv) > 2 else "RATEINTS"
prop = visit[2:7].lstrip("0")
obs = Observations.query_criteria(obs_collection="JWST", proposal_id=prop)
obs = obs[[str(o).startswith(visit) and "g395h" in str(o) and "_t0" in str(o) for o in obs["obs_id"]]]
assert len(obs) == 1, obs["obs_id"]
prods = Observations.get_product_list(obs)
prods = Observations.filter_products(prods, productSubGroupDescription=sub)
prods = prods[["_02101_" not in str(f) for f in prods["productFilename"]]]  # skip target acquisition
print(f"{visit}: {len(prods)} files, {sum(prods['size'])/1e9:.2f} GB")
out = os.path.join("data", visit); os.makedirs(out, exist_ok=True)
Observations.download_products(prods, download_dir=out, flat=True)
print("done", visit)
