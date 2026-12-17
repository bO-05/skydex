"""Verify derived measurements offline or remeasure locally retrieved images."""
import argparse
import hashlib
import json
import math
import struct
from datetime import datetime, timedelta
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
MJD0 = datetime(1858, 11, 17)
data = json.loads((ROOT / "archive.json").read_text())
search = json.loads((ROOT / "searches.json").read_text())
v = data["vlass"]
radio = v["ra"], v["dec"]
cone = data["cone_deg"]


def numbers(row, fields):
    return tuple(float(row[k]) for k in fields.split())


def separation(point, origin=radio):
    """Great circle distance in arcseconds for degree coordinates."""
    a, b = map(math.radians, point)
    x, y = map(math.radians, origin)
    h = math.sin((b-y)/2)**2 + math.cos(b)*math.cos(y)*math.sin((a-x)/2)**2
    return 7200 * math.degrees(math.asin(math.sqrt(h)))


def mad(values):
    center = median(values)
    return median(abs(a-center) for a in values)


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
    for iteration in range(60):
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
        par = [p+s for p, s in zip(par, step)]
    else:
        raise ArithmeticError("Core fit did not converge")
    gap = math.hypot(a-c, 2*b)
    axes = [math.sqrt(16*math.log(2)/(a+c+s)) for s in (-gap, gap)]
    return dx, dy, axes


def project(header, coords):
    """SIN projection for the archive's unrotated Quick Look grids."""
    assert (header["CTYPE1"], header["CTYPE2"]) == ("RA---SIN", "DEC--SIN")
    a, d = coords
    a0, d0, x0, y0, sx, sy = numbers(header, "CRVAL1 CRVAL2 CRPIX1 CRPIX2 CDELT1 CDELT2")
    assert math.isclose(-sx*3600, 1) and math.isclose(sy*3600, 1)
    da, d, d0 = map(math.radians, (a-a0, d, d0))
    x = math.cos(d)*math.sin(da)
    y = math.sin(d)*math.cos(d0) - math.cos(d)*math.sin(d0)*math.cos(da)
    return x0-1+math.degrees(x)/sx, y0-1+math.degrees(y)/sy


