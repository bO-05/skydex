#!/usr/bin/env python3
"""Pure-stdlib verification script for gaia-dr4-9d-chemodynamical-cluster-traceback."""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    with open(HERE / "escaped_9d_siblings.csv", "r", encoding="utf-8") as f:
        sibs = list(csv.DictReader(f))
    with open(HERE / "expanding_associations_150pc.csv", "r", encoding="utf-8") as f:
        exps = list(csv.DictReader(f))

    assert len(sibs) == summary["n_verified_traced_siblings"] >= 5
    assert len(exps) == summary["n_expanding_associations"] == 4

    # Verify zero false positives across conditional 9D null & +t time-reversed controls
    ctrl = summary["controls_and_nulls"]
    assert sum(ctrl["conditional_9d_null_10trials"]) == 0
    assert ctrl["escaped_siblings_lt25pc_past_vs_future"]["past"] == 4
    assert ctrl["escaped_siblings_lt25pc_past_vs_future"]["future_null"] == 0
    assert ctrl["expanding_150pc_snr3_past_vs_future"]["past"] == 4
    assert ctrl["expanding_150pc_snr3_past_vs_future"]["future_null"] == 0
    assert ctrl["luminous_ob_runaway_lt6pc_past_vs_future"]["future_null"] == 0

    # Verify lead NGC 752 escaped sibling (125384736914984704)
    lead = [r for r in sibs if r["source_id"] == "125384736914984704"][0]
    assert float(lead["dist_cluster_now_pc"]) > 120.0
    assert float(lead["dmin_back_pc"]) < 20.0
    assert float(lead["dmin_pot_alt_pc"]) < 25.0
    assert float(lead["chem_chi2_7"]) < 0.2
    assert float(lead["dmin_future_null_pc"]) > 120.0

    # Verify all 4 expanding associations have positive expansion SNR > 3 and contraction >= 1.5x
    for row in exps:
        assert float(row["expansion_snr"]) > 3.0
        assert float(row["contraction_ratio"]) >= 1.5

    print(
        f"PASS: verified {len(sibs)} 9D+ traced-back escaped siblings (lead NGC 752 125384736914984704: "
        f"127.5 pc -> {lead['dmin_back_pc']} pc @ {lead['tmin_back_myr']} Myr, chi2_7={lead['chem_chi2_7']}), "
        f"{len(exps)} 150 pc expanding associations (0 +t expanding nulls), and 0/10 conditional 9D nulls."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
