#!/usr/bin/env python3
"""Standard-library verification script for AT 2021yky delayed GHz radio turn-on."""
import csv
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_manifest():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    for entry in manifest["files"]:
        p = ROOT / entry["path"]
        assert p.is_file(), f"Missing file: {entry['path']}"
        raw = p.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        assert digest == entry["sha256"], f"Digest mismatch on {entry['path']}"
        assert len(raw) == entry["bytes"], f"Size mismatch on {entry['path']}"
    return manifest


def parse_plot_series(md_text):
    series = {}
    cur = None
    in_plot = False
    for ln in md_text.splitlines():
        if ln.startswith("  plot:"):
            in_plot = True
            continue
        if in_plot and ln and not ln.startswith(" "):
            break
        if not in_plot:
            continue
        m_lbl = re.match(r"\s+- label:\s*(.+)", ln)
        if m_lbl:
            cur = m_lbl.group(1).strip()
            series[cur] = []
            continue
        m_pt = re.match(r"\s+- \[([+-]?\d+(?:\.\d+)?),\s*([+-]?\d+(?:\.\d+)?)\]", ln)
        if m_pt and cur is not None:
            series[cur].append([float(m_pt.group(1)), float(m_pt.group(2))])
    return series


def main():
    check_manifest()
    meas = json.loads((ROOT / "measurements.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "searches.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "archive.json").read_text(encoding="utf-8"))
    rows = list(csv.DictReader((ROOT / "radio_photometry.csv").open(encoding="utf-8")))
    peak_mjd = float(meas["literature_gap"]["optical_peak_mjd"])
    dl_cm = float(meas["literature_gap"]["luminosity_distance_Mpc"]) * 3.085677581e24
    z = float(meas["literature_gap"]["redshift"])

    by_sb = {}
    for r in rows:
        if r["survey"] == "ASKAP" and r["included"] == "yes":
            sb = r["source_file"].split(".SB")[1].split(".")[0]
            by_sb["SB" + sb] = r
    a, b = by_sb["SB20494"], by_sb["SB67659"]
    assert a["tile"] == b["tile"] and float(a["freq_MHz"]) == float(b["freq_MHz"])
    df = float(b["peak_mJy_beam"]) - float(a["peak_mJy_beam"])
    df_err = math.hypot(float(a["rms_mJy_beam"]), float(b["rms_mJy_beam"]))
    z_sig = df / df_err
    assert abs(z_sig - 7.46) < 0.05, f"Unexpected ASKAP sigma {z_sig}"

    v32_se = [r for r in rows if r["epoch_label"] == "3.2_SE"][0]
    s3_se = float(v32_se["peak_mJy_beam"])
    es3_se = float(v32_se["rms_mJy_beam"])
    s137 = float(b["peak_mJy_beam"])
    es137 = float(b["rms_mJy_beam"])
    l_nu = 4.0 * math.pi * (dl_cm ** 2) * (s3_se * 1e-26) / (1.0 + z)
    assert abs(l_nu / 5.36e29 - 1.0) < 0.02, f"Unexpected L_nu {l_nu}"
    alpha = math.log(s3_se / s137) / math.log(3000.0 / 1367.5)
    ealpha = math.hypot(es3_se / s3_se, es137 / s137) / math.log(3000.0 / 1367.5)
    assert abs(alpha - 1.00) < 0.02 and abs(ealpha - 0.12) < 0.02

    md_path = ROOT / "at2021yky-delayed-ghz-radio-rebrightening.md"
    if not md_path.is_file():
        md_path = ROOT.parents[1] / "at2021yky-delayed-ghz-radio-rebrightening.md"
    md_text = md_path.read_text(encoding="utf-8")
    series = parse_plot_series(md_text)
    vlass_se = [r for r in rows if r["survey"] == "VLASS" and r["epoch_label"].endswith("_SE")]
    expected_vlass = [[round(float(r["mjd"]) - peak_mjd, 1), float(r["peak_mJy_beam"])] for r in vlass_se]
    assert series["VLASS 3 GHz (SE iter3)"] == expected_vlass, "VLASS plot mismatch"
    ask_tile = [r for r in rows if r["survey"] == "ASKAP" and r["tile"] == "RACS_0100+28" and r["included"] == "yes"]
    expected_ask = [[round(float(r["mjd"]) - peak_mjd, 1), float(r["peak_mJy_beam"])] for r in ask_tile]
    assert series["ASKAP RACS_0100+28 (0.94–1.66 GHz)"] == expected_ask, "ASKAP plot mismatch"

    print(f"VERIFIED H004/AT2021yky: ASKAP diff=+{z_sig:.2f} sigma, L_3GHz={l_nu:.3e} erg/s/Hz, alpha={alpha:+.2f}+-{ealpha:.2f}, plot & digests OK.")


if __name__ == "__main__":
    main()