def read_plane(path, width, expected=None):
    """Read the first unscaled big-endian float32 plane of these square products."""
    blob = path.read_bytes()
    header = {}
    for i in range(0, len(blob), 80):
        card = blob[i:i+80].decode("ascii")
        if card.startswith("END "):
            break
        if card[8:10] == "= ":
            header[card[:8].strip()] = card[10:].split()[0].strip("'")
    else:
        raise ValueError("Missing FITS header terminator")
    assert header["BITPIX"] == "-32" and header["BUNIT"].upper() == "JY/BEAM"
    assert float(header.get("BSCALE", 1)) == 1 and float(header.get("BZERO", 0)) == 0
    assert int(header["NAXIS1"]) == int(header["NAXIS2"]) == width
    if expected:
        for key in ("CRVAL1", "CRVAL2", "CRPIX1", "CRPIX2", "CDELT1", "CDELT2"):
            assert math.isclose(float(header[key]), float(expected[key]), rel_tol=1e-12)
    start = (i//2880+1)*2880
    plane = blob[start:start+4*width**2]
    flat = struct.unpack(f">{width**2}f", plane)
    return [flat[i:i+width] for i in range(0, len(flat), width)], hashlib.sha256(plane).hexdigest()


def sample(image, cx, cy):
    x, y = math.floor(cx), math.floor(cy)
    assert 0 <= x < len(image[0])-1 and 0 <= y < len(image)-1
    return sum(image[j][i]*(1-abs(i-cx))*(1-abs(j-cy))
               for j in (y, y+1) for i in (x, x+1))


def offset_grid():
    """Tangent-plane offsets in arcsec, projected back onto the sky."""
    ra, dec = map(math.radians, radio)
    for east in range(-28, 29, 4):
        for north in range(-28, 29, 4):
            if math.hypot(east, north) <= 12:
                continue
            x, y = math.radians(east/3600), math.radians(north/3600)
            u = math.cos(dec) - y*math.sin(dec)
            w = math.sin(dec) + y*math.cos(dec)
            yield math.degrees(ra+math.atan2(x, u)), math.degrees(math.atan2(w, math.hypot(u, x)))


def smooth_center(image, cx, cy, header):
    """Gaussian convolution to a circular 4 arcsec beam on the 1 arcsec grid."""
    major, minor, angle = numbers(header, "BMAJ BMIN BPA")
    major, minor = 3600*major, 3600*minor
    s, c = math.sin(math.radians(angle)), math.cos(math.radians(angle))
    total = weight = 0.0
    for y, row in enumerate(image):
        for x, z in enumerate(row):
            # Position angle is east of north and x increases to the west.
            u, w = -(x-cx)*s+(y-cy)*c, (x-cx)*c+(y-cy)*s
            r2 = u*u/(4**2-major**2) + w*w/(4**2-minor**2)
            k = math.exp(-4*math.log(2)*r2)
            total += k*z
            weight += k
    return total/weight * 4**2/(major*minor)


def measure(image, cx, cy, detected):
    pixels = [(x, y, z, math.hypot(x-cx, y-cy))
              for y, row in enumerate(image) for x, z in enumerate(row)]
    f = sample(image, cx, cy)
    row = dict(brightness=f, mad=mad([z for x, y, z, r in pixels if r > 12]),
               annular_max=max(z for x, y, z, r in pixels if 4 < r <= 12))
    if detected:
        dx, dy, axes = fit_core(pixels, cx, cy)
        row.update(dx=dx, dy=dy, major=axes[0], minor=axes[1])
    return row


def remeasure(folder):
    """Check original planes and reconstruct the summary statistics in memory."""
    stack = hashlib.sha256()
    half = v["stamp_h"]
    result = {"fixed_sky": [], "common_pixel": [], "skyview": {}}
    offsets = []
    common = [half+z-round(z) for z in (v["x"], v["y"])]
    for i, cut in enumerate(data["cutouts"]):
        h = cut["header"]
        grid, digest = read_plane(folder / f"E{i+1}.fits", int(h["NAXIS1"]), h)
        assert digest == cut["plane_sha256"]
        x, y = project(h, radio)
        left, top = round(x)-half, round(y)-half
        n = 2*half+1
        values = [1000*z for row in grid[top:top+n] for z in row[left:left+n]]
        single = struct.unpack(f"<{n*n}f", struct.pack(f"<{n*n}f", *values))
        raw = struct.pack(f"<{n*n}e", *single)
        assert hashlib.sha256(raw).hexdigest() == cut["stamp_sha256"]
        stack.update(raw)
        flat = struct.unpack(f"<{n*n}e", raw)
        image = [flat[j:j+n] for j in range(0, n*n, n)]
        row = measure(image, x-left, y-top, i >= 2)
        if i >= 1:
            offsets.append([sample(image, a-left, b-top)
                            for a, b in (project(h, p) for p in offset_grid())])
        if i >= 2:
            row["max_abs_change_off_target"] = max(abs(a-b) for a, b in zip(*offsets[-2:]))
            row["smooth_4_arcsec"] = smooth_center(image, x-left, y-top, h)
            row["central_peak"] = max(max(line[half-1:half+2]) for line in image[half-1:half+2])
            row["outside_peak"] = max(z for j, line in enumerate(image) for k, z in enumerate(line)
                                      if max(abs(j-half), abs(k-half)) > 1)
        result["fixed_sky"].append(row)
        result["common_pixel"].append(measure(image, *common, i >= 2))
    assert stack.hexdigest() == data["stamp_le_half_sha256"]
    for band, info in data["skyview"].items():
        grid, digest = read_plane(folder / (band+".fits"), 101)
        assert digest == info["plane_sha256"]
        background = [1000*z for y, row in enumerate(grid) for x, z in enumerate(row)
                      if 12 <= math.hypot(x-50, y-50) <= 48 and math.isfinite(z)]
        result["skyview"][band] = dict(brightness=1000*grid[50][50],
                                       mad=mad(background), count=len(background))
    return result


def compare(actual, expected):
    if isinstance(expected, (list, dict)):
        assert len(actual) == len(expected)
        for key in (expected if isinstance(expected, dict) else range(len(expected))):
            compare(actual[key], expected[key])
    else:
        assert math.isclose(actual, expected, abs_tol=1e-8), (actual, expected)



def vlass(fixed_pixel=False):
    rows = measurements["common_pixel" if fixed_pixel else "fixed_sky"]
    assert len(rows) == len(data["cutouts"]) == 4
    half = v["stamp_h"]
    cx, cy = [half+z-round(z) for z in (v["x"], v["y"])]
    print("VLASS", v["tile"], radio, "center (zero based)", cx, cy)
    samples = []
    for i, header in enumerate(v["epoch_meta"].split(";")):
        name, info = header.split(":", 1)
        major, minor, pa, utc = info.split(",")
        mjd = (datetime.fromisoformat(utc)-MJD0).total_seconds()/86400
        products = [r for r in data["cadc"] if r["obs_id"] == name+"."+v["tile"]]
        assert products and all(not r["t_min"] or abs(float(r["t_min"])-mjd)*86400 < 1
                                for r in products)
        cut = data["cutouts"][i]
        h = cut["header"]
        assert utc == h["DATE-OBS"] and float(h["CRVAL3"]) == 3e9
        assert all(round(float(h[k])*3600, 3) == float(z)
                   for k, z in zip(("BMAJ", "BMIN"), (major, minor)))
        xsky, ysky = project(h, radio)
        if not fixed_pixel:
            cx, cy = half+xsky-round(xsky), half+ysky-round(ysky)
            print(f"  3 GHz sky pixel ({cx:.6f}, {cy:.6f})")
        row = rows[i]
        f, other = numbers(row, "brightness annular_max")
        rms = 1.4826*row["mad"]
        print(name, utc, f"MJD {mjd:.8f}", major, minor,
              f"{f:.7f} +/- {rms:.7f}  S/N {f/rms:.3f}  5 rms {5*rms:.5f}",
              f"annular peak {other:.4f} mJy/beam, S/N {other/rms:.3f}")
        assert (f > 5*rms) == (i >= 2) and other < 4*rms
        if i >= 2:
            dx, dy = numbers(row, "dx dy")
            axes = numbers(row, "major minor")
            offset = math.hypot(dx, dy)
            if not fixed_pixel:
                host, = [r for r in data["sdss"] if r["specz"]]
                xh, yh = project(h, numbers(host, "ra dec"))
                print(f"  centroid to SDSS {math.hypot(xsky+dx-xh, ysky+dy-yh):.5f} arcsec")
            print(f"  centroid offset {offset:.5f} arcsec, FWHM {axes[0]:.4f} x {axes[1]:.4f}")
            assert offset < 0.5 and max(abs(w/float(t)-1) for w, t in
                                       zip(axes, [major, minor])) < 0.15
        samples.append((mjd, f, rms, float(major)*float(minor)))
    for i, j in [(2, 1), (3, 1), (3, 2)]:
        _, a, u, _ = samples[i]
        _, b, w, _ = samples[j]
        err = math.hypot(u, w)
        print(f"E{i+1} - E{j+1}  {a-b:+.6f} +/- {err:.6f}  {(a-b)/err:.3f} local rms")
        if not fixed_pixel:
            combined = math.hypot(err, 0.1*a, 0.1*b)
            print(f"  independent 10% errors: {combined:.6f}, {abs(a-b)/combined:.2f} units")
    _, f3, e3, _ = samples[2]
    _, f4, e4, _ = samples[3]
    ratio = f4/f3
    error = math.hypot(e4, ratio*e3)/abs(f3)
    print(f"E4/E3 {ratio:.6f} +/- {error:.6f} (independent local noise)")
    if not fixed_pixel:
        annular_sn = [r["annular_max"]/s[2] for r, s in zip(rows, samples)]
        assert round(max(annular_sn), 2) == 3.71
        count = len(list(offset_grid()))
        assert count == 196
        for i in (2, 3):
            row = rows[i]
            assert row["outside_peak"] < row["central_peak"]
            peak = row["max_abs_change_off_target"]/math.hypot(samples[i][2], samples[i-1][2])
            print(f"E{i+1} - E{i} maximum absolute change over {count} offsets: {peak:.4f} rms")
            assert peak <= 5
        smoothed = rows[3]["smooth_4_arcsec"]/rows[2]["smooth_4_arcsec"]
        print(f"4 arcsec beam E4/E3 {smoothed:.6f}")
        assert round(smoothed, 2) == 0.46
    return samples


def racs(samples):
    products = data["products"]
    low = data["low1"]
    closest = min(separation(numbers(r, "ra dec"), cone) for r in low)
    assert 15 < closest <= 600 and len({r["sbid"] for r in low}) == 1
    fields = [r for r in products if "cres.fcor.components.xml" in r["filename"]]
    base, = [r for r in fields if r["obs_id"] == "ASKAP-"+low[0]["sbid"]]
    mosaic, = [r for r in products if r["filename"] == "RACS-DR1_"+low[0]["tile_id"][5:]+".fits"]
    assert not mosaic["t_min"]
    print("Low1", len(low), "rows, nearest", closest, "5 x median noise",
          5*median(float(r["noise"]) for r in low), "beam", round(float(mosaic["s_resolution"])),
          "MHz", round(299.792458/float(mosaic["em_min"]), 1), base["obs_id"],
          (MJD0+timedelta(days=float(base["t_min"]))).date(), "footprint dates",
          sorted(str((MJD0+timedelta(days=float(r["t_min"]))).date()) for r in fields))
    for band, tag in [("mid", "MID1"), ("high", "HIGH1"), ("low2", "LOW2")]:
        row, = data["racs"][band]
        name = "RACS-"+tag+"_"+row["field_id"][5:]+".fits"
        p, = [r for r in products if r["filename"] == name and r["obs_id"] == "AS110"]
        mjd = float(p["t_min"])
        freq = 299.792458/float(p["em_min"])
        major, minor = numbers(row, "psf_maj psf_min")
        assert p["quality_level"] == "GOOD" and math.isclose(major, float(p["s_resolution"]))
        f, err = numbers(row, "peak_flux e_peak_flux")
        pos = numbers(row, "ra dec")
        corr = numbers(row, "ra dec_corr")
        print(name, row["gaussian_id"], (MJD0+timedelta(days=mjd)).isoformat(),
              f"MJD {mjd:.8f}  {freq:.1f} MHz  {major:.1f} x {minor:.1f}",
              f"{f:.7f} +/- {err:.7f}  peak/error {f/err:.3f}")
        print(f"  offsets (query, raw vs VLASS, dec_corr vs VLASS) {separation(pos, cone):.5f}",
              f"{separation(pos):.5f} {separation(corr):.5f} arcsec",
              f"days from E2 {mjd-samples[1][0]:.4f}, to E3 {samples[2][0]-mjd:.4f}")
        print("  flag", row["flag"], "integrated +/- error, axes, deconvolved axes",
              numbers(row, "total_flux e_total_flux maj_axis min_axis dc_maj_axis dc_min_axis"))
        print("  strict 2 arcsec cut (raw catalogue):", separation(pos) < 2,
              "with dec_corr:", separation(corr) < 2)
        assert separation(pos) < 2 and (separation(corr) < 2) == (band != "low2")
        assert f/err > 5 and samples[1][0] < mjd < samples[2][0]
        if band == "high":
            assert row["flag"] == "0" and row["s_code"] == "S"
            print("  beam area ratio to E3", major*minor/samples[2][3])
        if band == "mid":
            factor = (3000/freq)**(-0.7)
            scaled, scaled_err = f*factor, err*factor
            threshold = 5*samples[1][2]
            print(f"  compact, index -0.7: {scaled:.6f} +/- {scaled_err:.6f} at 3 GHz",
                  f"(catalogue error only), E2 threshold {threshold:.6f} mJy/beam")
            assert row["flag"] == "1" and scaled < threshold
            print("  scan minus cube start, seconds", (float(row["scan_start_mjd"])-mjd)*86400)


def context():
    for survey in ("sdss", "simbad", "ned"):
        for r in data[survey]:
            print(survey, r, f'offset {separation(numbers(r, "ra dec")):.5f} arcsec')
    for band, info in data["skyview"].items():
        row = measurements["skyview"][band]
        f, rms = row["brightness"], 1.4826*row["mad"]
        assert row["count"] == 6776
        closest = min(separation(numbers(r, "ra dec"), cone) for r in info["catalogue"])
        print(band, f"nearest {closest:.3f} arcsec, pixel {f:.6f} +/- {rms:.6f}",
              f"S/N {f/rms:.4f}, 5 rms {5*rms:.5f}, cell {3600*float(info['cell_deg']):.3f}")
        assert closest > 10 and abs(f) < 3*rms
    for alert in search["alerce"]:
        date = (MJD0+timedelta(days=alert["firstmjd"])).date()
        distance = separation(numbers(alert, "meanra meandec"))
        print(alert["oid"], date, alert["ndet"], f"detection at {distance:.3f} arcsec")
    print("Recorded searches", search["skydex"])
    refs = search["refs"]
    print("Unique codes", len({r["code"] for r in refs}), "TNS", search["tns"])
    for name in sorted({r["name"] for r in refs}):
        print(name, sum(r["name"] == name for r in refs), "reference rows")
    print(*search["logged_searches"], sep="\n")
    papers = search["literature_extracts"]
    distances = [separation(tuple(map(float, r["nearest_deg"]))) for r in papers.values()]
    print("Distinct preprints", len({k.split("__")[0] for k in papers}),
          "minimum recorded distance", min(distances))
    assert min(distances) > 60


def controls():
    checks = search["controls"]
    control = checks["J140953"]
    assert len(set(control["cadc"])) == 4
    assert len(control["racs_arcsec"]) == 3 and max(control["racs_arcsec"].values()) < 15
    assert control["low1_count_10_arcmin"] == 0
    assert min(control["nearest_arcsec"].values()) > 10
    assert control["ps1_rows"] > 0
    assert sum(checks["ps1_counts"].values()) == checks["tns_parsed"] == 129
    assert checks["earlier_min_arcsec"] > 3
    recovery = checks["blind_recovery"]
    offset = separation(recovery["position_deg"], recovery["table_deg"])
    print(recovery["name"], f"blind recovery offset {offset:.3f} arcsec")
    assert offset < 0.30
    print("Search controls from saved records", checks)
    for record in search["refresh"]["requests"]:
        print(record["utc"], record["service"], record.get("http", record.get("error")),
              "hits", record.get("count", "unavailable"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--images", type=Path, help="directory with E1–E4, FIRST and NVSS FITS files")
    args = parser.parse_args()
    measurements = json.loads((ROOT / "measurements.json").read_text())
    if args.images:
        compare(remeasure(args.images), measurements)
        print("Six planes and four crops verified. Image measurements agree.")
    print("Original common pixel (comparison only)")
    vlass(fixed_pixel=True)
    print("Fixed sky position (reported measurements)")
    racs(vlass())
    context()
    controls()
