"""Literature check: cone search (3 arcsec) of each TESS-confirmed star in the VizieR copies of variable-star and
hot-subdwarf variability catalogues. Raw answers are cached in data/vizier_lit/<source_id>.tsv; a failed request leaves
no cache file and is counted apart from an empty answer.
Usage: uv run --project ../pn-binaries python -I scripts/h15_vizier_lit.py [threads]
"""
import sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
CATS = ["B/vsx/vsx", "B/gcvs", "J/MNRAS/499/5508", "J/MNRAS/519/2486", "J/ApJ/928/20", "J/A+A/693/A268", "J/A+A/691/A223",
        "J/A+A/704/A317", "J/MNRAS/522/29", "J/ApJS/279/50", "J/AJ/168/83", "J/ApJS/276/57", "J/ApJS/268/4", "II/366",
        "J/MNRAS/519/5271", "J/AJ/156/241", "J/A+A/674/A22", "J/A+A/648/A44", "J/A+A/707/A6", "J/A+A/686/A25", "J/A+A/650/A205",
        "J/MNRAS/503/3975", "J/ApJS/237/28", "J/ApJS/258/16", "J/A+A/666/A182", "J/MNRAS/469/3688", "J/A+A/652/A120", "J/A+A/691/A242", "J/ApJS/249/18", "J/A+A/699/A153"]
out = ROOT / "data/vizier_lit"; out.mkdir(exist_ok=True)
u = pd.read_csv(ROOT / "results/a3_candidates.csv", dtype={"source_id": "int64"})
def one(r):
    fn = out / f"{r.source_id}.tsv"
    if fn.exists():
        return
    for k in range(4):
        try:
            x = requests.get("https://vizier.idia.ac.za/viz-bin/asu-tsv", params={"-source": ",".join(CATS), "-c": f"{r.ra} {r.dec}", "-c.rs": "3", "-out.max": "3", "-out.all": ""}, timeout=300)
            if x.status_code == 200 and x.text.startswith("#"):
                fn.write_text(x.text, encoding="utf-8"); return
        except Exception:  # noqa: BLE001
            pass
        time.sleep(5)
    print("FAILED", r.source_id, flush=True)
with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 3) as ex:
    list(ex.map(one, u.itertuples()))
rows = []
for r in u.itertuples():
    fn = out / f"{r.source_id}.tsv"
    if not fn.exists():
        rows.append(dict(source_id=r.source_id, vizier="?")); continue
    L = fn.read_text(encoding="utf-8").splitlines(); hits = []; name = None; i = 0
    while i < len(L):
        if L[i].startswith("#Name:"):
            name = L[i][6:].strip()
        elif L[i].startswith("---") and name:
            hdr = L[i - 2].split("\t"); j = i + 1
            while j < len(L) and L[j].strip() and not L[j].startswith("#"):
                v = L[j].split("\t")
                hits.append(name + ": " + "; ".join(f"{h}={x.strip()}" for h, x in zip(hdr, v) if x.strip() and h.lower() not in ("_r", "recno")))
                j += 1
            i = j; continue
        i += 1
    rows.append(dict(source_id=r.source_id, vizier=" || ".join(hits)))
o = pd.DataFrame(rows); o.to_csv(ROOT / "results/a3_vizier_lit.csv", index=False)
print("stars", len(o), "| failed:", int((o.vizier == "?").sum()), "| with any hit:", int(((o.vizier != "") & (o.vizier != "?")).sum()))
c = {}
for v in o.vizier:
    for h in set(x.split(": ")[0] for x in v.split(" || ") if x and x != "?"):
        c[h] = c.get(h, 0) + 1
for k, n in sorted(c.items(), key=lambda t: -t[1]):
    print(n, k)
