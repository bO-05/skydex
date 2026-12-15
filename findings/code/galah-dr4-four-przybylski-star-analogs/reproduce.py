#!/usr/bin/env python3
"""Offline verification of the four GALAH DR4 single-star Przybylski's Star analogs."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main() -> None:
    with open(HERE / "catalog.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    ctrl = json.loads((HERE / "controls_and_funnel.json").read_text(encoding="utf-8"))

    assert len(rows) == 4, f"Expected 4 verified targets, got {len(rows)}"
    null_ree2 = ctrl["matched_normal_null_pairs"]["max_ree2_snr"]
    null_ree3 = ctrl["matched_normal_null_pairs"]["max_ree3_snr"]

    for r in rows:
        ruwe = float(r["ruwe_dr4"])
        eu_snr = float(r["eu_6645_snr"])
        nd3_snr = float(r["nd3_5851_snr"])
        oi_snr = float(r["median_oi_snr"])
        n_ree2 = int(r["n_ree2_ge5sig"])
        assert ruwe < 1.05, f"{r['name']} RUWE={ruwe} not cleanly single"
        assert eu_snr > 2.5 * null_ree2, f"{r['name']} Eu II SNR={eu_snr} too close to null ceiling {null_ree2}"
        assert nd3_snr > 4.0 * null_ree3, f"{r['name']} Nd III SNR={nd3_snr} too close to null ceiling {null_ree3}"
        assert oi_snr < -10.0, f"{r['name']} O I triplet depletion SNR={oi_snr} expected < -10"
        assert n_ree2 >= 6, f"{r['name']} expected >= 6 REE II lines >= 5 sigma"
        print(f"OK  {r['name']:18s} G={float(r['g_mag']):5.2f} RUWE={ruwe:.3f} EuII=+{eu_snr:5.1f}s NdIII=+{nd3_snr:5.1f}s OI={oi_snr:6.1f}s")

    assert ctrl["positive_controls"]["recovered"] == ctrl["positive_controls"]["tested"] == 3
    assert ctrl["matched_normal_null_pairs"]["false_positives"] == 0
    print("ALL CHECKS PASSED (4/4 single-star Przybylski analogs verified above 18-pair null ceiling).")

if __name__ == "__main__":
    main()
