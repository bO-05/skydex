"""Rebuild measurements from text extracts with Python 3.10+ and no network."""
import argparse
import csv
import datetime as dt
import hashlib
import json
import math
import struct
from collections import defaultdict, Counter
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent
MJD0 = dt.date(1858, 11, 17)


def read(name):
    return json.loads((ROOT / (name + ".json")).read_text())


def rows(name):
    with (ROOT / (name + ".csv")).open(newline="") as f:
        return list(csv.DictReader(f))


def day(mjd):
    return MJD0 + dt.timedelta(days=math.floor(float(mjd)))


def sep(p, q):
    a, b, c, d = map(math.radians, (*p, *q))
    hav = math.sin((b-d)/2)**2 + math.cos(b)*math.cos(d)*math.sin((a-c)/2)**2
    return 7200 * math.degrees(math.asin(math.sqrt(hav)))


def noise(xs):
    m = median(xs)
    return 1.4826 * median(abs(x - m) for x in xs)


def estimate(pairs):
    x, e = zip(*pairs)
    err = e[0] if len(x) == 1 else 1.253 * max(median(e), noise(x)) / math.sqrt(len(x))
    return median(x), err, len(x)


def contrast(a, b):
    return a[0] - b[0], math.hypot(a[1], b[1])


def sample(img, x, y):
    return sum(img[j][k]*(1-abs(k-x))*(1-abs(j-y))
               for j in (math.floor(y), math.floor(y)+1) for k in (math.floor(x), math.floor(x)+1))


def projected(meta, ep):
    """FITS SIN projection for the identity PC matrices, ignoring FK5/ICRS frame bias."""
    hdr = ep["header"]
    assert [float(hdr[k]) for k in ("PC1_1","PC1_2","PC2_1","PC2_2")] == [1,0,0,1]
    assert hdr["CTYPE1"] == "'RA---SIN'" and hdr["CTYPE2"] == "'DEC--SIN'"
    assert math.isclose(float(hdr["CRVAL3"])/1e9, meta["ghz"])
    assert math.isclose(float(hdr["CDELT2"])*3600, meta["pixel_arcsec"])
    assert hdr["DATE-OBS"].strip("'") == ep["utc"]
    for key, axis in [("BMAJ","major"), ("BMIN","minor")]:
        assert round(3600*float(hdr[key]), 3) == ep[axis]
    da = math.radians(meta["ra"]-float(hdr["CRVAL1"]))
    b0, b = math.radians(float(hdr["CRVAL2"])), math.radians(meta["dec"])
    u = math.cos(b)*math.sin(da)
    v = math.sin(b)*math.cos(b0)-math.cos(b)*math.sin(b0)*math.cos(da)
    return [math.degrees(t)/float(hdr["CDELT"+i])+float(hdr["CRPIX"+i])-1
            - round(meta[k])+meta["stamp_h"] for i,k,t in [("1","x",u), ("2","y",v)]]


