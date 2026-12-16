"""Optional independent extraction from the three pinned CADC Quick Look files.
Usage: python3 -I -B vlass.py DIRECTORY > check.csv
Keep each downloaded tile under its archive basename. No third-party modules.
"""
import csv
import hashlib
import math
from pathlib import Path
from statistics import median
import struct
import sys


def extract(path, digest, positions):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f"unexpected SHA-256 for {path.name}")
    h = {}
    for start in range(0, len(raw), 80):
        card = raw[start:start+80].decode("ascii")
        key = card[:8].strip()
        if key == "END":
            break
        if card[8:10] == "= ":
            h[key] = card[10:].split(" /")[0].strip().strip("'").strip()
    offset = (start // 2880 + 1) * 2880
    nx = int(h["NAXIS1"])
    assert h["BITPIX"] == "-32" and h["BUNIT"] == "Jy/beam"
    assert h["CTYPE1"] == "RA---SIN" and h["CTYPE2"] == "DEC--SIN"
    assert all(float(h[f"PC{i}_{j}"]) == (i == j) for i in (1, 2) for j in (1, 2))
    assert not any(k.startswith("PV") and float(v) for k, v in h.items())
    assert float(h.get("BSCALE", 1)) == 1 and float(h.get("BZERO", 0)) == 0

    def project(ra, dec):
        a = math.radians(ra - float(h["CRVAL1"]))
        d, d0 = map(math.radians, (dec, float(h["CRVAL2"])))
        l = math.cos(d) * math.sin(a)
        m = math.sin(d)*math.cos(d0) - math.cos(d)*math.sin(d0)*math.cos(a)
        return [float(h[f"CRPIX{k}"]) - 1 + math.degrees(q)/float(h[f"CDELT{k}"])
                for k, q in enumerate((l, m), 1)]

    def pixel(x, y):
        return struct.unpack_from(">f", raw, offset + 4*(y*nx + x))[0]*1000

    def at(x, y):
        i, j = math.floor(x), math.floor(y)
        dx, dy = x-i, y-j
        return sum(wx*wy*pixel(i+u, j+v)
                   for u, wx in enumerate((1-dx, dx))
                   for v, wy in enumerate((1-dy, dy)))

    radio, optical = [project(*pos) for pos in positions]
    x, y = radio
    i, j = round(x), round(y)
    scale = 3600*float(h["CDELT2"])
    assert abs(scale-1) < 1e-8 and float(h["CDELT1"]) == -float(h["CDELT2"])
    sample = [pixel(u, v) for u in range(i-180, i+181) for v in range(j-180, j+181)
              if 60 < scale*math.hypot(u-x, v-y) < 180]
    sample = list(filter(math.isfinite, sample))
    bg = median(sample)
    mad = median(abs(s-bg) for s in sample)
    peak = max(pixel(i+u, j+v) for u in (-1, 0, 1) for v in (-1, 0, 1))
    return [path.name.split(".ql")[0], h["DATE-OBS"], float(h["CRVAL3"])/1e9,
            *(round(float(h[key])*3600, 6) for key in ("BMAJ", "BMIN")),
            *[round(z, 8) for z in (at(*radio), at(*optical), peak, bg, mad)], len(sample)]


if __name__ == "__main__":
    import json
    info = json.loads(Path(__file__).with_name("inputs.json").read_text())
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["epoch", "utc", "GHz", "major_as", "minor_as", "radio_mJy_beam",
                  "tns_mJy_beam", "max3_mJy_beam", "median_mJy_beam", "mad_mJy_beam", "pixels"])
    for filename, digest in info["tiles"].items():
        out.writerow(extract(Path(sys.argv[1])/filename, digest, [info["radio_deg"], info["tns_deg"]]))
