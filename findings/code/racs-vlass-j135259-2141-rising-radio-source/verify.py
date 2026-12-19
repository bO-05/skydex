#!/usr/bin/env python3
"""Standard-library verifier for H016 / RACS-VLASS J135259.29-214135.4."""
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
        assert hashlib.sha256(raw).hexdigest() == entry["sha256"]
        assert len(raw) == entry["bytes"]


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
    json.loads((ROOT / "measurements.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "searches.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "archive.json").read_text(encoding="utf-8"))
    rows = list(csv.DictReader((ROOT / "radio_photometry.csv").open(encoding="utf-8")))
    by_sb = {}
    for r in rows:
        if r["survey"] == "ASKAP" and r["included"] == "yes":
            sb = "SB" + r["source_file"].split(".SB")[1].split(".")[0]
            by_sb[sb] = r
    a, b = by_sb["SB23101"], by_sb["SB68302"]
    assert a["tile"] == b["tile"] and float(a["freq_MHz"]) == float(b["freq_MHz"])
    z_sig = (float(b["peak_mJy_beam"]) - float(a["peak_mJy_beam"])) / math.hypot(
        float(a["rms_mJy_beam"]), float(b["rms_mJy_beam"])
    )
    assert abs(z_sig - 26.70) < 0.015

    v3 = [r for r in rows if r["epoch_label"] == "3.2_QL"][0]
    a_pk = math.log(float(v3["peak_mJy_beam"]) / float(b["peak_mJy_beam"])) / math.log(3000.0 / 1367.5)
    a_int = math.log(float(v3["int_mJy"]) / float(b["peak_mJy_beam"])) / math.log(3000.0 / 1367.5)
    assert abs(a_pk - (-1.18)) < 0.03 and abs(a_int - (-0.68)) < 0.03

    md_path = ROOT / "racs-vlass-j135259-2141-rising-radio-source.md"
    if not md_path.is_file():
        md_path = ROOT.parents[1] / "racs-vlass-j135259-2141-rising-radio-source.md"
    md_text = md_path.read_text(encoding="utf-8")
    series = parse_plot_series(md_text)
    ask_sbs = ["SB23101", "SB36282", "SB38959", "SB40926", "SB56869", "SB68302"]
    exp_ask = [[round(float(by_sb[s]["mjd"]), 1), round(float(by_sb[s]["peak_mJy_beam"]), 3)] for s in ask_sbs]
    assert series["ASKAP RACS_1342-23 / 1357-18 (0.89–1.66 GHz)"] == exp_ask
    v_rows = [r for r in rows if r["survey"] == "VLASS"]
    exp_v = [[round(float(r["mjd"]), 1), float(r["peak_mJy_beam"])] for r in v_rows]
    assert series["VLASS 3 GHz (Quick Look)"] == exp_v
    print(f"VERIFIED H016: ASKAP diff=+{z_sig:.2f} sigma, alpha_peak={a_pk:.2f}, alpha_int={a_int:.2f}, plot & digests OK.")


if __name__ == "__main__":
    main()
