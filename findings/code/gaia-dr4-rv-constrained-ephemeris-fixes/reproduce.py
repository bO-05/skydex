#!/usr/bin/env python3
"""Offline verification of ephemeris-complete raw Gaia DR4 AL orbits for 16 Cyg B b and HD 134987 b."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main() -> None:
    with open(HERE / "catalog.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    ctrl = json.loads((HERE / "controls_summary.json").read_text(encoding="utf-8"))

    assert len(rows) == 2, f"Expected 2 planets, got {len(rows)}"
    z_null_max = ctrl["quiet_single_star_controls"]["z_F_max"]

    for r in rows:
        inc = float(r["raw_al_inc_deg"])
        msini = float(r["msini_mjup"])
        m2_check = msini / math.sin(math.radians(inc))
        m2_rep = float(r["raw_al_m2_mjup"])
        esa_inc = float(r["esa_rv_constrained_inc_deg"])
        z_lk = float(r["z_lk_scaled"])
        dx2_acc = float(r["dchi2_vs_acc"])
        assert abs(m2_check - m2_rep) <= 0.12, f"{r['planet']} M2 consistency check: {m2_check:.2f} vs {m2_rep:.2f}"
        assert abs(esa_inc - inc) >= 10.0, f"{r['planet']} expected >= 10 deg correction vs ESA {esa_inc}"
        assert z_lk > 3.0 * z_null_max, f"{r['planet']} z_lk={z_lk} not >3x quiet-star max {z_null_max}"
        assert dx2_acc > 100.0, f"{r['planet']} dchi2_vs_acc={dx2_acc} too low"
        print(f"OK  {r['planet']:12s}: i={inc:5.2f} deg (vs ESA {esa_inc:5.2f} deg), M2={m2_rep:.2f} M_Jup (msini/sin i={m2_check:.2f}), dX2_vs_acc={dx2_acc:.1f}")

    print(f"ALL CHECKS PASSED (quiet-star 90-trial max z_F = {z_null_max:.2f}).")

if __name__ == "__main__":
    main()
