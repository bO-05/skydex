"""Novelty checks done locally (the VizieR mirror was too slow for per-star cone searches on 2026-12-15):
Barlow et al. (2022) tables, Culpan et al. known hot subdwarfs, Gaia DR3 variability tables (ESA TAP), Skydex.
Usage: uv run --project ../pn-binaries python -I scripts/h03b_novelty_local.py
"""
import io
from pathlib import Path
import astropy.units as u, numpy as np, pandas as pd, requests
from astropy.coordinates import SkyCoord
ROOT = Path(__file__).resolve().parents[1]
c = pd.read_csv(ROOT / "results/candidates.csv", dtype={"source_id": "int64"})
cc = SkyCoord(c.ra.to_numpy() * u.deg, c.dec.to_numpy() * u.deg)

def tables(fn):
    out, cur, name = {}, [], None
    for l in open(fn, encoding="utf-8", errors="replace"):
        if l.startswith("#Name:"):
            name = l.split(":", 1)[1].strip(); cur = []; out[name] = cur
        elif not l.startswith("#") and l.strip() and name:
            cur.append(l.rstrip("\n").split("\t"))
    return {k: pd.DataFrame(v[3:], columns=v[0]).apply(lambda s: s.str.strip()) for k, v in out.items() if len(v) > 3}

tb = tables(ROOT / "data/catalogs/J_ApJ_928_20.tsv")
for name, t in tb.items():
    ra = pd.to_numeric(t["_RAJ2000"], errors="coerce"); de = pd.to_numeric(t["_DEJ2000"], errors="coerce"); ok = ra.notna() & de.notna()
    tc = SkyCoord(ra[ok].to_numpy() * u.deg, de[ok].to_numpy() * u.deg)
    i, d, _ = cc.match_to_catalog_sky(tc); hit = d.arcsec < 3
    key = "barlow_" + name.split("/")[-1]
    info = t[ok].reset_index(drop=True)
    keep = [x for x in info.columns if x not in ("_RAJ2000", "_DEJ2000", "recno")][:8]
    c[key] = ["|".join(f"{k}={info.loc[j, k]}" for k in keep) if h else "" for j, h in zip(i, hit)]
    print(key, "columns:", list(info.columns)[:14], "| matches:", int(hit.sum()))

lines = [l.rstrip("\n").split("\t") for l in open(ROOT / "data/catalogs/culpan_known.tsv", encoding="utf-8", errors="replace") if not l.startswith("#") and l.strip()]
k = pd.DataFrame(lines[3:], columns=lines[0]).apply(lambda s: s.str.strip())
k["GaiaEDR3"] = pd.to_numeric(k["GaiaEDR3"], errors="coerce")
sp = k.dropna(subset=["GaiaEDR3"]).drop_duplicates("GaiaEDR3").set_index("GaiaEDR3")
c["known_hsd_name"] = c.source_id.map(lambda s: sp.Name.get(s, "")); c["known_hsd_spclass"] = c.source_id.map(lambda s: sp.SpClass.get(s, ""))
print("in Culpan known-hot-subdwarf table:", int((c.known_hsd_name != "").sum()))

TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
def tap(q):
    r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=300)
    return pd.read_csv(io.StringIO(r.text), dtype={"source_id": "int64"}) if r.status_code == 200 and not r.text.lstrip().startswith("<") else None
ids = ",".join(str(x) for x in c.source_id)
for key, q in (("dr3_class", f"SELECT source_id, best_class_name, best_class_score FROM gaiadr3.vari_classifier_result WHERE source_id IN ({ids})"),
               ("dr3_eb_freq", f"SELECT source_id, frequency FROM gaiadr3.vari_eclipsing_binary WHERE source_id IN ({ids})"),
               ("dr3_short_freq", f"SELECT source_id, frequency FROM gaiadr3.vari_short_timescale WHERE source_id IN ({ids})"),
               ("dr4_eb_freq", f"SELECT source_id, frequency FROM gaiadr4.vari_eclipsing_binary WHERE source_id IN ({ids})")):
    d = tap(q)
    if d is None:
        print(key, "query failed"); c[key] = "?"; continue
    col = d.columns[1]
    c[key] = c.source_id.map(d.drop_duplicates("source_id").set_index("source_id")[col].to_dict()).fillna("")
    print(key, "rows:", len(d))
sky = open(ROOT.parent / "pn-binaries/data/web/llms_3.txt", encoding="utf-8", errors="replace").read()
c["on_skydex"] = c.source_id.map(lambda s: str(s) in sky)
print("on Skydex by Gaia id:", int(c.on_skydex.sum()))
c.to_csv(ROOT / "results/candidates_novelty.csv", index=False)
