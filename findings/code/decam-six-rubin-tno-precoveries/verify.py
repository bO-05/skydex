#!/usr/bin/env python3
"""Offline standard-library verifier for the 6-object Rubin TNO archival precovery batch."""
import csv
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

    assert psv_text.startswith("# version=2022"), "ADES must start with # version=2022"
    assert "@" not in psv_text, "Personal email must not appear in public ADES file"
    assert not re.search(r"/(?:Users|home)/", psv_text), "Local path leak in ADES"
    data_rows = [
        l for l in psv_text.splitlines()
        if l.strip() and not l.startswith(("#", "!")) and not l.startswith(("permID", "provID"))
    ]
    assert len(data_rows) == 54, f"Expected 54 PSV rows, got {len(data_rows)}"

    # Check Unix LF line endings on orbits.csv
    raw_csv = (HERE / "orbits.csv").read_bytes()
    assert b"\r\n" not in raw_csv, "orbits.csv must use Unix LF line endings"
    with (HERE / "orbits.csv").open(encoding="utf-8") as f:
        orbit_rows = list(csv.DictReader(f))
    assert len(orbit_rows) == 6, f"Expected 6 rows in orbits.csv, got {len(orbit_rows)}"
    csv_by_desig = {r["designation"]: r for r in orbit_rows}

    total_w84 = 0
    for obj in meas["objects"]:
        d = obj["designation"]
        el = obj["orbit_mjd60000_bary"]
        a, e, q, Q = el["a_au"], el["e"], el["q_au"], el["Q_au"]
        assert abs(q - a * (1.0 - e)) < 1e-3
        assert abs(Q - a * (1.0 + e)) < 2e-2
        P_calc = (a ** 1.5) / math.sqrt(GM_SSB_FACTOR)
        assert abs(el["P_yr"] - P_calc) / P_calc < 2e-3
        n_calc = 360.0 / (P_calc * 365.25)
        assert abs(el["n_deg_day"] - n_calc) / n_calc < 2e-3
        assert el["i_err_deg"] > 0.0 and el["a_err_au"] > 0.0
        # Cross-check orbits.csv matches measurements.json
        cr = csv_by_desig[d]
        assert abs(float(cr["a_au"]) - a) < 1e-4 and abs(float(cr["e"]) - e) < 1e-5
        assert int(cr["n_w84"]) == obj["n_w84_obs"]
        # Cross-check per-object PSV row count
        psv_n = sum(1 for row in data_rows if row.split("|")[0].strip() == d)
        assert psv_n == obj["n_w84_obs"], f"{d} PSV count {psv_n} != {obj['n_w84_obs']}"
        res = obj["residuals_w84"]
        assert len(res) == obj["n_w84_obs"]
        total_w84 += len(res)
        rms_calc = math.sqrt(sum(r["sep_arcsec"] ** 2 for r in res) / len(res))
        assert abs(rms_calc - obj["rms_w84_arcsec"]) <= 0.002, f"{d} RMS mismatch"
        assert obj["chi2"] / obj["dof"] < 1.4
    assert total_w84 == 54
    assert len(archive["w84_exposures"]) == 54
    assert searches["skydex_dedup"]["name_hits"] == 0 and searches["skydex_dedup"]["coord_hits"] == 0
    for item in manifest["files"]:
        fp = HERE / item["file"]
        assert fp.is_file() and fp.stat().st_size == item["bytes"]
        assert hashlib.sha256(fp.read_bytes()).hexdigest() == item["sha256"]

    if MD_PATH.is_file():
        md = MD_PATH.read_text(encoding="utf-8")
        parts = md.split("---", 2)
        body = parts[2].strip() if len(parts) >= 3 else md
        words = len(body.split())
        assert 220 <= words <= 550, f"Body word count {words} outside 220..550 target"
        assert not re.search(r"\bsha[-_ ]?256\b", body, re.I), "SHA256 mentioned in prose"

    print(f"PASS {ENTRY_ID}: 6 Rubin TNOs, 54 W84 precovery obs, lead 2026 EX122 a={meas['objects'][0]['orbit_mjd60000_bary']['a_au']:.2f} AU (GM_SSB)")

if __name__ == "__main__":
    main()
