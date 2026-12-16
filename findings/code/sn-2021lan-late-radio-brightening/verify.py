"""Rebuild the radio comparison from derived data. Optionally refit the original images."""
import argparse
import csv
from datetime import date, timedelta
import hashlib
import json
import math
from pathlib import Path
from statistics import median
import struct
from urllib.parse import quote
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
META = json.loads((HERE / "inputs.json").read_text())
IMAGES = META["images"]
TNS = META["tns"]
CADC = "https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/VLASS/"


def rows(name):
    with (HERE / name).open(newline="") as f:
        return list(csv.DictReader(f))


def mad(values):
    centre = median(values)
    return 1.4826 * median(abs(z - centre) for z in values)


def observed(key):
    return date(1858, 11, 17) + timedelta(days=int(IMAGES[key]["mjd"]))


def cadc_block(record):
    url = CADC + quote(record["product"])

    def read(start, size):
        request = Request(url, headers={"Range": f"bytes={start}-{start+size-1}"})
        with urlopen(request, timeout=60) as reply:
            assert reply.status == 206 and reply.headers["Content-Range"].startswith(f"bytes {start}-")
            raw = reply.read()
            assert len(raw) == size
            return raw

    n, stride = record["header_bytes"], 4 * record["width"]
    return read(0, n) + read(n + record["first_row"] * stride, record["rows"] * stride)


def random_words():
    # PCG64 XSL-RR initial state and increment for default_rng(42), shared
    # across date-ordered ASKAP permutations, including any unused high word.
    state = 274674114334540486603088602300644985544
    inc = 332724090758049132448979897138935081983
    while True:
        state = (state * 47026247687942121848144207491837523525 + inc) % (1 << 128)
        x = (state ^ (state >> 64)) % (1 << 64)
        r = state >> 122
        v = ((x >> r) | (x << (64 - r))) % (1 << 64)
        yield v & 0xffffffff
        yield v >> 32


def shuffle(items, stream):
    for i in range(len(items)-1, 0, -1):
        mask = (1 << i.bit_length()) - 1
        j = next(stream) & mask
        while j > i:
            j = next(stream) & mask
        items[i], items[j] = items[j], items[i]


def estimate(sums):
    n, sg, sgg, sz, sgz = sums
    return (sgz - sg * sz / n) / (sgg - sg * sg / n)


