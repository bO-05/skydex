#!/usr/bin/env python3
"""Verify summary statistics of the 339-system Gaia DR4 candidate compact hierarchical triple catalog."""
from __future__ import annotations

import csv
import math
from pathlib import Path


def _fval(row: dict[str, str], key: str) -> float | None:
    raw = (row.get(key) or "").strip()
    if not raw or raw.lower() in {"none", "nan"}:
        return None
    return float(raw)


def _is_edge_on(row: dict[str, str], thresh: float = 0.35) -> bool:
    inc = _fval(row, "i_out_deg")
    return inc is not None and abs(math.cos(math.radians(inc))) <= thresh


def main() -> None:
    cat = Path(__file__).resolve().parent / "catalog.csv"
    rows = list(csv.DictReader(cat.open(encoding="utf-8")))

    m_hi_csv = [r for r in rows if (v := _fval(r, "m2_msun")) is not None and v >= 3.0]
    m_hi_gt3 = [r for r in rows if (v := _fval(r, "m2_msun")) is not None and v > 3.0]
    m_lo = [r for r in rows if (v := _fval(r, "m2_msun")) is not None and v < 3.0]
    m_none = [r for r in rows if _fval(r, "m2_msun") is None]
    m_low_ge3 = [r for r in m_hi_csv if (v := _fval(r, "m2_lower_msun")) is not None and v >= 3.0]
    non_dark_68 = [r for r in m_hi_gt3 if r.get("is_dark_companion") == "False"]
    non_dark_69 = [r for r in m_hi_csv if r.get("is_dark_companion") == "False"]
    m_flag_68 = [r for r in m_hi_gt3 if "M" in (r.get("nss_masses_flag") or "")]
    m_flag_69 = [r for r in m_hi_csv if "M" in (r.get("nss_masses_flag") or "")]
    in_bh = [r for r in rows if (r.get("in_bh_two_body_orbit") or "").lower() == "true"]

    tess_conf = [r for r in rows if "CONFIRMED" in (r.get("tess_verified_status") or "")]
    tess_dual = [r for r in rows if r.get("tess_verified_status") == "CONFIRMED_DUAL_EB"]
    tess_edge = [r for r in tess_conf if _is_edge_on(r)]
    tess_dual_edge = [r for r in tess_dual if _is_edge_on(r)]

    etv_pout = [
        r
        for r in rows
        if "CONFIRMED" in (r.get("etv_status") or "").upper()
        and ("POUT" in (r.get("etv_status") or "").upper() or "LTTE" in (r.get("etv_status") or "").upper())
    ]
    tic724 = next((r for r in rows if r.get("tic_id") == "72449166"), None)

    print(f"Total Gaia DR4 catalog systems         : {len(rows)}")
    print(f"Companion mass M2 >= 3 M_sun (CSV)     : {len(m_hi_csv)} ({len(m_hi_gt3)} strictly > 3.0)")
    print(f"Companion mass M2_lower >= 3 M_sun     : {len(m_low_ge3)}")
    print(f"Non-dark among M2 >= 3 (68 / 69)       : {len(non_dark_68)}/68 ({len(non_dark_69)}/69)")
    print(f"Gaia M-flagged among M2 >= 3 (68 / 69) : {len(m_flag_68)}/68 ({len(m_flag_69)}/69)")
    print(f"Companion mass M2 <  3 M_sun / missing : {len(m_lo)} / {len(m_none)}")
    print(f"In Gaia DR4 bh_two_body_orbit          : {len(in_bh)}/{len(rows)}")
    print(f"TESS confirmed (all / dual-EB)         : {len(tess_conf)} / {len(tess_dual)}")
    print(f"TESS edge-on |cos i_out| <= 0.35       : {len(tess_edge)}/{len(tess_conf)} ({len(tess_dual_edge)}/{len(tess_dual)} dual-EB)")
    print(f"Cataloged P_out-locked ETV/LTTE        : {len(etv_pout)}")
    if tic724:
        print(f"TIC 72449166 etv_status                : {tic724['etv_status']}")


if __name__ == "__main__":
    main()
