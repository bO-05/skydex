#!/usr/bin/env python3
"""Zero-network deterministic verifier for orthogon-ch32-jwst-cy34-substellar-discoveries (CH32 Mode 32A)."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECTED_PROTOCOL_SHA256 = "3eb2e727ec6a85fa1bcbfd9172085da37e3029ffd82bc156dbff4e0f754d48b5"


def _canonical_sha256(doc: dict) -> str:
    clean = {k: v for k, v in doc.items() if k != "protocol_sha256"}
    raw = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    proto = json.loads((HERE / "protocol.json").read_text(encoding="utf-8"))
    comp_sha = _canonical_sha256(proto)
    assert comp_sha == proto["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256
    sm = json.loads((HERE / "summary_metrics.json").read_text(encoding="utf-8"))
    assert sm["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256
    assert sm["id64_integrity_ok"] is True

    with (HERE / "candidates_catalog.csv").open("r", encoding="utf-8", newline="") as fh:
        crows = list(csv.DictReader(fh))
    assert len(crows) == 4
    for r in crows:
        assert float(r["p_global_ftest"]) < 0.01
        assert float(r["primary_nircam_fwhm_arcsec"]) <= 0.085
        assert r["is_extended"] == "False"
        assert r["nircam_psf_offset_null_36"] == "0/36"
        assert r["simbad_0p5as"] == "CLEAR"
        assert r["fulltext_lit"] == "CLEAR"

    with (HERE / "prism_controls_and_vetting.csv").open("r", encoding="utf-8", newline="") as fh:
        vrows = list(csv.DictReader(fh))
    assert len(vrows) == 14
    assert sum(1 for r in vrows if r["disposition"] == "PROMOTED_UNPUBLISHED_DISCOVERY") == 4
    assert sum(1 for r in vrows if r["disposition"] == "KNOWN_PRIOR_ART_RECOVERY") == 2
    assert all("None" not in r["emp_class"] for r in vrows)
    cat_p_by_slug = {r["slug"]: float(r["p_global_ftest"]) for r in crows}
    for vr in vrows:
        if vr["disposition"] == "PROMOTED_UNPUBLISHED_DISCOVERY":
            assert abs(float(vr["p_global_ftest"]) - cat_p_by_slug[vr["slug"]]) == 0.0

    with (HERE / "measurements.csv").open("r", encoding="utf-8", newline="") as fh:
        mrows = list(csv.DictReader(fh))
    assert len(mrows) >= 100

    print(f"Verified 4 Cycle-4 NEXUS discoveries, 14/14 vetting ledger, 0/144 offset-sky null & SHA-256 {comp_sha}")
    print("REPRODUCE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
