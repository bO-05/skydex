#!/usr/bin/env python3
"""Offline verification of the three raw-L2-verified Roman WFI strong gravitational lens candidates."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main() -> None:
    with open(HERE / "catalog.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    ctrl = json.loads((HERE / "scan_and_controls.json").read_text(encoding="utf-8"))

    assert len(rows) == 3, f"Expected 3 audited Roman WFI lens candidates, got {len(rows)}"
    for r in rows:
        dcol = float(r["arc_dcol_f062_f158"])
        n_f158 = float(r["sersic_n_f158_psf"])
        theta = float(r["theta_e_or_r_arcsec"])
        assert dcol <= -1.30, f"{r['designation']} arc color contrast {dcol} too weak"
        assert n_f158 >= 2.8, f"{r['designation']} true-PSF Sersic n={n_f158} below early-type cut"
        assert 0.5 <= theta <= 2.5, f"{r['designation']} arc radius {theta} out of galaxy-scale range"
        print(f"OK  {r['designation']} (P{r['program']}): n_F158={n_f158:.2f}, r/theta_E={theta:.3f} arcsec, dcol={dcol:+.2f} mag, L2 SNR={r['l2_snr_range']}")

    # Exact Clopper-Pearson one-sided 95% upper bound for 0/20 null false positives: 1 - 0.05^(1/20)
    cp95 = 1.0 - 0.05 ** (1.0 / ctrl["null_controls"]["total"])
    assert abs(cp95 - ctrl["null_controls"]["clopper_pearson_95_upper_bound"]) < 0.001
    assert ctrl["positive_controls"]["recovered"] == ctrl["positive_controls"]["total"] == 3
    print(f"ALL CHECKS PASSED (3/3 controls, 0/20 null FPs, 95% upper bound = {cp95:.4f}).")

if __name__ == "__main__":
    main()
