#!/usr/bin/env python3
"""Zero-network deterministic verifier for orthogon-w6a-gaia-dr4-asb1-dark-remnants.

Verifies:
  1. Cryptographic SHA-256 tamper integrity of bundled `protocol.json`.
  2. Exact Shahaf+19/23 AMRF, joint AstroSpectroSB1 dynamical companion mass M2_dyn,
     photocenter-to-primary ratio a0/a1, and trials-corrected p_global across all 3 rows of `catalog.csv`.
  3. Clean bright-star SW SPHEREx saturation exclusion in `sed_photometry.csv` (zero <2.42 um SPHEREx
     rows on G < 12.0 stars!).
  4. Phase-0 blind positive (5/5 ASB1 + 3/3 Orbital kernel) and negative (7/7) controls + empirical nulls
     in `controls_and_nulls.csv`.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECTED_PROTOCOL_SHA256 = "1d2815135753800d3ddb9a816ddc8663bc0bb733b1a8a6d8168870ae4b80da0f"
N_W6A = 151926
N_CUM = 341558
AU_PER_DAY_KMS = 149597870.7 / 86400.0
FM_CONST = 86400.0 / (2.0 * math.pi * 1.3271244e11)


def _canonical_sha256(doc: dict) -> str:
    clean = {k: v for k, v in doc.items() if k != "protocol_sha256"}
    raw = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _solve_q_dark(amrf: float) -> float:
    q = max(amrf, amrf ** 3, 1e-6)
    for _ in range(25):
        op = 1.0 + q
        f = q * (op ** (-2.0 / 3.0)) - amrf
        df = (1.0 + q / 3.0) * (op ** (-5.0 / 3.0))
        q = max(1e-9, q - f / max(df, 1e-12))
    return q


def _p_global(p_single: float, n_trials: int) -> float:
    if p_single <= 0.0:
        return 0.0
    if p_single * n_trials < 1e-5:
        return float(p_single * n_trials)
    return float(1.0 - math.exp(n_trials * math.log1p(-min(p_single, 1.0 - 1e-15))))


def main() -> int:
    proto = json.loads((HERE / "protocol.json").read_text(encoding="utf-8"))
    comp_sha = _canonical_sha256(proto)
    assert comp_sha == proto["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256, "Protocol SHA mismatch"

    sm = json.loads((HERE / "summary_metrics.json").read_text(encoding="utf-8"))
    assert sm["protocol_sha256"] == EXPECTED_PROTOCOL_SHA256

    with (HERE / "catalog.csv").open("r", encoding="utf-8", newline="") as fh:
        cat = list(csv.DictReader(fh))
    assert len(cat) == 3, f"Expected 3 catalog rows, got {len(cat)}"

    g_by_sid = {}
    for row in cat:
        sid = int(row["source_id"])
        g_mag = float(row["g_mag"])
        g_by_sid[sid] = g_mag
        a0 = float(row["a0_mas"])
        plx = float(row["parallax_mas"])
        per = float(row["period_d"])
        ecc = float(row["ecc"])
        inc = float(row["inclination_deg"])
        k1 = float(row["k1_kms"])
        m1 = float(row["m1_msun"])

        amrf_calc = (a0 / plx) * (m1 ** (-1.0 / 3.0)) * ((per / 365.25) ** (-2.0 / 3.0))
        assert abs(amrf_calc - float(row["amrf_mc_med"])) <= 0.015, f"AMRF mismatch on {sid}"

        sin_i = abs(math.sin(math.radians(inc)))
        fm = FM_CONST * per * (k1 ** 3) * ((1.0 - ecc ** 2) ** 1.5)
        m2_dyn_calc = _solve_q_dark(((fm / (sin_i ** 3)) / m1) ** (1.0 / 3.0)) * m1
        assert abs(m2_dyn_calc - float(row["m2_dyn_mc_med"])) <= 0.05, f"M2_dyn mismatch on {sid}: {m2_dyn_calc} vs {row['m2_dyn_mc_med']}"

        a1_au = (k1 * per * math.sqrt(1.0 - ecc ** 2)) / (2.0 * math.pi * sin_i * AU_PER_DAY_KMS)
        a0_a1_calc = a0 / (a1_au * plx)
        assert abs(a0_a1_calc - float(row["a0_over_a1_med"])) <= 0.03, f"a0/a1 mismatch on {sid}: {a0_a1_calc} vs {row['a0_over_a1_med']}"

        sig_mc = float(row["sigma_above_a3_mc"])
        assert sig_mc >= 6.0, f"Significance below 6sig on {sid}: {sig_mc}"
        assert int(row["n_below_a3_100k"]) == 0, f"Non-zero MC draws below A3 on {sid}"
        p1 = 0.5 * math.erfc(sig_mc / math.sqrt(2.0))
        pg_w6a = _p_global(p1, N_W6A)
        pg_cum = _p_global(p1, N_CUM)
        assert pg_cum < 0.01, f"p_global_cum >= 0.01 on {sid}: {pg_cum}"
        assert abs(pg_w6a - float(row["p_global_w6a"])) <= max(1e-12, 0.05 * pg_w6a + 1e-12)
        assert abs(pg_cum - float(row["p_global_cum"])) <= max(1e-12, 0.05 * pg_cum + 1e-12)

    with (HERE / "sed_photometry.csv").open("r", encoding="utf-8", newline="") as fh:
        sed = list(csv.DictReader(fh))
    assert len(sed) >= 48, f"Too few SED points: {len(sed)}"
    n_spx = sum(1 for sr in sed if sr["source"] == "SPHEREx_DR1")
    assert n_spx >= 18, f"Expected >=18 SPHEREx_DR1 sub-band rows in sed_photometry.csv, got {n_spx}"
    for sr in sed:
        sid = int(sr["source_id"])
        if sr["source"] == "SPHEREx_DR1" and g_by_sid.get(sid, 99.0) < 12.0:
            assert float(sr["wl_um"]) >= 2.42, f"Unskipped saturated SW SPHEREx row on G<12 star {sid}: {sr}"

    with (HERE / "controls_and_nulls.csv").open("r", encoding="utf-8", newline="") as fh:
        ctrls = list(csv.DictReader(fh))
    n_pos = sum(1 for r in ctrls if r["category"] == "POS_ASB1_CONTROL" and r["passed"] == "True")
    n_orb = sum(1 for r in ctrls if r["category"] == "POS_ORBITAL_KERNEL" and r["passed"] == "True")
    n_neg = sum(1 for r in ctrls if r["category"] == "NEG_CONTROL" and r["passed"] == "True")
    assert n_pos == 5 and n_orb == 3 and n_neg == 7, f"Control count mismatch: pos={n_pos} orb={n_orb} neg={n_neg}"

    print(
        f"REPRODUCE_OK | {len(cat)} flagship Two-Lock dark remnants | {len(sed)} clean SED pts "
        f"| controls=5/5 ASB1 + 3/3 Orb + 7/7 Neg | protocol_sha256={comp_sha[:12]}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
