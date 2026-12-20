#!/usr/bin/env python3
"""Offline standard-library verifier for Skydex TNO bundle."""
import hashlib
import json
import math
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ENTRY_ID = HERE.name
MD_PATH = HERE.parent.parent / f"{ENTRY_ID}.md"
GM_SSB_FACTOR = 1.0013418312

def main() -> None:
    meas = json.loads((HERE / "measurements.json").read_text(encoding="utf-8"))
    searches = json.loads((HERE / "searches.json").read_text(encoding="utf-8"))
    archive = json.loads((HERE / "archive.json").read_text(encoding="utf-8"))
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    psv_text = (HERE / "astrometry.psv").read_text(encoding="utf-8")

    # 1. Verify ADES PSV structure & zero personal email/local paths
    assert psv_text.startswith("# version=2022"), "ADES must start with # version=2022"
    assert "@" not in psv_text, "Personal email must not appear in public ADES file"
    assert not re.search(r"/(?:Users|home)/", psv_text), "Local path leak in ADES"
    data_rows = [
        l for l in psv_text.splitlines()
        if l.strip() and not l.startswith(("#", "!")) and not l.startswith(("permID", "provID", "trkSub"))
    ]
    expected_n = meas["astrometry"]["n_w84_obs"]
    assert len(data_rows) == expected_n, f"Expected {expected_n} PSV rows, got {len(data_rows)}"

    # 2. Verify barycentric GM_SSB orbital identities at canonical epoch MJD 60000.0 TDB
    el = meas["orbit_mjd60000_bary"]
    a, e, q, Q = el["a_au"], el["e"], el["q_au"], el["Q_au"]
    assert abs(q - a * (1.0 - e)) < 1e-3, f"q mismatch: {q} vs {a*(1-e)}"
    assert abs(Q - a * (1.0 + e)) < 2e-2, f"Q mismatch: {Q} vs {a*(1+e)}"
    P_calc = (a ** 1.5) / math.sqrt(GM_SSB_FACTOR)
    assert abs(el["P_yr"] - P_calc) / P_calc < 2e-3, f"P_yr mismatch: {el['P_yr']} vs {P_calc}"
    n_calc = 360.0 / (P_calc * 365.25)
    assert abs(el["n_deg_day"] - n_calc) / n_calc < 2e-3, f"n mismatch: {el['n_deg_day']} vs {n_calc}"
    assert el["i_err_deg"] > 0.0 and el["a_err_au"] > 0.0

    # 3. Recompute 2D residual RMS directly from per-observation table
    res = meas["residuals_w84"]
    assert len(res) == expected_n, f"Residuals count {len(res)} != {expected_n}"
    rms_calc = math.sqrt(sum(r["sep_arcsec"] ** 2 for r in res) / len(res))
    assert abs(rms_calc - meas["fit_stats"]["rms_w84_arcsec"]) <= 0.002
    assert meas["fit_stats"]["chi2"] / meas["fit_stats"]["dof"] < 1.5

    # 4. Verify non-null DQ / off-epoch control records
    ctrls = meas["off_epoch_controls"]
    assert len(ctrls) >= 8
    for c in ctrls:
        assert isinstance(c["kept"], bool), f"Missing kept bool on {c}"
        assert c["dq_status"] in ("PASS", "FLAGGED"), f"Missing dq_status on {c}"
        assert isinstance(c["core_dq"], list), f"Missing core_dq list on {c}"
        assert (c["ls10_snr"] is not None) or (c["decam_ctrl_snr"] is not None), f"No control SNR on {c}"

    # 5. Verify search novelty, archive exposure count, and manifest integrity
    assert searches["skydex_dedup"]["name_hits"] == 0 and searches["skydex_dedup"]["coord_hits"] == 0
    assert len(archive["w84_exposures"]) == expected_n
    for item in manifest["files"]:
        fp = HERE / item["file"]
        assert fp.is_file() and fp.stat().st_size == item["bytes"]
        assert hashlib.sha256(fp.read_bytes()).hexdigest() == item["sha256"]

    # 6. Cross-check markdown body word count and absence of banned exhaust
    if MD_PATH.is_file():
        md = MD_PATH.read_text(encoding="utf-8")
        parts = md.split("---", 2)
        body = parts[2].strip() if len(parts) >= 3 else md
        words = len(body.split())
        assert 220 <= words <= 550, f"Body word count {words} outside 220..550 target"
        assert not re.search(r"\bsha[-_ ]?256\b", body, re.I), "SHA256 hash mentioned in prose"
        assert f"{a:.2f}" in md or f"{a:.3f}" in md, "Semi-major axis missing from markdown"

    print(f"PASS {ENTRY_ID}: {expected_n} W84 obs, a={a:.3f} AU (GM_SSB), q={q:.3f} AU, RMS={rms_calc:.3f}\", chi2/dof={meas['fit_stats']['chi2']}/{meas['fit_stats']['dof']}")

if __name__ == "__main__":
    main()
