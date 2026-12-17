#!/usr/bin/env python3
"""Deterministic zero-network reproduction verifier for Project ORTHOGON CH29 discovery dossier."""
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
            assert 0.0 <= float(row["gal_l_deg"]) < 179.9442, f"Non-Eastern candidate {sid}"
            assert row.get("erosita_status") == "OUTSIDE_ERASS_DE_FOOTPRINT", f"eROSITA footprint honesty violated on {sid}"
            if row.get("simbad_alias"):
                assert float(row["simbad_sep_arcsec"]) <= 0.5, f"SIMBAD alias > 0.5 arcsec on {sid}"
            rows.append(row)
    assert len(rows) == int(sm["n_candidates"]) and len(rows) >= 1, "Candidate count mismatch"

    n_ctrl = 0
    with (HERE / "controls_and_nulls.csv").open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            n_ctrl += 1
            assert row["status"] == "PASS", f"Failed control/null row: {row}"

    print(f"CH29 DISCOVERY REPRODUCE PASS | sha={calc_sha[:12]} | candidates={len(rows)} | controls_and_nulls={n_ctrl}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
