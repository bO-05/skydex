import csv,os
here=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(here,"ledger.csv"))))
assert len(rows)==31 and len({r["source_id"] for r in rows})==31
by={r["source_id"]:r for r in rows}
assert by["5867731646316305536"]["status_2026_12_18"].startswith("disc_system")
assert by["5833927367482437120"]["status_2026_12_18"].startswith("probable_SB2")
clean=[r for r in rows if r["status_2026_12_18"]=="BH_grade_clean"]
assert len(clean)==2 and all(float(r["m2_min_msun"])>=3.0 for r in clean)
assert not any(r["sed_verdict"] in ("IMPOSTOR_FLAG","DARK_CONSISTENT") for r in rows)
from collections import Counter; print("OK rows=31 clean_BH=2",Counter(r["status_2026_12_18"] for r in rows))
