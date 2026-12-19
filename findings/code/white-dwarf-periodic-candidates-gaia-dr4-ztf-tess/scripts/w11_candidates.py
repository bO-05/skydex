"""One table of every passer without a VSX period, from both arms (Gaia+ZTF shuffle-tested matches; Gaia+TESS passers),
with the Gaia-only ephemeris fit, SIMBAD type and Gaia DR3/DR4 variability-table entries. Feeds h13, h15, h16, h18.
Usage: uv run --project ../pn-binaries python -I scripts/w11_candidates.py
"""
import io, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "pn-binaries/scripts"))
import numpy as np, pandas as pd, requests
import pnlib
ann = pd.read_csv(ROOT / "results/screen_annot.csv", dtype={"source_id": "int64"}, keep_default_na=False, na_values=[""])
ta = pd.read_csv(ROOT / "results/wd_tierA.csv", dtype={"source_id": "int64"})
z = ta[(ta.role == "uncatalogued") & ta.tierA][["source_id", "f_gaia", "band", "perm_fap_gaia", "perm_fap_ztf"]].merge(
    ann[["source_id", "ra", "dec", "Gmag", "status", "vsx_name", "vsx_type", "WDJname", "Pwd", "TeffH", "MassH", "n_hits", "k"]], on="source_id")
z["arm"] = "ZTF"; z["sectors"] = ""; z["n_sectors"] = np.nan; z["n_sectors_pass"] = np.nan
rows = [z]
tp = ROOT / "results/tierA3_tess.csv"
if tp.exists():
    a = pd.read_csv(tp, dtype={"source_id": "int64"}); a["tierA3"] = a.tierA3.fillna(False).astype(bool)
    pm = pd.read_csv(ROOT / "results/a3_perm.csv", dtype={"source_id": "int64"})
    b = pd.read_csv(ROOT / "results/tierB.csv", dtype={"source_id": "int64"}, keep_default_na=False)
    v = pd.read_csv(ROOT / "results/vsx.csv", dtype={"source_id": "int64"}, keep_default_na=False)
    s1 = pd.read_csv(ROOT / "results/stage1.csv", dtype={"source_id": "Int64"}); s1 = s1[s1.source_id.notna()].astype({"source_id": "int64"})
    t = a[a.tierA3 & a.status.isin(["unlisted", "known_noperiod"])].merge(pm[pm.perm_fap_gaia < 1e-2][["source_id", "perm_fap_gaia"]], on="source_id").merge(
        b[["source_id", "f_gaia", "ra", "vsx_name", "vsx_type"]], on="source_id").merge(s1[["source_id", "WDJname", "Pwd", "TeffH", "MassH"]], on="source_id", how="left")
    t = t.rename(columns={"G": "Gmag"}); t["arm"] = "TESS"
    rows.append(t[["source_id", "f_gaia", "perm_fap_gaia", "ra", "dec", "Gmag", "status", "vsx_name", "vsx_type", "WDJname", "Pwd", "TeffH", "MassH", "arm", "sectors", "n_sectors", "n_sectors_pass"]])
u = pd.concat(rows, ignore_index=True).drop_duplicates("source_id")
def ephem(sid, f0):
    t, m, e = pnlib.load_gaia(ROOT / "data/gaia_epoch" / f"{sid}.csv", "g"); span = t.max() - t.min(); w = 1 / e**2
    def chi(f):
        A = np.c_[np.ones_like(t), np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
        c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], m * np.sqrt(w), rcond=None); return float(np.sum(w * (m - A @ c) ** 2))
    grid = f0 + np.linspace(-0.6, 0.6, 2401) / span; ch = np.array([chi(f) for f in grid]); i = int(np.argmin(ch))
    ins = grid[ch <= ch[i] + max(1.0, ch[i] / (len(t) - 3))]
    return grid[i], (ins.max() - ins.min()) / 2
fe = [ephem(int(s), float(f)) for s, f in zip(u.source_id, u.f_gaia)]
u["f_gaia_fit"] = [x[0] for x in fe]; u["f_err"] = [x[1] for x in fe]; u["P_gaia"] = 1 / u.f_gaia_fit; u["G"] = u.Gmag
def sim(r):
    q = f"SELECT TOP 1 main_id, otype, nbref FROM basic WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {r.ra}, {r.dec}, {3/3600}))"
    for k in range(3):
        try:
            x = requests.post("https://simbad.harvard.edu/simbad/sim-tap/sync", data={"request": "doQuery", "lang": "adql", "format": "csv", "query": q}, timeout=30)
            if x.status_code == 200 and x.text.startswith("main_id"):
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
               ("dr3_short", f"SELECT source_id, frequency FROM gaiadr3.vari_short_timescale WHERE source_id IN ({ids})"),
               ("dr4_eb", f"SELECT source_id, frequency FROM gaiadr4.vari_eclipsing_binary WHERE source_id IN ({ids})"),
               ("dr4_class", f"SELECT source_id, phot_variable_best_class FROM gaiadr4.gaia_source WHERE source_id IN ({ids})")):
    try:
        d = tap(q); u[key] = u.source_id.map(d.drop_duplicates("source_id").set_index("source_id")[d.columns[1]].to_dict())
    except Exception:  # noqa: BLE001
        u[key] = "?"
u["hsd_name"] = ""; u["spclass"] = ""
u.to_csv(ROOT / "results/a3_candidates.csv", index=False)
print("candidates:", len(u), u.arm.value_counts().to_dict(), "| SIMBAD failed:", int((u.simbad_id == "?").sum()), "| table query failed:", [k for k in ("dr3_class", "dr3_eb", "dr3_short", "dr4_eb", "dr4_class") if (u[k].astype(str) == "?").any()])
print("SIMBAD types:", u.simbad_otype.value_counts().to_dict()); print("DR4 class:", u.dr4_class.fillna("none").value_counts().to_dict())
