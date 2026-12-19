"""Catalogue checks for TESS-confirmed Gaia-only periods with no catalogued period.
Usage: uv run --project ../pn-binaries python -I scripts/h08_a3_novelty.py
"""
import io, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
a = pd.read_csv(ROOT / "results/tierA3_tess.csv", dtype={"source_id": "int64"}); a["tierA3"] = a.tierA3.fillna(False).astype(bool)
b = pd.read_csv(ROOT / "results/tierB.csv", dtype={"source_id": "int64"}, keep_default_na=False)
u = a[a.tierA3 & a.status.isin(["unlisted", "known_noperiod"])].merge(b[["source_id", "ra", "vsx_name", "vsx_type"]], on="source_id")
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
    res = list(ex.map(sim, u.itertuples()))
u["simbad_id"], u["simbad_otype"], u["nbref"] = zip(*res)
ids = ",".join(str(x) for x in u.source_id)
def tap(q):
    r = requests.post("https://gea.esac.esa.int/tap-server/tap/sync", data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=300)
    return pd.read_csv(io.StringIO(r.text), dtype={"source_id": "int64"})
for key, q in (("dr3_class", f"SELECT source_id, best_class_name FROM gaiadr3.vari_classifier_result WHERE source_id IN ({ids})"),
               ("dr3_eb", f"SELECT source_id, frequency FROM gaiadr3.vari_eclipsing_binary WHERE source_id IN ({ids})"),
               ("dr4_eb", f"SELECT source_id, frequency FROM gaiadr4.vari_eclipsing_binary WHERE source_id IN ({ids})"),
               ("dr4_class", f"SELECT source_id, phot_variable_best_class FROM gaiadr4.gaia_source WHERE source_id IN ({ids})")):
    try:
        d = tap(q); u[key] = u.source_id.map(d.drop_duplicates("source_id").set_index("source_id")[d.columns[1]].to_dict())
    except Exception:  # noqa: BLE001
        u[key] = "?"
sky = open(ROOT.parent / "pn-binaries/data/web/llms_3.txt", encoding="utf-8", errors="replace").read()
u["on_skydex"] = u.source_id.map(lambda s: str(s) in sky)
lines = [l.rstrip("\n").split("\t") for l in open(ROOT / "data/catalogs/culpan_known.tsv", encoding="utf-8", errors="replace") if not l.startswith("#") and l.strip()]
k = pd.DataFrame(lines[3:], columns=lines[0]).apply(lambda s: s.str.strip()); k["GaiaEDR3"] = pd.to_numeric(k["GaiaEDR3"], errors="coerce")
sp = k.dropna(subset=["GaiaEDR3"]).drop_duplicates("GaiaEDR3").set_index("GaiaEDR3")
u["hsd_name"] = u.source_id.map(lambda s: sp.Name.get(s, "")); u["spclass"] = u.source_id.map(lambda s: sp.SpClass.get(s, ""))
u.to_csv(ROOT / "results/a3_candidates.csv", index=False)
pd.set_option("display.width", 250)
print(u[["source_id", "P_gaia", "G", "dec", "vsx_type", "simbad_id", "simbad_otype", "nbref", "dr3_class", "dr3_eb", "dr4_eb", "dr4_class", "on_skydex", "hsd_name", "spclass"]].round(4).to_string(index=False))
