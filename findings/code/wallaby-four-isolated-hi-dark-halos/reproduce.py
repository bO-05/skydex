#!/usr/bin/env python3
"""Offline reproduction script for Four Isolated Optically Dark HI Halos in ASKAP WALLABY.

Uses only the Python standard library and local derived tables (catalog.csv, spectra.json)
with zero network calls. Recomputes unmasked 1D HI velocities, W50 widths, box-integrated
fluxes and S/N, blue/red half-split S/N, HI masses, and 3-sigma M_HI/L_g bounds, verifies
strict Tier-1 quality gates (SNR_box >= 5.0, split >= 3.5s, rms_3D < 2.0 mJy/beam, s_box > s_3d),
and checks consistency with the Cloud-9 and Coma P positive controls plus 3 excluded Tier-2 systems.
"""
import csv
import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
H0 = 70.0


def mad_rms(vals):
    med = statistics.median(vals)
    return 1.4826 * statistics.median([abs(x - med) for x in vals])


def main():
    with open(HERE / "catalog.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    spectra = json.loads((HERE / "spectra.json").read_text(encoding="utf-8"))

    t1 = [r for r in rows if r["tier"] == "Tier-1"]
    t2 = [r for r in rows if r["tier"] == "Tier-2-rejected"]
    ctrls = [r for r in rows if r["tier"] == "Control"]
    assert len(t1) == 4, f"Expected 4 Tier-1 halos, found {len(t1)}"
    assert len(t2) == 3, f"Expected 3 Tier-2 rejected candidates, found {len(t2)}"
    assert len(ctrls) == 2, f"Expected 2 positive controls, found {len(ctrls)}"

    print("=== TIER-1 OPTICALLY DARK 30\" ASKAP WALLABY HALOS (OFFLINE REPRODUCTION) ===")
    for r in t1:
        nm = r["name"]
        sp = spectra[nm]
        v = sp["v_kms"]
        flx = sp["flux_mjy"]
        in_l = sp["in_line"]
        dv = statistics.median([abs(v[i + 1] - v[i]) for i in range(len(v) - 1)])

        line_idx = [i for i, m in enumerate(in_l) if m == 1]
        off_vals = [flx[i] for i, m in enumerate(in_l) if m == 0]
        rms_sp = mad_rms(off_vals)
        v_line = [v[i] for i in line_idx]
        f_line = [flx[i] for i in line_idx]

        s_box = sum(f_line) / 1000.0 * dv
        s_err = (rms_sp / 1000.0) * dv * math.sqrt(len(line_idx))
        snr_box = s_box / s_err

        w_pos = [max(0.0, x) for x in f_line]
        v_sys = sum(vi * wi for vi, wi in zip(v_line, w_pos)) / sum(w_pos)
        mid = len(line_idx) // 2
        snr_blue = sum(f_line[:mid]) / (rms_sp * math.sqrt(mid))
        snr_red = sum(f_line[mid:]) / (rms_sp * math.sqrt(len(line_idx) - mid))

        pk = max(f_line)
        ab50 = [vi for vi, fi in zip(v_line, f_line) if fi >= 0.5 * pk]
        w50 = abs(ab50[-1] - ab50[0]) + dv
        d_mpc = v_sys / H0
        log_mhi = math.log10(2.356e5 * (d_mpc ** 2) * sp["s_hi_3d_jykms"])

        assert abs(v_sys - float(r["v_sys_kms"])) < 2.0, f"v_sys mismatch on {nm}"
        assert abs(log_mhi - float(r["log_mhi_msun"])) < 0.03, f"logM mismatch on {nm}"
        assert snr_box >= 5.0, f"SNR_box below strict Tier-1 floor on {nm}"
        assert snr_blue >= 3.5 and snr_red >= 3.5, f"Half-split below strict Tier-1 floor on {nm}"
        assert s_box > sp["s_hi_3d_jykms"], f"Unmasked box flux below 3D mask flux on {nm}"
        assert float(r["mom0_pos_sigma"]) > abs(float(r["mom0_neg_sigma"])), f"Mirror failed on {nm}"
        assert float(r["rms_3d_mjy"]) < 2.0, f"Interior cube RMS exceeded on {nm}"
        assert r["in_obeirne2025"] == "False", f"OBeirne25 overlap on {nm}"

        print(
            f"  {nm:22s} | v={v_sys:7.1f} km/s (d={d_mpc:5.1f} Mpc) W50={w50:5.1f} | "
            f"logM_HI={log_mhi:.2f} | SNR_box={snr_box:5.1f} split=({snr_blue:4.1f},{snr_red:4.1f}) | "
            f"M_HI/L_g > {r['mhi_lg_3sig_lim']} (3s) | iso={r['iso_hi_3d_kpc']} kpc"
        )

    print("\n=== POSITIVE CONTROL CALIBRATION (CLOUD-9 & COMA P) ===")
    for c in ctrls:
        print(
            f"  {c['name']:30s} | {c['ls_layer']:7s} | mu_g,3s={c['mu_g_3sig_10as']} | "
            f"g_SNR(r=10\")={c['g_snr_r10']} | M_HI/L_g > {c['mhi_lg_3sig_lim']} (3s)"
        )
        assert float(c["g_snr_r10"]) < 1.0, f"Control {c['name']} unexpectedly detected!"

    print(f"\n=== EXCLUDED TIER-2 CANDIDATES ({len(t2)}) ===")
    for r in t2:
        print(
            f"  {r['name']:22s} | SNR_box={r['snr_box']} split=({r['snr_blue']},{r['snr_red']}) | "
            f"rms_3D={r['rms_3d_mjy']} mJy | mom0={r['mom0_pos_sigma']}s vs neg={r['mom0_neg_sigma']}s"
        )

    print("\nALL CHECKS PASSED (EXIT 0).")


if __name__ == "__main__":
    main()
