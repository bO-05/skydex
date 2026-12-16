"""Optional offline extraction. Pass a directory containing the pinned downloads.
Use a fresh working directory for output. Python standard library only.
"""
import csv
import hashlib
import math
from pathlib import Path
import struct
import sys

# GET https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves
# POS=CIRCLE <ra> <dec> 0.0007 & FORMAT=csv, all bands, retrieved 2026-12-14.
ZTF = (
    ("target", "26.2988127 31.5446174", "67b3bb5f5446e9451daeafeb816b9d4dac4fbe2eb22973d35c6968b091c0f7e2"),
    ("303631068018994688", "26.20630212136 31.48399652566", "6d19a320ee1d092c39f0f973736b50e13f0c582998e8164843e52cdeed49692a"),
    ("303637939966660480", "26.22960335806 31.55684460290", "ad9603ffd8615b8d975f677256b645a97a2ee770639563f0f06f534b2002e7c5"),
    ("303639314356306688", "26.33755539121 31.62110569292", "add014fc3fb73fce13de09aac55368998a5ccaca052e54adcf928a640ee569f9"),
)
# GET https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product/tess2019279210107-s0017-0000000085294758-0161-s_lc.fits
TESS = "4c08641cc4b97014cadfc2636ebe554038d8c867751fc3452a1bde6169e0b04b"
# IRSA TAP CSV
# SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag FROM gaia_dr3_source
# WHERE CONTAINS(POINT('ICRS',ra,dec), CIRCLE('ICRS',26.29841024,31.54478113,0.016666667))=1
FIELD = "0a7e62b51fba22a75bc728c5f3b0f4e0b54acf459f33b2623c9b438e429cfe42"
# ESA Gaia TAP CSV
# SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id=303637562009656704
ORBIT = "13de0152a7f1c9bd7b1bf7558f9ae34ec6ecf0da4268c2ab8946341c6cab7c3a"


def read(name, digest):
    data = (Path(sys.argv[1]) / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Archive contents changed for " + name)
    return data


def subset(name, digest, fields):
    rows = csv.DictReader(read(name, digest).decode().splitlines())
    with open(name, "x", newline="") as out:
        writer = csv.DictWriter(out, fields.split(), extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    for tag, center, sha in ZTF:
        fields = "oid expid hjd mjd mag magerr catflags filtercode"
        subset(tag + ".csv", sha, fields + (" ra dec programid" if tag == "target" else ""))
    subset("orbit.csv", ORBIT, "source_id solution_type period period_error")
    with Path("field.csv").open("xb") as out:
        out.write(read("field.csv", FIELD))
    raw = read("s17.fits", TESS)
    # Specific to this hash. HDU 1, 100-byte rows, TIME / PDCSAP_FLUX / QUALITY.
    def card(i):
        return raw[i:i+80].decode().split("=")[1].split("/")[0].strip()
    with open("tess.csv", "x", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["btjd", "pdcsap", "quality"])
        for j in range(int(card(6080))):
            t, y, q = struct.unpack_from(">d24xf4xi", raw, 20160 + 100*j)
            # Keep missing rows as placeholders. Nine digits round-trip binary32.
            writer.writerow([t, format(y, ".9g"), q] if math.isfinite(t+y) else ["", "", q])
    print("TIC, sector, release, BJD offset, cadence (d)", *(card(i) for i in (1760,1840,1600,13920,15200)))
