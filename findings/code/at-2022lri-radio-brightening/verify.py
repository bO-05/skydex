"""Verify the AT 2022lri derived tables offline. Standard library, Python 3.9+."""
import calendar
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
MJD0 = dt.datetime(1858, 11, 17)


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def require(ok, what):
    if not ok:
        raise ValueError(what)


def sexa(s):
    a, b, c = map(float, s.split(":"))
    return math.copysign(abs(a) + b/60 + c/3600, a)


def separation(p, q):
    a, d, b, e = map(math.radians, (*p, *q))
    half = math.hypot(math.sin((d-e)/2), math.sqrt(math.cos(d)*math.cos(e))*math.sin((a-b)/2))
    return 7200*math.degrees(math.asin(half))


def mjd(t):
    return MJD0 + dt.timedelta(days=float(t))


def point(t, f, err):
    elapsed = (t-dt.datetime(t.year, 1, 1)).total_seconds()
    year = t.year + elapsed/(86400*(365+calendar.isleap(t.year)))
    return [round(value, 4) for value in (year, f, err)]


def check_plot(expected):
    # Read just this entry's inline numeric triples, preserving series boundaries.
    entry = HERE.parent.parent / (HERE.name + ".md")
    header = entry.read_text(encoding="utf-8").split("---\n", 2)[1]
    plot = header.split("\nviewer_data:\n")[1].split("\n  plot:\n")[1].split("\nreproduce:")[0]
    series = []
    for line in plot.split("\n    series:\n")[1].splitlines():
        if line.startswith("      - label:"):
            series.append([])
        elif line.startswith("          - "):
            series[-1].append(json.loads(line.strip()[2:]))
    require(series == expected, "viewer_data.plot series or points differ from measurements")
    print("Matched viewer_data.plot:", len(series), "series,", sum(map(len, series)), "points")