def radio(meta):
    h = meta["stamp_h"]
    x, y = (h + meta[k] - round(meta[k]) for k in ("x", "y"))
    print("Cutout width, arcsec/pixel, target pixel (zero based)", 2*h+1, meta["pixel_arcsec"], x, y)
    ra_s, dec_s = meta["ra"] * 240, meta["dec"] * 3600
    name = (f"J{int(ra_s//3600):02d}{int(ra_s//60%60):02d}{ra_s%60:05.2f}"
            f"+{int(dec_s//3600):02d}{int(dec_s//60%60):02d}{dec_s%60:04.1f}")
    print("VLASS", name, "ICRS", meta["ra"], meta["dec"], "GHz", meta["ghz"])
    data = read("measurements")
    values, sky = [], []
    for ep, row in zip(meta["epochs"], data["epochs"], strict=True):
        assert row["epoch"] == ep["epoch"]
        assert ep["filename"] == ep["url"].rsplit("/", 1)[1]
        assert ep["epoch"]+".ql."+meta["tile"] in ep["filename"]
        assert len(bytes.fromhex(ep["sha256"])) == 32
        sx, sy = projected(meta, ep)
        v = row["common_peak"]
        sigma = 1.4826 * row["mad"]
        assert math.isclose(sigma, row["rms"])
        values.append((v, sigma))
        sky.append(row["sky_peak"])
        print(ep["epoch"], ep["utc"], ep["major"], ep["minor"],
              f"{v:.3f} ± {sigma:.3f} mJy/beam, S/N {v/sigma:.2f}")
        print(f"Projected shift {math.hypot(sx-x, sy-y):.3f} arcsec, sky-position {sky[-1]:.3f},"
              f" S/N {sky[-1]/sigma:.2f}")
        fit = row["gaussian"]
        offset = math.hypot(fit["dx"], fit["dy"])
        print(f"Fit offset {offset:.2f} arcsec, FWHM {fit['major']:.2f} × {fit['minor']:.2f},"
              f" off-position maxima >= central {row['off_matches']}/{row['off_windows']}")
        if v >= 5*sigma:
            assert row["off_matches"] == 0
    assert [f/p[1] >= 5 for f,p in zip(sky, values)] == [True, True, False, False]
    assert [v/s >= 5 for v, s in values] == [True, True, False, False]
    assert max(range(len(values)), key=lambda i: values[i][0]) == 1
    for a, b in [(1, 0), (1, 2), (1, 3)]:
        delta, err = contrast(values[a], values[b])
        inflated = math.hypot(err, .10*values[a][0], .10*values[b][0])
        net = delta - data["epochs"][a]["background"] + data["epochs"][b]["background"]
        print(f"E{a+1} minus E{b+1}: {delta:.3f} ± {err:.3f}, {delta/err:.2f} local,"
              f" {delta/inflated:.2f} with 10%, sky-subtracted {net:.3f}")
        if b == 2:
            off = data["outside_2020_minus_2023"]
            count = sum(math.hypot(i-x, j-y) > 12 for i in range(2*h+1) for j in range(2*h+1))
            assert count == off["count"] and off["maximum"] < delta
            print(f"Outside maximum {off['maximum']:.3f}, 0 of {count} as large as the drop")
    for key, r in data["other_radio"].items():
        snr = r["center_mJy_beam"]/r["rms_mJy_beam"]
        print(key, r["MHz"], "MHz", r["beam_arcsec"], "arcsec", f"{snr:.2f} sigma")
        assert abs(snr) < 5
    return dt.date.fromisoformat(meta["epochs"][1]["utc"][:10])


def optical(high, pos, host):
    def key(r):
        return r["field"], int(r["ccdid"], 0), int(r["qid"], 0), r["filtercode"], r["expid"]

    images = rows("seeing")
    seeing = {key(r): float(r["seeing"]) for r in images}
    data = rows("ztf")
    clean = [r for r in data if int(r["catflags"]) == 0]
    field = [r for r in clean if r["field"] == "824"]
    selected = [r for r in field if 0 < seeing[key(r)] <= 2.5]
    print("ZTF total, flagged, clean by field, seeing rejected, used", len(data),
          len(data)-len(clean), Counter(r["field"] for r in clean), len(field)-len(selected), len(selected))

    def nightly(sample, band):
        groups = defaultdict(list)
        for r in sample:
            if r["filtercode"] == "z" + band:
                groups[day(r["mjd"])].append((float(r["mag"]), float(r["magerr"])))
        return {d: tuple(map(median, zip(*pairs))) for d, pairs in sorted(groups.items())}

    def near(d):
        return abs((d-high).days) <= 4

    def periods(nights):
        return [estimate([p for d, p in nights.items() if accept(d)])
                for accept in (lambda d: 2018 <= d.year <= 2019, near, lambda d: 2023 <= d.year <= 2025)]

    print("High window", high-dt.timedelta(days=4), high+dt.timedelta(days=4))
    for band in "gri":
        nights = nightly(selected, band)
        early, peak, late = periods(nights)
        delta, err = contrast(early, peak)
        print(band, "early, high, late", *(f"{m:.3f} ± {e:.3f} ({n})" for m,e,n in (early,peak,late)))
        print(f"brightening {delta:.3f} ± {err:.3f}, flux ratio {10**(.4*delta):.2f}",
              "brightest night", min(nights, key=lambda d: nights[d][0]), "radio date", nights.get(high))
        print("Selection ends", max(nights))
        assert delta > 0
        if band == "r":
            assert 1 < delta < 1.1
            print("Flux ratio range", *(f"{10**(.4*z):.2f}" for z in (delta-err, delta+err)))
            assert round(early[0], 3) == 20.559
            print("all seeing", contrast(*periods(nightly(field, band))[:2]))
            plot = [[(d-high).days, round(m, 3), round(e, 3)]
                    for d, (m,e) in nights.items() if d.year == high.year]
            for month in sorted({d.month for d in nights if d.year == high.year}):
                m,e,n = estimate([p for d,p in nights.items() if (d.year,d.month)==(high.year,month)])
                print(f"{high.year}-{month:02d} r {m:.3f} ± {e:.3f} ({n} nights)")
            print("plot nights", len(plot))
    points = [r for r in selected if near(day(r["mjd"]))]
    center = tuple(median(float(r[k]) for r in points) for k in ("ra", "dec"))
    print(len(points), "high-window exposures, median ICRS", center,
          "arcsec to radio, host", sep(center, pos), sep(center, host))
    return plot


