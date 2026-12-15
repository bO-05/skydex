"""Zero-network deterministic verifier for LSPM J1620+2044 (orthogon-w12a-gaia-dr4-highgof-wd-dark-companions)."""
import hashlib
import json
import pathlib
import sys
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent if (HERE.name == "code" and (HERE.parent / "protocol.json").exists()) else HERE
EXPECTED_PROTO_SHA = "5ceec2995d5294a59081132f02b2a2654f0604baff4ada57bd52d613336de51d"


def main() -> int:
    sha = hashlib.sha256((BASE / "protocol.json").read_bytes()).hexdigest()
    if sha != EXPECTED_PROTO_SHA:
        print(f"FAIL: protocol.json SHA-256 mismatch: {sha} != {EXPECTED_PROTO_SHA}")
        return 1

    meas = pd.read_csv(BASE / "measurements.csv")
    spx = pd.read_csv(BASE / "spherex_sed.csv", dtype={"source_id": str})
    vet = pd.read_csv(BASE / "vetted_triggers.csv", dtype={"source_id": str})
    ctrls = pd.read_csv(BASE / "controls_and_nulls.csv")
    summ = json.loads((BASE / "summary_metrics.json").read_text(encoding="utf-8"))

    assert len(ctrls) == 9 and ctrls["passed"].all(), "Controls/nulls check failed!"
    assert len(meas) == 6, f"Expected 6 eccentricity rows, got {len(meas)}"
    assert (meas["m2_min_m1_0p483_msun"] > 0.075).all(), "M2_min must exceed substellar 0.075 Msun across all e!"
    assert (meas["m2_min_m1_0p600_msun"] > 0.075).all()
    assert abs(float(meas["m2_min_m1_0p483_msun"].min()) - float(summ["physical_locks"]["m2_min_all_e_m1_0p483_msun"])) < 1e-4
    assert abs(float(meas["m2_min_m1_0p600_msun"].min()) - float(summ["physical_locks"]["m2_min_all_e_m1_0p600_msun"])) < 1e-4

    assert len(spx) == 6 and all(s == "1202123726533582848" for s in spx["source_id"])
    assert int(spx["n_meas"].sum()) == 57, f"Expected 57 valid SPHEREx measurements, got {int(spx['n_meas'].sum())}"
    assert len(vet) == 8 and int(vet["verdict"].str.contains("PROMOTED").sum()) == 1
    assert not (vet["min_nb_sep_as"] >= 99.0).any(), "Sentinel 99.9 found in vetted_triggers.csv!"
    for sid in vet["source_id"]:
        assert sid.isdigit() and len(sid) >= 15, f"Corrupted 64-bit source_id: {sid}"

    for fn in ("protocol.json", "measurements.csv", "spherex_sed.csv", "vetted_triggers.csv", "controls_and_nulls.csv", "summary_metrics.json", "reproduce.py"):
        p1, p2 = BASE / fn, BASE / "code" / fn
        if p2.exists():
            assert p1.read_bytes() == p2.read_bytes(), f"Mirror drift: {fn}"

    pl = summ["physical_locks"]
    print(
        f"REPRODUCE_OK | protocol={sha[:12]} | LSPM J1620+2044 (1202123726533582848, d={summ['target']['dist_pc']}pc) "
        f"| M2>={pl['m2_min_all_e_m1_0p483_msun']} (all e) / {pl['m2_min_circ_m1_0p483_msun']} (circ) Msun "
        f"| IPD={pl['ipd_gof_harmonic_amplitude']} (|dPA|={pl['dpa_ipd_accel_deg']}deg) | SPHEREx_chi2_0.10M={pl['spherex_chi2_0p10m_d24']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