def main():
    for line in (HERE / "sha256.txt").read_text().splitlines():
        digest, name = line.split()
        require(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, name)
    data = json.loads((HERE / "inputs.json").read_text())
    methods = data["methods"]
    print("Method parameters:", methods)
    radio = data["radio_deg"]
    ra, dec = data["tns_sexagesimal"]
    opt = [15*sexa(ra), sexa(dec)]
    z = data["alerce"]
    require(separation(opt, data["tns_deg"]) < 1e-6, "TNS coordinates")
    print("Radio", radio, "TNS", opt, "offset (arcsec)", separation(radio, opt))
    print(z["oid"], "offset (arcsec)", separation(radio, (z["meanra"], z["meandec"])))
    dates = {"TNS": dt.datetime.fromisoformat(data["tns_discovery_utc"]),
             **{key: mjd(z[key]) for key in ("mjdstarthist", "firstmjd")}}
    stamp, checks = rows("stamps.csv"), rows("check.csv")
    require(len(stamp) == len(checks) == len(data["tiles"]) == 3, "VLASS coverage")
    fluxes = []
    plot = [[]]
    for s, c, tile in zip(stamp, checks, data["tiles"]):
        t = dt.datetime.fromisoformat(c["utc"])
        require(tile.startswith(c["epoch"]+".ql.") and s["epoch"] == c["epoch"]
                and str(t.date()) == s["date"] and float(c["GHz"]) == 3, tile)
        f, g, peak, mad = (float(c[k]) for k in
                           ("radio_mJy_beam", "tns_mJy_beam", "max3_mJy_beam", "mad_mJy_beam"))
        noise = methods["mad_scale"]*mad
        old, err, old_peak = (float(s[k]) for k in
                              ("flux_mJy_beam", "rms_mJy_beam", "peak3x3_mJy_beam"))
        plot[0].append(point(t, f, noise))
        print(c["epoch"], t, "GHz", c["GHz"], "beam", c["major_as"], c["minor_as"],
              "radio, optical, peak, noise", f, g, peak, noise,
              "S/N", f/noise, g/noise, "plot", plot[0][-1])
        print(" Unverified stamp, noise, S/N, max, fractional difference", old, err, old/err, old_peak, f/old-1)
        require(abs(old_peak-peak) < 0.01 and noise > 0 and err > 0, "peak or noise")
        cut = methods["sn_min"]
        sn = [f/noise, g/noise, old/err]
        require(min(sn) >= cut if c == checks[-1] else max(map(abs, sn)) < 3, c["epoch"])
        fluxes.append((f, noise))
    for label, date in dates.items():
        days = (t-date).total_seconds()/86400
        print(label, date, "observer days, Julian years to VLASS", days, days/365.25)
    require(stamp[1]["date"] < str(dates["TNS"].date()) < stamp[2]["date"], "bracket")
    prev, prev_err = fluxes[-2]
    print("Last minus penultimate, independent noise only", f-prev, math.hypot(noise, prev_err))
    print("Earlier 3 x noise scales", [3*sigma for _, sigma in fluxes[:-1]])

    mid = data["mid"]
    offsets, noises = zip(*mid["separation_arcsec_noise_mJy_beam"])
    require(min(offsets) > methods["racs_match_as"] and
            max(offsets) <= 60*methods["racs_cone_arcmin"], "RACS distances")
    print("RACS-mid", mid["sbid"], [mjd(a) for a in mid["mjd"]], "components", len(offsets),
          "closest", min(offsets), "median, 5 x median", median(noises), cut*median(noises))
    for band, field in data["other_racs"].items():
        offsets, noises = zip(*field["separation_arcsec_noise_mJy_beam"])
        require(min(offsets) > methods["racs_match_as"] and
                max(offsets) <= 60*methods["racs_cone_arcmin"], band+" distances")
        print("RACS-"+band, field["MHz"], "MHz", mjd(field["mjd"]) if "mjd" in field else "undated",
              "components", len(offsets), "closest", min(offsets), "5 x median", cut*median(noises))
    inventory = data["askap_sbid_mjd_quality"]
    askap = rows("askap.csv")
    require([r["cube"] for r in askap] == ["560341", "589338"], "ASKAP coverage")
    print("CASDA footprints, SBIDs, measured, remaining", len(inventory), len({v[0] for v in inventory.values()}),
          len(askap), len(inventory)-len(askap))
    later = {k: sb for k, (sb, start, quality) in inventory.items()
             if start is not None and mjd(start) > t and quality == "GOOD"}
    print("Dated GOOD cubes after last VLASS visit", later)
    require(set(later.values()) == {r["sbid"] for r in askap}, "later scheduling blocks")
    for r in askap:
        key = "cube-"+r["cube"]
        a = mjd(r["mjd"])
        require(inventory[key] == [r["sbid"], float(r["mjd"]), r["quality"]]
                and str(a.date()) == r["date"] and a > t and int(r["nMC"]) == 300, key)
        freq = 2*299.792458/(float(r["em_min_m"])+float(r["em_max_m"]))
        require(round(freq) == int(r["MHz"]) and r["quality"] == "GOOD", "archive metadata")
        amp, sigma, prior, offset = (float(r[k]) for k in
                                    ("S_fixed_mJy", "sigma_mJy", "old_sigma_mJy", "free_offset_arcsec"))
        major, minor = map(float, r["beam"].split("x"))
        indices = [math.log(amp/ref)/math.log(freq/3000) for ref in (peak, f, old)]
        plot.append([point(a, amp, sigma)])
        print("Index range", min(indices), max(indices))
        print(key, a, r["sbid"], r["quality"], freq, "MHz", "samples", r["nMC"],
              "fit, noise, S/N", amp, sigma, amp/sigma, "prior noise, S/N", prior, amp/prior,
              "beam", major, minor, "offset (arcsec, major axes)", offset, offset/major,
              "indices vs peak, radio, stamp", indices, "plot", plot[-1][0])
        low, high = methods["alpha_range"]
        require(amp/max(sigma, prior) >= cut and min(sigma, prior) > 0 and 0 <= offset <= major
                and all(low <= v <= high for v in indices), key+" numerical screen")
    check_plot(plot)
    print("PASS: table and plot checks. No ASKAP image refit or survey trials calculation.")


if __name__ == "__main__":
    main()