def counterpart(pos, high):
    catalog = read("counterpart")
    galaxy, ztf = catalog["sdss"], catalog["alerce"]
    host = tuple(float(galaxy[k]) for k in ("ra", "dec"))
    print("SDSS", host, f"photo-z {float(galaxy['photoz']):.4f} ± {float(galaxy['zErr']):.4f}",
          "radio offset", sep(pos, host))
    alerts = rows("alerts")
    dates = {day(r["mjd"]) for r in alerts}
    print("Alert span excludes radio date by", (high - max(dates)).days, "days")
    assert len({r["candid"] for r in alerts}) == len(alerts) == ztf["ndet"]
    assert all(int(r["isdiffpos"]) == 1 for r in alerts)
    def position(records):
        return tuple(mean(float(r[k]) for r in records) for k in ("ra", "dec"))

    keys = [(r["mjd"], r["fid"], r["ra"], r["dec"]) for r in alerts]
    unique = list(dict(zip(keys, alerts)).values())
    repeated, = [k for k, count in Counter(keys).items() if count > 1]
    print("Repeated MJD, filter and position", repeated)
    center = position(alerts)
    assert sep(center, (ztf["meanra"], ztf["meandec"])) < 1e-6
    print(ztf["oid"], len(alerts), "positive records on", len(dates), "nights", min(dates), max(dates))
    for label, records in (("record-weighted", alerts), ("distinct", unique)):
        p = position(records)
        print(label, len(records), "mean position", p, "arcsec to radio and host",
              f"{sep(p, pos):.3f}", f"{sep(p, host):.3f}")
    g, r = [position([a for a in unique if a["fid"] == band]) for band in ("1", "2")]
    print(f"Distinct g versus r mean shift {sep(g, r):.3f} arcsec")
    qualified = sum(1.086/float(a["sigmapsf"]) >= 5 for a in alerts)
    q = read("queries")
    omitted = q["alert_lightcurve"]["rows"] - len(alerts)
    print("Nominal S/N >= 5", qualified, "excluded nondetections", omitted)
    assert (len(alerts), len(unique), len(dates), qualified, omitted) == (58, 57, 40, 16, 92)
    print("stellar", ztf["stellar"], "retained probabilities", len(catalog["scores"]),
          "of", q["alert_probabilities"]["rows"])
    for model, version, count in [("lc_classifier", "hierarchical_rf_1.1.0", 15),
                                  ("stamp_classifier", "stamp_classifier_1.0.0", 5)]:
        scores = [s for s in catalog["scores"] if s["classifier_name"] == model
                  and s["classifier_version"] == version]
        assert len(scores) == count
        best = sorted(scores, key=lambda s: -s["probability"])[:2]
        print(model, len(scores), *(f"{s['class_name']} {s['probability']:.3f}" for s in best))
    return host


def infrared(high):
    data = rows("infrared")
    selected = sorted([r for r in data if sep((float(r["ra"]), float(r["dec"])), (250.423864,64.419032)) <= 2 and int(r["qual_frame"]) > 0
                       and float(r["qi_fact"]) > 0 and float(r["saa_sep"]) > 5 and r["nb"] == "1"
                       and r["cc_flags"] == "0000" and r["moon_masked"] == "00"],
                      key=lambda r: float(r["mjd"]))
    visits = []
    for r in selected:
        if not visits or float(r["mjd"]) - float(visits[-1][-1]["mjd"]) > 30:
            visits.append([])
        visits[-1].append(r)
    print("NEOWISE total, clean, visits", len(data), len(selected), len(visits))
    for band in ("w1", "w2"):
        baseline = []

        def valid(row):
            return ("null" not in (row[band+"flux"], row[band+"sigflux"])
                    and float(row[band+"sigflux"]) > 0)

        print(band, "missing flux/error pairs", sum(not valid(r) for r in selected))
        for visit in visits:
            start, end = day(visit[0]["mjd"]), day(visit[-1]["mjd"])
            if not (2017 <= start.year <= 2020):
                continue
            pairs = [(float(r[band+"flux"]), float(r[band+"sigflux"])) for r in visit if valid(r)]
            value = estimate(pairs)
            if 2018 <= start.year <= 2019:
                baseline.append(value[:2])
            if start.year == 2020 and start.month == 5:
                print(band, "baseline", estimate(baseline), "days before radio", (high-end).days,
                      (high-start).days, "missing", len(visit)-len(pairs))
            print(band, start, end, "median counts, error, exposures", value)


