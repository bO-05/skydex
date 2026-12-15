#!/usr/bin/env python3
"""Pure-stdlib verification script for the 11-object Tier-A dark-companion batch."""
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    with (HERE / "catalog_11.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with (HERE / "lead_1806_al.csv").open(encoding="utf-8") as f:
        lead_al = list(csv.DictReader(f))
    with (HERE / "lead_1806_rv.csv").open(encoding="utf-8") as f:
        lead_rv = list(csv.DictReader(f))

    assert len(rows) == summary["batch_count"] == 11
    sids = [r["source_id"] for r in rows]
    assert len(set(sids)) == 11
    assert sids[0] == summary["lead_source_id"] == "1806963939117958912"
    assert len(lead_al) == 95 and len(lead_rv) == 31

    # Verify all 11 have strong orbital preference (lnB_5p > 30) and calibrated M2 >= 1.45 Msun
    for r in rows:
        assert float(r["lnB_5p"]) > 30.0, f"Low lnB_5p for {r['source_id']}"
        assert float(r["m2_cal_msun"]) >= 1.45, f"Low M2 for {r['source_id']}"
        assert float(r["m2_95_cal_msun"]) >= 1.20

    rvs = [float(r["rv_kms"]) for r in lead_rv]
    assert max(rvs) - min(rvs) > 30.0

    print(f"VERIFIED batch {summary['batch_id']} ({len(rows)} unique unclaimed Tier-A binaries)")
    print(f"  Lead spotlight {sids[0]}: {len(lead_al)} AL + {len(lead_rv)} RVS (Delta RV = {max(rvs)-min(rvs):.2f} km/s)")
    print(f"  Sample M2_cal range: {summary['sample_ranges']['m2_cal_range_msun'][0]:.2f} - {summary['sample_ranges']['m2_cal_range_msun'][1]:.2f} Msun")
    print(f"  Classes: {summary['sample_ranges']['n_giants']} giants, {summary['sample_ranges']['n_subgiants']} subgiant, {summary['sample_ranges']['n_dwarfs']} dwarf")


if __name__ == "__main__":
    main()
