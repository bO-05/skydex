"""Stage 1: Gaia DR4 ids and summary statistics for every sample member, then the frozen dip screen.
Usage: uv run --project ../pn-binaries python -I scripts/o02_stage1.py
"""
import io, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd, requests
ROOT = Path(__file__).resolve().parents[1]
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
m = pd.read_csv(ROOT / "data/catalogs/members_sample.csv", dtype={"GaiaDR3": "int64"})

def tap(q):
    for k in range(5):
        try:
            r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=300)
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return pd.read_csv(io.StringIO(r.text), dtype={"source_id": "Int64", "dr3_source_id": "Int64"})
        except Exception:  # noqa: BLE001
            pass
        time.sleep(5 * (k + 1))
    return None

def chunk(ids):
    # Gaia DR4 keeps the DR3 source_id for about 99% of sources; the dr3_neighbourhood join was too slow for 68,605 stars.
    # Ids are looked up directly and the DR4 position is checked against the catalogue position afterwards.
    lst = ",".join(str(x) for x in ids)
    q = f"""SELECT g.source_id AS dr3_source_id, g.source_id, g.ra AS ra4, g.dec AS dec4, g.phot_g_mean_mag, g.phot_variable_flag, g.phot_variable_best_class,
            v.num_selected_g_fov, v.median_mag_g_fov, v.max_mag_g_fov, v.min_mag_g_fov, v.mad_mag_g_fov, v.skewness_mag_g_fov,
            v.std_dev_mag_g_fov, v.in_vari_eclipsing_binary
            FROM gaiadr4.gaia_source AS g
            LEFT JOIN gaiadr4.vari_summary AS v ON v.source_id = g.source_id
            WHERE g.source_id IN ({lst})"""
    return tap(q)

ids = m.GaiaDR3.unique().tolist()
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
g = pd.concat(parts, ignore_index=True).drop_duplicates("dr3_source_id")
g["source_id"] = g["source_id"].astype("Int64")
out = m.merge(g, left_on="GaiaDR3", right_on="dr3_source_id", how="left")
sep = np.hypot((out.ra4 - out.RA_ICRS) * np.cos(np.deg2rad(out.DE_ICRS)), out.dec4 - out.DE_ICRS) * 3600
bad = sep > 1.0                                  # id reused for a different star, or a large proper motion: drop
out.loc[bad, "source_id"] = pd.NA
print("id found:", int(out.ra4.notna().sum()), "| dropped for position mismatch:", int(bad.sum()), flush=True)
out["depth"] = out.max_mag_g_fov - out.median_mag_g_fov
out["depth_sig"] = out.depth / (1.4826 * out.mad_mag_g_fov)
out["dip_candidate"] = out.source_id.notna() & (out.num_selected_g_fov >= 40) & (out.depth >= 0.05) & (out.depth_sig >= 8) & (out.skewness_mag_g_fov >= 1)
out["dr4_eb"] = (out.in_vari_eclipsing_binary == True) | (out.phot_variable_best_class == "ECL")  # noqa: E712
assert str(out["source_id"].dtype) == "Int64"
out.to_csv(ROOT / "results/stage1.csv", index=False)
print("failed chunks:", failed, "| members:", len(out), "| with DR4 id:", int(out.source_id.notna().sum()), "| with vari_summary:", int(out.num_selected_g_fov.notna().sum()))
print("dip candidates:", int(out.dip_candidate.sum()), "| of them DR4 EB/ECL:", int((out.dip_candidate & out.dr4_eb).sum()))
print("all DR4 EB/ECL among members:", int(out.dr4_eb.sum()))
