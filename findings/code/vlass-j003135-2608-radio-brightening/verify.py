"""Recompute the radio comparisons. Optional image check accepts the original cutouts."""
import argparse
import array
import csv
from datetime import date
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import median
import sys

HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "inputs.json").read_text())
IMAGES = CONFIG["images"]
POINT = CONFIG["pointing_deg"]
OPTICAL = CONFIG["optical_center_deg"]
REF = "EMU_0022-23.SB89519"
EXCLUDED_EDGES = {"RACS_0022-23.SB20334", "RACS_0022-23.SB67831"}


def rows(name):
    with (HERE / name).open(newline="") as source:
        return list(csv.DictReader(source))


def offset(a, b):
    # Local east and north in arcsec.
    return ((a[0] - b[0]) * 3600 * math.cos(math.radians(b[1])), (a[1] - b[1]) * 3600)


def pos(row):
    return float(row["ra"]), float(row["dec"])


def mad(values):
    center = median(values)
    return 1.4826 * median(abs(x - center) for x in values)


def read_image(path, info):
    """Specific to these unit-scaled SIN images with diagonal WCS and one plane."""
    data = path.read_bytes()
    assert sha256(data).hexdigest() == info["sha256"], path
    h = {}
    for i in range(0, len(data), 80):
        line = data[i:i + 80].decode("ascii")
        key = line[:8].strip()
        if key == "END":
            break
        if line[8:10] == "= ":
            value = line[10:].split("/")[0].strip()
            try:
                h[key] = float(value)
            except ValueError:
                h[key] = value.strip("'").strip()
    assert h["BITPIX"] == -32 and h["CTYPE1"] == "RA---SIN"
    assert h["BSCALE"] == 1 and h["BZERO"] == 0 and h["CDELT2"] == -h["CDELT1"]
    assert h["DATE-OBS"][:10] == info["date"] and h["CRVAL3"] / 1e6 == info["MHz"]
    start = ((i + 80 + 2879) // 2880) * 2880
    pixels = array.array("f")
    pixels.frombytes(data[start:start + 4 * int(h["NAXIS1"] * h["NAXIS2"])])
    if sys.byteorder == "little":
        pixels.byteswap()
    return h, pixels


def target_pixel(h):
    a, d, a0, d0 = map(math.radians, (*POINT, h["CRVAL1"], h["CRVAL2"]))
    l = math.cos(d) * math.sin(a - a0)
    m = math.sin(d) * math.cos(d0) - math.cos(d) * math.sin(d0) * math.cos(a - a0)
    x = h["CRPIX1"] - 1 + math.degrees(l) / h["CDELT1"]
    y = h["CRPIX2"] - 1 + math.degrees(m) / h["CDELT2"]
    return x, y


def check_annulus(path):
    """Repeat the wide 2024 sidelobe diagnostic, using absolute pixel values."""
    h, pixels = read_image(path, IMAGES["VLASS3.2-wide"])
    width = int(h["NAXIS1"])
    x, y = target_pixel(h)
    peak = max(v for v in pixels if math.isfinite(v))
    cy, cx = divmod(pixels.index(peak), width)
    radius = math.hypot(x - cx, y - cy)
    ring = []
    for k, value in enumerate(pixels):
        j, i = divmod(k, width)
        if (abs(math.hypot(i - cx, j - cy) - radius) < 30
                and math.hypot(i - x, j - y) > 8 and math.isfinite(value)):
            ring.append(100 * abs(value) / peak)
    ring.sort()
    q = 0.999 * (len(ring) - 1)
    lo = int(q)
    p999 = ring[lo] + (q - lo) * (ring[lo + 1] - ring[lo])
    print("VLASS3.2 annulus pixels, absolute p99.9 and max (% of peak)", len(ring), p999, ring[-1])


def remeasure(path, info):
    h, pixels = read_image(path, info)
    width, height = int(h["NAXIS1"]), int(h["NAXIS2"])
    x, y = target_pixel(h)
    if not math.isfinite(pixels[round(y) * width + round(x)]):
        return None
    scale = h["CDELT2"] * 3600
    major, minor = h["BMAJ"] * 3600, h["BMIN"] * 3600
    si, co = math.sin(math.radians(h["BPA"])), math.cos(math.radians(h["BPA"]))
    radius = math.ceil(major / scale)

    def fit(cx, cy):
        # Unit-peak restoring beam plus constant within one major FWHM.
        n = sg = sg2 = sf = sgf = 0
        for j in range(round(cy) - radius, round(cy) + radius + 1):
            for i in range(round(cx) - radius, round(cx) + radius + 1):
                e, north = (cx - i) * scale, (j - cy) * scale
                if math.hypot(e, north) > major or not (0 <= i < width and 0 <= j < height):
                    continue
                f = pixels[j * width + i] * 1000
                if not math.isfinite(f):
                    continue
                u, v = (si * e + co * north) / major, (co * e - si * north) / minor
                g = math.exp(-0.5 * 2.3548**2 * (u*u + v*v))
                n += 1
                sg += g
                sg2 += g*g
                sf += f
                sgf += g*f
        return (n * sgf - sg * sf) / (n * sg2 - sg * sg) if n >= 10 else None

    step = max(12, math.ceil(major))
    k = 180 // step
    controls = []
    for i in range(-k, k + 1):
        for j in range(-k, k + 1):
            if 60 < math.hypot(i, j) * step < 180:
                value = fit(x + i * step / scale, y + j * step / scale)
                if value is not None:
                    controls.append(value)
    return [round(fit(x, y), 8), [round(c, 8) for c in controls]]


def image_checks(directories, *, export=False):
    # File basenames are immaterial. Identify each cutout by its SHA-256.
    paths = {sha256(p.read_bytes()).hexdigest(): p for directory in directories for p in directory.glob("*.fits")
             if p.stat().st_size <= 17000000}
    result = {}
    for tag, info in IMAGES.items():
        if tag.endswith("-wide"):
            if not export:
                if info["sha256"] in paths:
                    check_annulus(paths[info["sha256"]])
                else:
                    print("Wide cutout absent. Skipping annulus check.")
            continue
        result[tag] = remeasure(paths[info["sha256"]], info)
    return result


def matched(a, b, radius):
    for r in a:
        if not b:
            continue
        distance, j = min((math.hypot(*offset(pos(r), pos(t))), i) for i, t in enumerate(b))
        if distance < radius:
            yield r, b[j]


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--images", type=Path, nargs="+", help="folders with the thirteen target cutouts")
    cli.add_argument("--export", action="store_true", help="emit derived image checks as JSON")
    args = cli.parse_args()
    if args.export:
        if not args.images:
            cli.error("--export requires --images")
        print(json.dumps(image_checks(args.images, export=True), indent=1))
        return
    for name, digest in CONFIG["tables"].items():
        assert sha256((HERE / name).read_bytes()).hexdigest() == digest, name
    grid = json.loads((HERE / "grid.json").read_text())
    if args.images:
        current = image_checks(args.images)
        for tag, result in current.items():
            saved = grid[tag]
            if result is None:
                assert saved is None
            else:
                assert len(result[1]) == len(saved[1])
                assert abs(result[0] - saved[0]) < 1e-6
                assert max(abs(x-y) for x,y in zip(result[1], saved[1])) < 1e-6
        print("Image fits and controls agree.")
    event, = rows("vlass_diff_event.csv")
    ra, dec = pos(event)
    origin = date.fromisoformat(IMAGES["VLASS3.2"]["date"])
    print("ICRS", ra, dec, "rounded", round(ra, 5), round(dec, 5))
    print("RA seconds after 00h31m, arcsec south of -26d08m", ra*240 - 31*60, -dec*3600-26*3600-8*60)
    assert [round(x,5) for x in CONFIG["gaia_dr3"]["position_deg"]] == OPTICAL
    print("Optical center relative to fit position", offset(OPTICAL, POINT),
          math.hypot(*offset(OPTICAL, POINT)), "arcsec")
    print("SIMBAD position separation", math.hypot(*offset(CONFIG["simbad_galaxy_deg"], POINT)))
    vl = []
    for i, tag in enumerate(event["epochs"].split(","), 1):
        f = float(event[f"f{i}"])
        noise = f / float(event[f"s{i}"])
        vl.append((f, noise))
        print(tag, IMAGES[tag]["date"], "peak, implied rms, S/N, 3 rms", f, noise, f/noise, 3*noise)
    for old, noise in vl[:-1]:
        change = vl[-1][0] - old
        err = math.hypot(noise, vl[-1][1])
        print("Change, error, nominal S/N, peak / old threshold", change, err, change/err, vl[-1][0]/(3*noise))
    wide = rows("vlass_wide_radio_positions.csv")
    target = min(wide, key=lambda r: math.hypot(*offset(pos(r), POINT)))
    wide.remove(target)
    print("Gaussian fit", target["peak_mJy"], "offset from forced point", math.hypot(*offset(pos(target), POINT)))
    print("Other compact fits", len(wide))
    for key in ("fwhm_maj", "fwhm_min"):
        print(key, target[key], "field median", median(float(r[key]) for r in wide))

    forced = {r["epoch"]: r for r in rows("forced_phot.csv")}
    offsets = {r["epoch"]: r for r in rows("epoch_offsets.csv")}
    field = rows("field_sources.csv")
    stars = {t: [r for r in field if r["epoch"] == t and r["compact"] == r["isolated"] == "True"
                 and float(r["snr"]) > 10] for t in forced}
    measures = {}
    assert set(grid) == set(forced) | set(event["epochs"].split(","))
    for tag, result in grid.items():
        if result is None:
            assert forced[tag]["note"].startswith("no coverage")
            print(tag, "blank")
            continue
        fit, samples = result
        print(tag, "local grid", len(samples), "fit, MAD noise, S/N", fit, mad(samples), fit/mad(samples))
        if tag in forced:
            row = forced[tag]
            assert row["date"] == IMAGES[tag]["date"] and float(row["MHz"]) == IMAGES[tag]["MHz"]
            f, err = float(row["S_fixed_mJy"]), float(row["sigS_MC_mJy"])
            assert abs(f - fit) < 1e-6 and abs(f / err - float(row["SN_fixed"])) < 1e-8
            print("  fixed", f, err, f/err, "beam", row["beam"], "trials", row["nMC"])
            if f/err >= 5:
                print("  percent above S/N 5", 100 * (f/err / 5 - 1))
            measures[tag] = (f, err)
            ref = offsets[REF]
            de, dn = float(ref["dRA_vlass"]), float(ref["dDec_vlass"])
            if tag != REF:
                major = float(row["beam"].split("x")[0])
                ties = list(matched(stars[tag], stars[REF], max(major, 15)/2))
                assert len(ties) == int(offsets[tag]["n_ref"])
                if not ties:
                    print("  no reference ties")
                    continue
                east, north = zip(*(offset(pos(a), pos(b)) for a, b in ties))
                ratio = median(float(a["S"]) / float(b["S"]) for a, b in ties)
                assert abs(ratio - float(offsets[tag]["flux_ratio_ref"])) < 1e-7
                assert abs(median(east) - float(offsets[tag]["dRA_ref"])) < 1e-7
                assert abs(median(north) - float(offsets[tag]["dDec_ref"])) < 1e-7
                de += median(east)
                dn += median(north)
            # Scaled image axes only approximate the sky axes of the frame ties.
            x, y = float(row["free_dE"]) - de, float(row["free_dN"]) - dn
            nx, ny = offset(OPTICAL, POINT)
            print("  ties to EMU and VLASS", offsets[tag]["n_ref"], ref["n_vlass"],
                  f"approximate registered E,N (arcsec) {x:.1f} {y:.1f}",
                  f"radio/optical separations (arcsec) {math.hypot(x, y):.1f} {math.hypot(x-nx, y-ny):.1f}")
            print("  centroid injection scatter E,N", row["cen_err_E"], row["cen_err_N"])
        else:
            measures[tag] = vl[int(tag[5])-1]

    for early, late in [("11053","81114"), ("20420","71837"), ("56565","89519"), ("56753","89519")]:
        a, b = [next(t for t in forced if t.endswith(s)) for s in (early, late)]
        assert forced[a]["MHz"] == forced[b]["MHz"]
        f1, e1 = measures[a]
        f2, e2 = measures[b]
        error = math.hypot(e1,e2)
        grid_error = math.hypot(mad(grid[a][1]), mad(grid[b][1]))
        ratios = [float(r["S"])/float(t["S"]) for r,t in matched(stars[b], stars[a], 8)]
        print(early,late,"delta, error, nominal significance, grid significance",
              f2-f1, error, (f2-f1)/error, (f2-f1)/grid_error)
        if ratios:
            print("  late/early field ratios n, median, scatter", len(ratios), median(ratios), mad(ratios))
    print("Detection counts at nominal S/N >= 5 (VLASS, ASKAP)")
    for subset in (vl, [measures[t] for t in forced if t in measures]):
        print(sum(f/e >= 5 for f,e in subset), "of", len(subset))
    viewer = measures.keys() - EXCLUDED_EDGES
    assert EXCLUDED_EDGES <= measures.keys() and len(viewer) == 10
    print("Viewer rows by UTC date (integer calendar days from VLASS3.2)")
    for tag in sorted(viewer, key=lambda t: IMAGES[t]["date"]):
        info = IMAGES[tag]
        days = (date.fromisoformat(info["date"]) - origin).days
        print(tag, info["date"], info["MHz"], [days, *(round(v,6) for v in measures[tag])])


if __name__ == "__main__":
    main()
