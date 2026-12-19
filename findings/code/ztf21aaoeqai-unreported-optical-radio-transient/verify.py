#!/usr/bin/env python3
"""Standard-library verifier for H005 / P5R012 / ZTF21aaoeqai."""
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


def wmean(rows):
    w = [1.0 / (float(r["rms_mJy_beam"]) ** 2) for r in rows]
    f = [float(r["peak_mJy_beam"]) for r in rows]
    tot = sum(w)
    return sum(wi * fi for wi, fi in zip(w, f)) / tot, tot ** -0.5


def main():
    check_manifest()
    meas = json.loads((ROOT / "measurements.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "searches.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "archive.json").read_text(encoding="utf-8"))
    rows = list(csv.DictReader((ROOT / "radio_photometry.csv").open(encoding="utf-8")))
    by_sb = {}
    for r in rows:
        if r["survey"] == "ASKAP" and r["included"] == "yes":
            sb = "SB" + r["source_file"].split(".SB")[1].split(".")[0]
            by_sb[sb] = r

    a, b = by_sb["SB21675"], by_sb["SB67626"]
    assert a["tile"] == b["tile"] and float(a["freq_MHz"]) == float(b["freq_MHz"])
    z_sig = (float(b["peak_mJy_beam"]) - float(a["peak_mJy_beam"])) / math.hypot(
        float(a["rms_mJy_beam"]), float(b["rms_mJy_beam"])
    )
    assert abs(z_sig - 9.49) < 0.03

    a2, b2 = by_sb["SB21850"], by_sb["SB67725"]
    assert a2["tile"] == b2["tile"]
    z_pair = (float(b2["peak_mJy_beam"]) - float(a2["peak_mJy_beam"])) / math.hypot(
        float(a2["rms_mJy_beam"]), float(b2["rms_mJy_beam"])
    )
    assert abs(z_pair - 8.70) < 0.03

    f943, e943 = wmean([by_sb["SB56735"], by_sb["SB56736"]])
    f1367, e1367 = wmean([by_sb["SB67626"], by_sb["SB67725"]])
    v3 = [r for r in rows if r["epoch_label"] == "3.2_QL"][0]
    s3, es3 = float(v3["peak_mJy_beam"]), float(v3["rms_mJy_beam"])
    a_pk = math.log(s3 / f1367) / math.log(3000.0 / 1367.5)
    ea_pk = math.hypot(es3 / s3, e1367 / f1367) / math.log(3000.0 / 1367.5)
    a_int = math.log(float(v3["int_mJy"]) / f1367) / math.log(3000.0 / 1367.5)
    assert abs(f943 - 2.60) < 0.02 and abs(e943 - 0.15) < 0.02
    assert abs(f1367 - 2.58) < 0.02 and abs(e1367 - 0.16) < 0.02
    assert abs(a_pk - 0.29) < 0.02 and abs(ea_pk - 0.10) < 0.02 and abs(a_int - 0.56) < 0.03

    host = meas["host_dr10"]
    alerts = meas["ztf21aaoeqai_alerts"]
    r_peak = min(x["magpsf"] for x in alerts if x["band"] == "r")
    g_peak = min(x["magpsf"] for x in alerts if x["band"] == "g")
    dr = host["r_mag"] - r_peak
    dg = host["g_mag"] - g_peak
    assert abs(dr - 3.703) < 0.01 and abs(dg - 3.782) < 0.01

    md_path = ROOT / "ztf21aaoeqai-unreported-optical-radio-transient.md"
    if not md_path.is_file():
        md_path = ROOT.parents[1] / "ztf21aaoeqai-unreported-optical-radio-transient.md"
    md_text = md_path.read_text(encoding="utf-8")
    series = parse_plot_series(md_text)
    ask_sbs = ["SB21675", "SB35624", "SB38950", "SB56735", "SB67626"]
    exp_ask = [[round(float(by_sb[s]["mjd"]), 1), float(by_sb[s]["peak_mJy_beam"])] for s in ask_sbs]
    assert series["ASKAP RACS_1125-23 / 1102-23 (0.89–1.66 GHz)"] == exp_ask
    v_rows = [r for r in rows if r["survey"] == "VLASS"]
    exp_v = [[round(float(r["mjd"]), 1), float(r["peak_mJy_beam"])] for r in v_rows]
    assert series["VLASS 3 GHz (Quick Look)"] == exp_v
    print(f"VERIFIED H005: ASKAP diff=+{z_sig:.2f} sigma, pair=+{z_pair:.2f} sigma, alpha24={a_pk:+.2f}+-{ea_pk:.2f}, dr=+{dr:.2f} mag, plot & digests OK.")


if __name__ == "__main__":
    main()
