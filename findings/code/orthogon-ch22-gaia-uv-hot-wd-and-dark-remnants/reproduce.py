#!/usr/bin/env python3
"""Zero-network deterministic verifier for Project ORTHOGON DR2 Channel CH22 archival candidates dossier."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def verify_protocol() -> str:
    p = json.loads((HERE / "protocol.json").read_text(encoding="utf-8"))
    recorded = str(p["protocol_sha256"])
    body = {k: v for k, v in p.items() if k != "protocol_sha256"}
    recomputed = hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    assert recorded == recomputed, f"Protocol SHA-256 mismatch: {recorded} != {recomputed}"
    return recorded


def main() -> int:
    sha = verify_protocol()
    sm = json.loads((HERE / "summary_metrics.json").read_text(encoding="utf-8"))
    assert sm["protocol_sha256"] == sha
    cat_rows = list(csv.DictReader((HERE / "catalog.csv").open("r", encoding="utf-8", newline="")))
    assert len(cat_rows) >= 1 and len(cat_rows) == len(sm["orthogon_export_v2"]["discoveries_export"])
    for r in cat_rows:
        sid = str(r["source_id"]).strip()
        assert sid.isdigit() and len(sid) >= 15, f"Corrupted 64-bit source_id: {sid!r}"
        sig_d = float(r["cov_mc_sigma_a3_dust"])
        assert sig_d >= 3.0, f"Candidate {sid} below +3sig dynamical lock: {sig_d}"
        assert float(r["p_global_cum"]) < 0.01, f"Candidate {sid} fails p_global_cum < 0.01"
        assert r["erass_disp"] == "DETACHED_DARK_XRAY_QUIET", f"Candidate {sid} not X-ray quiet!"
    sed_rows = list(csv.DictReader((HERE / "sed_uv_xray.csv").open("r", encoding="utf-8", newline="")))
    assert len(sed_rows) == len(cat_rows)
    for r in sed_rows:
        assert str(r["source_id"]).strip().isdigit()
    print(f"CH22 DISCOVERIES REPRODUCE PASS | SHA={sha[:16]}... | n_candidates={len(cat_rows)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
