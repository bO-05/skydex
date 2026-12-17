import csv,os
here=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(here,"ledger.csv"))))
assert len(rows)==28 and len({r["source_id"] for r in rows})==28
assert rows[0]["source_id"]=="5867731646316305536" and abs(float(rows[0]["m2_min_msun"])-4.07)<0.01
assert all(1.20<=float(r["m2_min_msun"])<=4.07 for r in rows)
assert not any(r["sed_verdict"] in ("IMPOSTOR_FLAG","DARK_CONSISTENT") for r in rows)
from collections import Counter; print("OK rows=28",Counter(r["sed_verdict"] for r in rows))
