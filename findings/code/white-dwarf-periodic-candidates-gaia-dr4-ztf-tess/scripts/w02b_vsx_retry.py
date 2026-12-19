"""Retry the VSX lookups that failed in w02_vsx.py; rewrites results/vsx.csv.
Usage: uv run --project ../pn-binaries python -I scripts/w02b_vsx_retry.py
"""
import time
from pathlib import Path
import pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
t = pd.read_csv(ROOT / "results/vsx.csv", dtype={"source_id": "int64"}, keep_default_na=False)
def vsx(ra, dec):
    for k in range(5):
        try:
            q = requests.get("https://vizier.idia.ac.za/viz-bin/asu-tsv", params={"-source": "B/vsx/vsx", "-c": f"{ra} {dec}", "-c.rs": "3", "-out.max": "3", "-out": "Name,Type,Period"}, timeout=120)
            if q.status_code == 200:
                rows = [l for l in q.text.splitlines() if l and not l.startswith("#")]
                if len(rows) > 3:
                    p = rows[3].split("\t"); return (p[0].strip(), p[1].strip(), p[2].strip())
                return ("", "", "")
        except Exception:  # noqa: BLE001
            pass
        time.sleep(5 * (k + 1))
    return ("?", "?", "?")
for i in t.index[t.vsx_name == "?"]:
    t.loc[i, ["vsx_name", "vsx_type", "vsx_period"]] = vsx(t.at[i, "ra"], t.at[i, "dec"])
t.to_csv(ROOT / "results/vsx.csv", index=False)
print("stars:", len(t), "| lookup failed:", int((t.vsx_name == "?").sum()), "| in VSX:", int(((t.vsx_name != "") & (t.vsx_name != "?")).sum()), "| with a period:", int((t.vsx_period.astype(str).str.len() > 1).sum()))
