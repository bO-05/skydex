#!/usr/bin/env python3
"""Deterministic zero-network reproduction verifier for Project ORTHOGON CH33 discovery dossier."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _canonical_sha256(doc: dict) -> str:
    clean = {k: v for k, v in doc.items() if k != "protocol_sha256"}
    raw = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    proto = json.loads((HERE / "protocol.json").read_text(encoding="utf-8"))
    calc_sha = _canonical_sha256(proto)
    assert calc_sha == proto["protocol_sha256"], "protocol.json SHA mismatch"

    sm = json.loads((HERE / "summary_metrics.json").read_text(encoding="utf-8"))
    assert sm["protocol_sha256"] == calc_sha, "summary_metrics.json SHA mismatch"

    rows = []
    with (HERE / "catalog.csv").open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = str(row["source_id"]).strip()
            assert sid.isdigit() and len(sid) >= 15, f"Corrupted 64-bit source_id: {sid!r}"
            assert float(row["p_global_cum"]) < float(proto["stage2_vetting_params"]["p_global_max"]), f"p_global_cum >= 0.01 on {sid}"
            assert 500.0 < float(row["dist_pc"]) <= 1500.0, f"Distance outside 500-1500 pc shell on {sid}"
            assert row.get("cov_mode") == "FULL_CHOLESKY_12X12", f"Non-FULL12 cov_mode on {sid}"
            assert float(row["galex_sep_arcsec"]) <= float(proto["stage2_vetting_params"]["uv_colocation_max_arcsec"]), "GALEX sep exceeds 2.0 arcsec cap"
            rows.append(row)
    assert len(rows) == int(sm["n_candidates"]) and len(rows) == 1, "Candidate count mismatch"

    # Verify AllWISE UL-honesty in sed_and_spherex.csv (W3/W4 must NOT be listed as detected magnitudes!)
    with (HERE / "sed_and_spherex.csv").open("r", encoding="utf-8", newline="") as fh:
        srows = list(csv.DictReader(fh))
        assert len(srows) == 1
        assert "w3_mag" not in srows[0] and "w4_mag" not in srows[0], "AllWISE ph_qual=U upper-limit violation!"

    n_ctrl = 0
    with (HERE / "controls_and_nulls.csv").open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            n_ctrl += 1
            assert row["status"] == "PASS", f"Failed control/null row: {row}"

    print(f"REPRODUCE_OK | CH33 DISCOVERY | sha={calc_sha[:12]} | candidates={len(rows)} | controls_and_nulls={n_ctrl}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
