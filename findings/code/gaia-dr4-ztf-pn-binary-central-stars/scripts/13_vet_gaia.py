"""Per-candidate Gaia DR4 checks: neighbours within 10 arcsec, DPAC classifier result, DR4 variability tables.
Usage: uv run python -I scripts/13_vet_gaia.py <source_id> ...
"""
import io, sys
import pandas as pd, requests
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
def q(adql):
    r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}, timeout=300)
    if r.status_code != 200 or r.text.lstrip().startswith("<"):
        return pd.DataFrame({"error": [r.text[:300]]})
    return pd.read_csv(io.StringIO(r.text))
cols = q("SELECT column_name FROM tap_schema.columns WHERE table_name='gaiadr4.vari_classifier_result'")
print("vari_classifier_result columns:", list(cols.iloc[:, 0]))
for sid in sys.argv[1:]:
    print("=====", sid)
    g = q(f"SELECT ra, dec, phot_g_mean_mag, bp_rp, parallax, parallax_error, pmra, pmdec, ruwe, phot_variable_flag, phot_variable_best_class, phot_variable_score FROM gaiadr4.gaia_source WHERE source_id={sid}")
    print(g.to_string(index=False))
    ra, dec = g.ra[0], g.dec[0]
    nb = q(f"SELECT source_id, phot_g_mean_mag, bp_rp, DISTANCE(POINT(ra,dec),POINT({ra},{dec}))*3600 AS sep, phot_variable_flag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{dec},{10/3600})) ORDER BY sep")
    print(nb.to_string(index=False))
    print(q(f"SELECT * FROM gaiadr4.vari_classifier_result WHERE source_id={sid}").T.to_string())
