"""Label every stage-1 star with its VSX entry (VizieR B/vsx copy, 3 arcsec).
Usage: uv run --project ../pn-binaries python -I scripts/h02_vsx.py
"""
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
t = pd.read_csv(ROOT / "results/stage1_targets.csv", dtype={"source_id": "int64"})
def vsx(r):
    for k in range(3):
        try:
            q = requests.get("https://vizier.idia.ac.za/viz-bin/asu-tsv", params={"-source": "B/vsx/vsx", "-c": f"{r.ra} {r.dec}", "-c.rs": "3", "-out.max": "3", "-out": "Name,Type,Period"}, timeout=60)
            if q.status_code == 200:
                rows = [l for l in q.text.splitlines() if l and not l.startswith("#")]
                if len(rows) > 3:
                    p = rows[3].split("\t"); return (p[0].strip(), p[1].strip(), p[2].strip())
                return ("", "", "")
        except Exception:  # noqa: BLE001
            pass
        time.sleep(3)
    return ("?", "?", "?")
with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(vsx, t.itertuples()))
t["vsx_name"], t["vsx_type"], t["vsx_period"] = zip(*res)
t.to_csv(ROOT / "results/vsx.csv", index=False)
print("stars:", len(t), "| lookup failed:", int((t.vsx_name == "?").sum()), "| in VSX:", int(((t.vsx_name != "") & (t.vsx_name != "?")).sum()), "| with a period:", int((t.vsx_period.astype(str).str.len() > 0).sum()))
