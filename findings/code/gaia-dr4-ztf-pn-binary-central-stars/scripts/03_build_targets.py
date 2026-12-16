"""Build the target table: Chornay & Walton (2021) central stars -> Gaia DR4 ids,
DR4 photometry summary and DPAC variability flags.

Usage: uv run python -I scripts/03_build_targets.py data/catalogs/chornay2021_tablea1.tsv data/catalogs/targets.csv
"""
import io
import sys
import time

import pandas as pd
import requests

TAP = "https://gea.esac.esa.int/tap-server/tap/sync"


def tap(query, tries=4):
    for k in range(tries):
        try:
            r = requests.post(
                TAP,
                data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": query},
                timeout=300,
            )
            if r.status_code == 200 and not r.text.lstrip().startswith("<"):
                return pd.read_csv(io.StringIO(r.text))
            print("TAP status", r.status_code, r.text[:300])
        except Exception as e:  # noqa: BLE001
            print("TAP error", e)
        time.sleep(5 * (k + 1))
    raise RuntimeError("TAP failed")


src, dst = sys.argv[1], sys.argv[2]
lines = [l for l in open(src, encoding="utf-8", errors="replace") if not l.startswith("#") and l.strip()]
hdr = lines[0].rstrip("\n").split("\t")
rows = [l.rstrip("\n").split("\t") for l in lines[3:]]
cat = pd.DataFrame(rows, columns=hdr)
cat = cat.apply(lambda c: c.str.strip())
for c in ["RA_ICRS", "DE_ICRS", "Rel", "Sep", "BP-RP", "Gmag", "plx", "e_plx", "RUWE", "pnRad", "rcomb"]:
    cat[c] = pd.to_numeric(cat[c], errors="coerce")
cat["GaiaEDR3"] = cat["GaiaEDR3"].astype("int64")
print("catalogue rows", len(cat), "Rel>=0.8:", (cat.Rel >= 0.8).sum())

ids = cat["GaiaEDR3"].tolist()
parts = []
for i in range(0, len(ids), 400):
    chunk = ",".join(str(x) for x in ids[i : i + 400])
    q = f"""
    SELECT n.dr3_source_id, n.source_id, n.angular_distance, n.magnitude_difference, n.probable_match,
           g.ra, g.dec, g.phot_g_mean_mag, g.bp_rp, g.parallax, g.parallax_error, g.ruwe,
           g.phot_g_n_obs, g.phot_variable_flag, g.phot_variable_best_class, g.phot_variable_score
    FROM gaiadr4.dr3_neighbourhood AS n
    JOIN gaiadr4.gaia_source AS g ON g.source_id = n.source_id
    WHERE n.dr3_source_id IN ({chunk}) AND n.probable_match = 'true'
    """
    d = tap(q)
    parts.append(d)
    print(i, len(d))
nb = pd.concat(parts, ignore_index=True)
# keep the closest probable match per DR3 id
nb = nb.sort_values("angular_distance").drop_duplicates("dr3_source_id")
nb["source_id"] = nb["source_id"].astype("Int64")  # nullable ints: floats lose the last digits
nb["dr3_source_id"] = nb["dr3_source_id"].astype("Int64")
cat["GaiaEDR3"] = cat["GaiaEDR3"].astype("Int64")
out = cat.merge(nb, left_on="GaiaEDR3", right_on="dr3_source_id", how="left")
print("with DR4 match:", out.source_id.notna().sum())

# DPAC variability membership flags
ids4 = out.source_id.dropna().astype("int64").tolist()
parts = []
for i in range(0, len(ids4), 400):
    chunk = ",".join(str(x) for x in ids4[i : i + 400])
    q = f"""
    SELECT source_id, num_selected_g_fov, num_selected_bp, num_selected_rp, std_dev_mag_g_fov,
           std_dev_over_rms_err_mag_g_fov, range_mag_g_fov, time_duration_g_fov,
           in_vari_eclipsing_binary, in_vari_short_timescale, in_vari_compact_companion,
           in_vari_rotation_modulation, in_vari_classifier_result, in_vari_long_period_variable,
           in_vari_unsupervised
    FROM gaiadr4.vari_summary WHERE source_id IN ({chunk})
    """
    parts.append(tap(q))
vs = pd.concat(parts, ignore_index=True)
vs["source_id"] = vs["source_id"].astype("Int64")
print("in vari_summary:", len(vs))
out = out.merge(vs, on="source_id", how="left")
assert str(out["source_id"].dtype) == "Int64"
out.to_csv(dst, index=False)
print("wrote", dst, out.shape)
print(out.phot_variable_flag.value_counts(dropna=False))