def novelty(pos):
    checks = read("searches")
    for result in checks["ads"]:
        print("saved ADS", result["q"], result.get("n", result.get("error")))
        assert len(result.get("docs", [])) == result.get("n", 0)
    for name in ("tns10", "tns30", "skydex"):
        r = checks[name]
        assert sep(pos, (float(r["ra"]), float(r["dec"]))) < .01
        print(name, r)
    controls = checks["controls"]
    control = controls["J140953"]
    assert controls["blind_positions"] == controls["tns_parsed"] == 129
    assert controls["ps1_counts"]["complete"] + controls["ps1_counts"]["empty_http_200"] == 129
    print("Blind positions", controls["blind_positions"], "J140953 RACS", len(control["racs_arcsec"]),
          "PS1 rows", control["ps1_rows"], controls["tns_control"], "arcsec", controls["tns_radius_arcsec"])
    recovery = controls["blind_recovery"]
    assert sep(recovery["position_deg"], recovery["table_deg"]) < 0.30
    print("Separate recovery", recovery["name"], recovery["paper"])
    for result in checks["pr_search"]:
        print(result["q"], result["count"], "incomplete", result["incomplete"])
    print("VLASS catalogue attempts", checks["vlass_catalogue"])
    nearest = checks["nearest_by_arxiv"]
    for service, result in checks["live"].items():
        print(service, result)
    print("literature tables", len(nearest), "within 60 arcsec",
          sum(sep(pos, p) <= 60 for p in nearest.values()))


def main():
    meta = read("archive")
    pos = meta["ra"], meta["dec"]
    queries = read("queries")
    for name, service in [("alerts","alert_detections"), ("ztf","ztf"),
                          ("seeing","ztf_meta"), ("infrared","neo_flux")]:
        assert len(rows(name)) == queries[service]["rows"]
    high = radio(meta)
    host = counterpart(pos, high)
    plot = optical(high, pos, host)
    infrared(high)
    novelty(pos)
    entry = ROOT.parent.parent / (ROOT.name + ".md")
    if entry.exists():
        text = entry.read_text()
        expected = json.loads(text.split("        points: ", 1)[1].splitlines()[0])
        assert "    y_ref: 20.559" in text and "    highlight_x: 0" in text
        assert expected == plot, "viewer differs from nightly medians"
        print("All plotted dates, magnitudes and errors agree.")
    return plot


def solve(matrix):
    """Pivoted elimination on an augmented matrix."""
    for j in range(len(matrix)):
        k = max(range(j, len(matrix)), key=lambda i: abs(matrix[i][j]))
        matrix[j], matrix[k] = matrix[k], matrix[j]
        pivot = matrix[j][j]
        matrix[j] = [a/pivot for a in matrix[j]]
        for i, row in enumerate(matrix):
            if i != j:
                matrix[i] = [a-row[j]*b for a, b in zip(row, matrix[j])]
    return [row[-1] for row in matrix]


def fit_core(pixels, cx, cy):
    """Gauss-Newton fit of a constant and a free elliptical Gaussian."""
    core = [(x-cx, y-cy, z) for x, y, z, r in pixels
            if abs(x-round(cx)) <= 5 and abs(y-round(cy)) <= 5]
    # Background, amplitude, centroid and three inverse covariance elements.
    par = [0, max(z for x, y, z in core), 0, 0, 1, 0, 1]
    for iteration in range(300):
        bg, amp, dx, dy, a, b, c = par
        rows = []
        for x, y, z in core:
            u, w = x-dx, y-dy
            e = math.exp(-0.5*(a*u*u + 2*b*u*w + c*w*w))
            g = amp*e
            rows.append([1, e, g*(a*u+b*w), g*(b*u+c*w),
                         -g*u*u/2, -g*u*w, -g*w*w/2, z-bg-g])
        columns = list(zip(*rows))
        step = solve([[sum(i*j for i, j in zip(col, other)) for other in columns]
                      for col in columns[:-1]])
        if max(map(abs, step)) < 1e-9:
            break
        par = [p+0.5*s for p, s in zip(par, step)]
    else:
        raise ArithmeticError("Core fit did not converge")
    gap = math.hypot(a-c, 2*b)
    axes = [math.sqrt(16*math.log(2)/(a+c+s)) for s in (-gap, gap)]
    return dx, dy, axes, amp