def refit(raw, key, stream):
    """Float32 Stokes I, diagonal SIN WCS. Sum a Gaussian beam g and data z in mJy."""
    record = IMAGES[key]
    assert hashlib.sha256(raw).hexdigest() == record["sha256"]
    h = {}
    for index in range(0, len(raw), 80):
        card = raw[index:index+80].decode("ascii")
        field = card[:8].strip()
        if field == "END":
            break
        if card[8:10] == "= ":
            val = card[10:].strip()
            h[field] = val.split("'")[1].strip() if val.startswith("'") else val.split("/")[0].strip()
    start = (index // 2880 + 1) * 2880
    assert h["BITPIX"] == "-32" and h["CTYPE1"] == "RA---SIN" and h["BUNIT"].lower() == "jy/beam"
    assert float(h["BSCALE"]) == 1 and float(h["BZERO"]) == 0
    assert float(h["CDELT2"]) == -float(h["CDELT1"])
    assert h["DATE-OBS"][:10] == str(observed(key))
    nx = int(h["NAXIS1"])
    ny = record.get("rows", int(h["NAXIS2"]))
    data = [struct.unpack_from(f">{nx}f", raw, start + j*nx*4) for j in range(ny)]
    ra, dec, a0, d0 = map(math.radians, (*META["askap_pointing"], float(h["CRVAL1"]), float(h["CRVAL2"])))
    l = math.cos(dec)*math.sin(ra-a0)
    m = math.sin(dec)*math.cos(d0) - math.cos(dec)*math.sin(d0)*math.cos(ra-a0)
    x = float(h["CRPIX1"]) - 1 + math.degrees(l)/float(h["CDELT1"])
    y = float(h["CRPIX2"]) - 1 + math.degrees(m)/float(h["CDELT2"]) - record.get("first_row", 0)
    scale = float(h["CDELT2"])*3600
    major, minor = (float(h[k])*3600 for k in ("BMAJ", "BMIN"))
    pa = math.radians(float(h["BPA"]))
    sn, cs = math.sin(pa), math.cos(pa)
    radius = major / scale
    assert min(x, y, nx-1-x, ny-1-y) * scale > 180 + major

    def stats(cx, cy):
        n = sg = sgg = sz = sgz = 0
        for j in range(math.ceil(cy-radius), math.floor(cy+radius)+1):
            for i in range(math.ceil(cx-radius), math.floor(cx+radius)+1):
                e, north = (cx-i)*scale, (j-cy)*scale
                if math.hypot(e, north) > major:
                    continue
                z = 1000 * data[j][i]
                assert math.isfinite(z)
                u = (e*sn + north*cs) / major
                v = (e*cs - north*sn) / minor
                g = math.exp(-0.5 * 2.3548**2 * (u*u + v*v))
                n += 1
                sg += g
                sgg += g*g
                sz += z
                sgz += g*z
        return n, sg, sgg, sz, sgz

    if key.startswith("VLASS"):
        # Fixed 10 arcsec grid. Keep the same pixel phase as the target.
        positions = [(x+i/scale, y+j/scale) for j in range(-180, 181, 10)
                     for i in range(-180, 181, 10) if 60 < math.hypot(i, j) < 180]
    else:
        positions = [(i, j) for j in range(ny) for i in range(nx)
                     if 60 < math.hypot(i-x, j-y)*scale < 180 and math.isfinite(data[j][i])]
        threshold = 4 * mad([data[j][i] for i, j in positions])
        shuffle(positions, stream)
        r = int(2*radius)
        bad = {(i, j) for j in range(ny) for i, z in enumerate(data[j])
               if abs(z) > threshold or not math.isfinite(z)}
        excluded = {(i+dx, j+dy) for i, j in bad
                    if math.hypot(i-x, j-y) < 180/scale + 2*r
                    for dx in range(-r, r+1) for dy in range(-r, r+1)}
        positions = [p for p in positions if p not in excluded]
        if key != "SB83431":
            positions = positions[:300]
    controls = [round(estimate(stats(i, j)), 10) for i, j in positions]
    return [float(h["CRVAL3"])/1e6, major, minor, *stats(x, y)], controls


def sexagesimal(value):
    d, m, s = map(float, value.split(":"))
    return d + m/60 + s/3600


def separation(p, q):
    a, d, b, e = map(math.radians, (*p, *q))
    z = math.sin((d-e)/2)**2 + math.cos(d)*math.cos(e)*math.sin((a-b)/2)**2
    return 7200*math.degrees(math.asin(math.sqrt(z)))


def compare(label, first, last):
    a, da = first
    b, db = last
    err = math.hypot(da, db)
    print(label, "change, error, local S/N", b-a, err, (b-a)/err,
          "ratio, error", b/a, b/a*math.hypot(da/a, db/b))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions to check the data")
    cli = argparse.ArgumentParser()
    cli.add_argument("--vlass", action="store_true", help="refit CADC byte ranges over HTTPS")
    cli.add_argument("--askap", type=Path, help="directory containing the six original CASDA cutouts")
    args = cli.parse_args()
    stream = random_words()
    files = {}
    if args.askap:
        for path in args.askap.glob("*.fits"):
            if path.stat().st_size < 3000000:
                files[hashlib.sha256(path.read_bytes()).hexdigest()] = path

    sky = json.loads((HERE / "queries.json").read_text())
    tns = 15 * sexagesimal(TNS["ra"]), sexagesimal(TNS["dec"])
    discovery = date.fromisoformat(TNS["discovery"])
    v = rows("vlass.csv")
    point = float(v[0]["ra"]), float(v[0]["dec"])
    print(TNS, tns, "separation in arcsec", separation(point, tns))
    print("SIMBAD", len(sky["SIMBAD"]), "titles", len(sky["SIMBAD_refs"]))
    for obj in sky["SIMBAD"]:
        print(obj["main_id"], obj["nbref"], separation(point, (float(obj["ra"]), float(obj["dec"]))))
    print("NED", len(sky["NED"]), sorted(set(o[2] for o in sky["NED"])))
    for name, objects in sky["RACS"].items():
        print(name, len(objects), "nearest arcsec", min(separation(point, p) for p in objects))
    for k in ("literature", "ADS_2026-12-14", "Skydex", "CASDA_filenames", "checker"):
        print(k, sky.get(k))

    controls = {key: [] for key in IMAGES}
    for item in rows("controls.csv"):
        controls[item["epoch"]].append(float(item["fitted_mJy"]))
    measurements, bands = {}, {}
    for row in rows("fits.csv"):
        key = row["epoch"]
        is_v = key.startswith("VLASS")
        values = [float(value) for name, value in row.items() if name != "epoch"]
        freq, major, minor, *sums = values
        bands[key] = freq
        flux = estimate(sums)
        all_values = controls[key]
        selected = all_values if is_v else all_values[:300]
        assert len(selected) == (892 if is_v else 300)
        noise = mad(selected)
        measurements[key] = flux, noise
        day = (observed(key)-discovery).days
        print(key, observed(key), day, freq, "beam", round(major, 2), round(minor, 2),
              "plot", [day, round(flux, 3), round(noise, 3)], "S/N", flux/noise,
              "3 x noise", 3*noise, "controls", len(selected))
        if len(all_values) > len(selected):
            print("all eligible", len(all_values), mad(all_values), flux/mad(all_values))
            # Vary the noise sample while holding the target fit fixed.
            size = len(selected)
            groups, unused = divmod(len(all_values), size)
            snrs = [flux / mad(all_values[i*size:(i+1)*size]) for i in range(groups)]
            print(key, "groups, size, unused", groups, size, unused,
                  "S/N min, max, count below 5", min(snrs), max(snrs), sum(s < 5 for s in snrs))
        if (is_v and args.vlass) or (not is_v and args.askap):
            rec = IMAGES[key]
            raw = cadc_block(rec) if is_v else files[rec["sha256"]].read_bytes()
            check, blank = refit(raw, key, stream)
            assert all(math.isclose(a, b, abs_tol=1e-8) for a, b in zip(check, values))
            assert len(blank) == len(all_values) and max(abs(a-b) for a, b in zip(blank, all_values)) < 1e-8
            print(key, "SHA-256, target and controls matched")
    assert set(measurements) == set(IMAGES)
    scan = sky["Skydex"]
    extra = sum(len(fields)-1 for fields in scan["multiple_pairs"].values())
    for snapshot in (scan, scan["refresh"]):
        counts = snapshot["counts"]
        located = counts["main coords"] + counts["related coords"]
        assert located + extra == snapshot["coordinates"]
        assert not snapshot["name_hits"] and not snapshot["within_60_arcsec"]
        assert snapshot["nearest_arcsec"] > 60
        print(snapshot["commit"], "files with coordinates, extra pairs", located, extra)
    assert all(rec["product"] in sky["CASDA_filenames"] for rec in IMAGES.values() if "cube" in rec)
    search = {}
    for row in v:
        key = row["epoch"]
        assert point == (float(row["ra"]), float(row["dec"]))
        f, sn = float(row["flux_mJy_beam"]), float(row["snr"])
        search[key] = f, f/sn
        print(key, "search flux, implied noise, input S/N", f, f/sn, sn)
    for row in rows("askap.csv"):
        key = row["epoch"].split("_")[0]
        f, err = measurements[key]
        assert observed(key).isoformat() == row["date"] and bands[key] == float(row["MHz"])
        assert int(row["nMC"]) == 300
        for value, col in ((f, "S_fixed_mJy"), (err, "sigS_MC_mJy"), (f/err, "SN_fixed")):
            assert abs(value - float(row[col])) < 1e-7
        if row["free_at_bound"] == "True":
            free = float(row["S_free_mJy"])
            print(key, "position bound, free and injected mJy", free, max(free, 0))
            assert key == "SB35216" and free < 0 and abs(f/err) < 3
        if f/err > 3:
            xy = float(row["free_dE"]), float(row["free_dN"])
            print(key, "E,N, length, injection errors", xy, math.hypot(*xy),
                  row["cen_err_E"], row["cen_err_N"])
    early, late = "VLASS3.1", "VLASS4.1"
    baseline = (observed(late)-observed(early)).days
    print("VLASS separation in days", baseline)
    compare("VLASS search", search[early], search[late])
    compare("VLASS refit", measurements[early], measurements[late])
    compare("RACS same band", measurements["SB20796"], measurements["SB67296"])
    for key in ("SB67296", "SB83431"):
        dt = (observed(key) - observed(late)).days
        w = 1 + min(0, dt/baseline)
        f, err = measurements[key]
        for label, data in (("search", search), ("refit", measurements)):
            a, da = data[early]
            b, db = data[late]
            high = a**(1-w) * b**w
            log_ratio = math.log(bands[late]/bands[key])
            alpha = math.log(high/f) / log_ratio
            fractional = math.hypot((1-w)*da/a, w*db/b)
            sigma = math.hypot(fractional, err/f) / log_ratio
            print(key, label, "days from last, 3 GHz estimate, error, alpha, error",
                  dt, high, high*fractional, alpha, sigma)
    assert [k for k, (f, e) in measurements.items() if k.startswith("SB") and f > 5*e] == ["SB83431"]
    assert all(measurements[k][0] > 5*measurements[k][1] for k in (early, late, "SB83431"))
    assert measurements[late][0] > measurements[early][0]


if __name__ == "__main__":
    main()
