"""Stage 1: Gaia DR4 ids and summary statistics for the Gentile Fusillo et al. (2021) white dwarf candidates (Pwd > 0.75, G < 18); quantile preselection.
Usage: uv run --project ../pn-binaries python -I scripts/w01_stage1.py
"""
import io, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"

def read(fn):
    lines = [l.rstrip("\n") for l in open(fn, encoding="utf-8", errors="replace") if not l.startswith("#") and l.strip()]
    return pd.DataFrame([l.split("\t") for l in lines[3:]], columns=lines[0].split("\t")).apply(lambda c: c.str.strip())
m = read(ROOT / "data/catalogs/gf21_pwd075_g19.tsv")
for k in ("RA_ICRS", "DE_ICRS", "Gmag", "BP-RP", "Plx", "Pwd", "TeffH", "MassH"):
    m[k] = pd.to_numeric(m[k], errors="coerce")
m["GaiaEDR3"] = m["GaiaEDR3"].astype("int64")
m = m[(m.Pwd > 0.75) & (m.Gmag < 18.0)].reset_index(drop=True)

def tap(q):
    for k in range(5):
        try:
            r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=300)
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return pd.read_csv(io.StringIO(r.text), dtype={"source_id": "Int64"})
        except Exception:  # noqa: BLE001
            pass
        time.sleep(5 * (k + 1))
    return None

def chunk(ids):
    q = f"""SELECT g.source_id, g.ra AS ra4, g.dec AS dec4, g.phot_g_mean_mag, g.phot_variable_best_class,
            v.num_selected_g_fov, v.std_dev_mag_g_fov, v.std_dev_over_rms_err_mag_g_fov, v.in_vari_eclipsing_binary, v.in_vari_short_timescale
            FROM gaiadr4.gaia_source AS g LEFT JOIN gaiadr4.vari_summary AS v ON v.source_id = g.source_id
            WHERE g.source_id IN ({",".join(str(x) for x in ids)})"""
    return tap(q)

ids = m.GaiaEDR3.unique().tolist()
chunks = [ids[i:i + 300] for i in range(0, len(ids), 300)]
parts, failed = [], 0
with ThreadPoolExecutor(4) as ex:
    for i, d in enumerate(ex.map(chunk, chunks)):
        if d is None:
            failed += 1
        else:
            parts.append(d)
        if i % 40 == 0:
            print(i, len(chunks), flush=True)
g = pd.concat(parts, ignore_index=True).drop_duplicates("source_id")
out = m.merge(g, left_on="GaiaEDR3", right_on="source_id", how="left")
sep = np.hypot((out.ra4 - out.RA_ICRS) * np.cos(np.deg2rad(out.DE_ICRS)), out.dec4 - out.DE_ICRS) * 3600
out.loc[sep > 3.0, "source_id"] = pd.NA
ok = out.source_id.notna() & (out.num_selected_g_fov >= 30) & out.std_dev_over_rms_err_mag_g_fov.notna()
thr = float(out.loc[ok, "std_dev_over_rms_err_mag_g_fov"].quantile(0.85))
out["stage1"] = ok & (out.std_dev_over_rms_err_mag_g_fov >= thr)
assert str(out["source_id"].dtype) == "Int64"
out.to_csv(ROOT / "results/stage1.csv", index=False)
print("failed chunks:", failed, "| sample:", len(out), "| ids found:", int(out.source_id.notna().sum()), "| with usable summary:", int(ok.sum()),
      "| 85th percentile threshold:", round(thr, 3), "| stage-1 stars:", int(out.stage1.sum()), "| of them dec > -31:", int((out.stage1 & (out.DE_ICRS > -31)).sum()))
sel = out[out.stage1][["source_id", "RA_ICRS", "DE_ICRS", "Gmag", "BP-RP"]].rename(columns={"RA_ICRS": "ra", "DE_ICRS": "dec"})
sel.to_csv(ROOT / "results/stage1_targets.csv", index=False)