def derive(meta, images):
    """Reduce local images to source measurements and background statistics."""
    h = meta["stamp_h"]
    x, y = (h + meta[k] - round(meta[k]) for k in ("x", "y"))
    epochs, backgrounds = [], []
    for ep, image in zip(meta["epochs"], images, strict=True):
        pixels = [(i, j, z, math.hypot(i-x, j-y))
                  for j, row in enumerate(image) for i, z in enumerate(row)]
        assert all(math.isfinite(z) for i, j, z, r in pixels)
        off = [z for i, j, z, r in pixels if r > 12]
        backgrounds.append(off)
        bg = median(off)
        mad = median(abs(z-bg) for z in off)
        dx, dy, (major, minor), amplitude = fit_core(pixels, x, y)
        fit = dict(dx=dx, dy=dy, major=major, minor=minor, amplitude=amplitude)

        def maximum(i, j):
            return max(max(row[i-1:i+2]) for row in image[j-1:j+2])

        central = maximum(h, h)
        reference = [maximum(i, j) for i, j, z, r in pixels
                     if r >= 8 and 0 < i < 2*h and 0 < j < 2*h]
        epochs.append(dict(epoch=ep["epoch"], common_peak=sample(image, x, y),
                           sky_peak=sample(image, *projected(meta, ep)), background=bg,
                           mad=mad, rms=1.4826*mad, gaussian=fit, off_windows=len(reference),
                           off_matches=sum(z >= central for z in reference)))
    drops = [a-b for a, b in zip(backgrounds[1], backgrounds[2])]
    return dict(epochs=epochs, outside_2020_minus_2023=dict(count=len(drops), maximum=max(drops)))


def check_archive(directory):
    """Rebuild the four source measurements in memory from pinned Quick Look images."""
    meta = read("archive")
    h = meta["stamp_h"]
    n = 2*h+1
    stack = hashlib.sha256()
    images = []
    for ep in meta["epochs"]:
        buf = (directory / ep["filename"]).read_bytes()
        assert hashlib.sha256(buf).hexdigest() == ep["sha256"], ep["filename"]
        cards = {}
        for k in range(0, len(buf), 80):
            card = buf[k:k+80].decode("ascii")
            if card.startswith("END "):
                break
            if card[8] == "=":
                cards[card[:8].strip()] = card[10:].split("/")[0].strip()
        assert all(cards[key] == val for key, val in ep["header"].items())
        assert int(cards["BITPIX"]) == -32
        start = (k//2880+1)*2880
        image = []
        for j in range(n):
            index = (round(meta["y"])+j-h)*int(cards["NAXIS1"]) + round(meta["x"])-h
            row = struct.unpack_from(f">{n}f", buf, start+4*index)
            # Original measurement precision: scale Jy to mJy in float32, then float16.
            scaled = struct.unpack(f"<{n}f", struct.pack(f"<{n}f", *(1000*z for z in row)))
            raw = struct.pack(f"<{n}e", *scaled)
            stack.update(raw)
            image.append(struct.unpack(f"<{n}e", raw))
        images.append(image)
    assert stack.hexdigest() == meta["stamp_sha256"], "crop digest mismatch"
    expected = read("measurements")
    result = derive(meta, images)
    for actual, saved in zip(result["epochs"], expected["epochs"], strict=True):
        for key, val in actual.items():
            if key == "gaussian":
                assert all(math.isclose(v, saved[key][k], abs_tol=1e-7) for k, v in val.items())
            else:
                assert val == saved[key], (key, val, saved[key])
    key = "outside_2020_minus_2023"
    assert result[key] == expected[key]
    print("Four original hashes, headers, crop digest and derived VLASS measurements agree.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-dir", type=Path, help="also check local copies of the four original images")
    args = parser.parse_args()
    main()
    if args.archive_dir:
        check_archive(args.archive_dir)

