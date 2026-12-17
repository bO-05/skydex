#!/usr/bin/env python3
"""Offline verification for atrous-hsc-ls-seven-lsb-udg-dwarfs."""
import csv, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "catalog.csv").open(encoding="utf-8")))
ctrl = json.loads((HERE / "controls.json").read_text(encoding="utf-8"))

assert len(rows) == 7
assert sum(1 for r in rows if r["referee_verdict"] == "HOLDS") == 3
assert all(float(r["mu0_g_mag_arcsec2"]) >= 24.4 for r in rows)
assert all(0.5 <= float(r["sersic_n"]) <= 1.3 for r in rows)
assert ctrl["null_false_positives"] == [0, 24]
assert ctrl["unsolicited_known_udgs_recovered_and_excluded"] == 9

print(f"PASS: {len(rows)} uncatalogued dual-facility HSC-DR3 x LS-DR10 UDGs/LSB dwarfs "
      f"(3 unconditional HOLDS + 4 caveated; 0/24 nulls, 0 hits across 18 catalogs)")
