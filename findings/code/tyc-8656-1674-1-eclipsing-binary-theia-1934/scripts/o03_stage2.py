"""Stage 2: label dip candidates (VSX), download Gaia DR4 epoch photometry, find dip transits.

Usage: uv run --project ../pn-binaries python -I scripts/o03_stage2.py
Writes results/stage2.csv (one row per downloaded star) and results/dips/<source_id>.csv (dip transit times).
"""
import io, time, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd, requests

ROOT = Path(__file__).resolve().parents[1]
GDIR = ROOT / "data/gaia_epoch"; GDIR.mkdir(parents=True, exist_ok=True)
DDIR = ROOT / "results/dips"; DDIR.mkdir(parents=True, exist_ok=True)
L_B = 1.550519768e-8
s1 = pd.read_csv(ROOT / "results/stage1.csv", dtype={"source_id": "Int64", "GaiaDR3": "int64"})
c = s1[s1.dip_candidate & s1.source_id.notna()].drop_duplicates("source_id").reset_index(drop=True)
print("dip candidates:", len(c), flush=True)

def vsx(r):
    url = "https://vizier.idia.ac.za/viz-bin/asu-tsv"
    for k in range(3):
        try:
            q = requests.get(url, params={"-source": "B/vsx/vsx", "-c": f"{r.RA_ICRS} {r.DE_ICRS}", "-c.rs": "3", "-out.max": "3", "-out": "Name,Type,Period"}, timeout=60)
            if q.status_code == 200:
                rows = [l for l in q.text.splitlines() if l and not l.startswith("#")]
                if len(rows) > 3:
                    p = rows[3].split("\t")
                    return (p[0].strip(), p[1].strip(), p[2].strip())
                return ("", "", "")
        except Exception:  # noqa: BLE001
            pass
        time.sleep(3)
    return ("?", "?", "?")

cache = ROOT / "results/stage2_labels.csv"
if cache.exists():
    c = pd.read_csv(cache, dtype={"source_id": "Int64", "GaiaDR3": "int64"}, keep_default_na=False, na_values=[""])
    for k in ("vsx_name", "vsx_type", "vsx_period"):
        c[k] = c[k].fillna("")
else:
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(vsx, c.itertuples()))
    c["vsx_name"], c["vsx_type"], c["vsx_period"] = zip(*res)
    c.to_csv(cache, index=False)
c["catalogued"] = c.dr4_eb | (c.vsx_name.astype(str).str.len() > 0)
print("VSX lookups failed:", int((c.vsx_name == "?").sum()), "| catalogued:", int(c.catalogued.sum()), "| uncatalogued:", int((~c.catalogued).sum()), flush=True)
rng = np.random.default_rng(20261214)
cat = c[c.catalogued]
bench = cat.sample(n=min(200, len(cat)), random_state=20261214)
sel = pd.concat([c[~c.catalogued].assign(role="uncatalogued"), bench.assign(role="benchmark")], ignore_index=True)

ids = [int(x) for x in sel.source_id if not (GDIR / f"{int(x)}.csv").exists()]
def fetch(chunk):
    for k in range(4):
        try:
            r = requests.post("https://gea.esac.esa.int/data-server/data", data={"ID": "Gaia DR4 " + ",".join(map(str, chunk)), "RETRIEVAL_TYPE": "EPOCH_PHOTOMETRY",
                              "DATA_STRUCTURE": "DATAMODEL_STANDARD", "FORMAT": "csv"}, timeout=600)
            if r.status_code != 200:
                time.sleep(10); continue
            texts = []
            if r.content[:2] == b"PK":
                with zipfile.ZipFile(io.BytesIO(r.content)) as z:
                    texts = [z.read(n).decode("utf-8", "replace") for n in z.namelist()]
            elif r.text.startswith("solution_id"):
                texts = [r.text]
            for tx in texts:
                d = pd.read_csv(io.StringIO(tx), dtype={"source_id": "int64"})
                for sid, dd in d.groupby("source_id"):
                    dd.to_csv(GDIR / f"{int(sid)}.csv", index=False)
            return len(texts)
        except Exception:  # noqa: BLE001
            time.sleep(10)
    return 0
chunks = [ids[i:i + 20] for i in range(0, len(ids), 20)]
with ThreadPoolExecutor(5) as ex:
    for i, n in enumerate(ex.map(fetch, chunks)):
        if i % 10 == 0:
            print("download", i, len(chunks), flush=True)

rows = []
for r in sel.itertuples():
    fn = GDIR / f"{int(r.source_id)}.csv"
    row = dict(source_id=int(r.source_id), cluster=r.Name, prob=r.Prob, ra=r.RA_ICRS, dec=r.DE_ICRS, G=r.Gmag, bp_rp=r.BPmag - r.RPmag, role=r.role, dr4_eb=bool(r.dr4_eb),
               dr4_class=r.phot_variable_best_class, vsx_name=r.vsx_name, vsx_type=r.vsx_type, vsx_period=r.vsx_period, dist_pc=r.dist50, logAge=r.logAge50)
    if not fn.exists():
        row["note"] = "no epoch photometry"; rows.append(row); continue
    d = pd.read_csv(fn)
    ok = np.isfinite(d.g_flux) & (d.g_flux_over_error >= 5) & np.isfinite(d.g_obs_time)
    t = d.g_obs_time[ok].to_numpy() + 2455197.5; mag = d.g_mag[ok].to_numpy()
    t = t - L_B * (t - 2443144.5003725) - 6.55e-5 / 86400.0 - 2457000.0          # BTJD (TDB)
    med = np.median(mag); mad = 1.4826 * np.median(np.abs(mag - med))
    dip = (mag - med) > max(5 * mad, 0.04)
    td = np.sort(t[dip])
    groups = 1 + int(np.sum(np.diff(td) > 0.5)) if len(td) else 0
    row.update(n_g=int(ok.sum()), med_g=float(med), mad_g=float(mad), n_dip=int(dip.sum()), n_groups=groups, max_depth=float((mag - med).max()),
               keep=bool(dip.sum() >= 3 and groups >= 2))
    pd.DataFrame(dict(t_btjd=t, mag=mag, dip=dip)).to_csv(DDIR / f"{int(r.source_id)}.csv", index=False)
    rows.append(row)
out = pd.DataFrame(rows)
out.to_csv(ROOT / "results/stage2.csv", index=False)
print(out.groupby("role").agg(n=("source_id", "size"), with_lc=("n_g", "count"), kept=("keep", lambda x: int(x.fillna(False).sum()))))
