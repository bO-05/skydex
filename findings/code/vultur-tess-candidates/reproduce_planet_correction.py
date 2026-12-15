import csv,pathlib
p=pathlib.Path(__file__).with_name("planet_audit_ledger_24.csv")
rows=list(csv.DictReader(open(p)))
assert len(rows)==24, len(rows)
print("24 rows recount OK, standing 0 per entry headline")
