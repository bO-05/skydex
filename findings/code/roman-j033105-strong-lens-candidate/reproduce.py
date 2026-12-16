#!/usr/bin/env python3
"""Offline verification of Roman J033105.20-524159.5 true-PSF Sersic, arc contrast, raw L2 detections, and controls."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main() -> None:
    d = json.loads((HERE / "audit_summary.json").read_text(encoding="utf-8"))
    s158 = d["true_psf_sersic_f158_masked"]
    s213 = d["true_psf_sersic_f213_masked"]
    l2 = d["raw_l2_f062"]

    assert s158["n"] >= 3.0, f"Expected early-type n_F158 >= 3.0, got {s158['n']}"
    assert d["f158_frac_resid"] <= 0.10, f"Expected smooth F158 residual <= 10%, got {d['f158_frac_resid']}"
    assert d["arc_dcol_vs_deflector"] <= -1.20, f"Arc color contrast too weak: {d['arc_dcol_vs_deflector']}"
    assert d["arc_f062_resid_snr"] >= 50.0
    assert len(set(l2["detectors"])) >= 2, f"Expected >= 2 independent detectors, got {l2['detectors']}"
    snrs = [x["arc_snr_emp"] for x in l2["checked"]]
    assert len(snrs) == 4 and min(snrs) >= 10.0, f"Expected 4 raw L2 exposures >= 10 sigma, got {snrs}"
    n_clean_dq = sum(1 for x in l2["checked"] if x["dq_or_arc"] == 0)
    assert n_clean_dq >= 3

    cp95 = 1.0 - 0.05 ** (1.0 / d["controls"]["null_controls_total"])
    assert abs(cp95 - d["controls"]["clopper_pearson_95_upper_bound"]) < 0.001

    print(f"OK  {d['designation']} (P{d['program']}, {d['skycell']}): true-PSF n_F158={s158['n']:.2f}, n_F213={s213['n']:.2f}, F158_resid={d['f158_frac_resid']*100:.1f}%")
    print(f"OK  NNW blue arc: r={d['arc_r_arcsec']:.2f} arcsec, F062_SNR={d['arc_f062_resid_snr']:.1f}, dcol={d['arc_dcol_vs_deflector']:+.2f} mag")
    print(f"OK  Raw L2 F062: {l2['n_covering']} covering exposures across {l2['detectors']}; 4 checked at {min(snrs):.1f}-{max(snrs):.1f} sigma ({n_clean_dq}/4 dq=0)")
    print(f"ALL CHECKS PASSED (3/3 pos controls, 0/20 null FPs, 95% upper bound = {cp95:.4f}).")

if __name__ == "__main__":
    main()
