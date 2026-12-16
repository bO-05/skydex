"""Recount the 2026-12-14 period correction from the attached ledger."""
import csv, pathlib
p = pathlib.Path(__file__).with_name("period_correction_ledger.csv")
rows = list(csv.DictReader(open(p)))
assert len(rows) == 4, len(rows)
for r in rows:
    d = (float(r["P_adopted_d"]) / float(r["P_listed_d"]) - 1) * 1e6
    assert abs(d - float(r["delta_ppm"])) < 1.0, (r["tic"], d)
    assert abs(d) > 100, r["tic"]  # material under frozen gate
    print(r["tic"], r["P_listed_d"], "->", r["P_adopted_d"], f"{d:+.0f} ppm", r["alias_verdict"])
print("OK: 4/4 periods materially corrected, standing count 4")
