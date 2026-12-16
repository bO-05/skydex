"""SIMBAD object type for each candidate (Harvard mirror), and a fresh Skydex index check by Gaia id.
Usage: uv run --project ../pn-binaries python -I scripts/h03d_simbad.py
"""
import io, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
c = pd.read_csv(ROOT / "results/candidates_novelty.csv", dtype={"source_id": "int64"}, keep_default_na=False)
def sim(r):
    q = f"SELECT TOP 1 main_id, otype, nbref FROM basic WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {r.ra}, {r.dec}, {3/3600}))"
    for k in range(3):
        try:
            x = requests.post("https://simbad.harvard.edu/simbad/sim-tap/sync", data={"request": "doQuery", "lang": "adql", "format": "csv", "query": q}, timeout=30)
            if x.status_code == 200:
                d = pd.read_csv(io.StringIO(x.text)); return (str(d.main_id[0]), str(d.otype[0]), int(d.nbref[0])) if len(d) else ("", "", 0)
        except Exception:  # noqa: BLE001
            pass
        time.sleep(2)
    return ("?", "?", -1)
with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(sim, c.itertuples()))
c["simbad_id"], c["simbad_otype"], c["simbad_nbref"] = zip(*res)
sky = requests.get("https://skydex.org/llms.txt", headers={"User-Agent": "Mozilla/5.0"}, timeout=60).text
(ROOT / "results/skydex_llms.txt").write_text(sky, encoding="utf-8")
c["on_skydex"] = c.source_id.map(lambda s: str(s) in sky)
c.to_csv(ROOT / "results/candidates_novelty.csv", index=False)
print("SIMBAD failed:", int((c.simbad_id == "?").sum()), "| types:", c.simbad_otype.value_counts().to_dict(), "| on Skydex:", int(c.on_skydex.sum()))
