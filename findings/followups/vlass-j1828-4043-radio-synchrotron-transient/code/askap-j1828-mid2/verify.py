"""Recompute the J1828 ASKAP comparison. Standard library, offline.

With --image PATH, also reconstruct every tabulated sum from the exact CASDA
cutout. FITS support is deliberately limited to this hash-pinned primary HDU.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
from statistics import median
import struct

ROOT = Path(__file__).resolve().parent
DIGESTS = {
    "inputs.json": "0cd354a7918ea3ce4c30d449c1140c7c3affe6e904025b6e2126f0c584913739",
    "sums.csv": "e21a663bea7f3a88bafc9de185325162f753e3b234a5f3d998f0061f2511c7cc",
}
for filename, expected in DIGESTS.items():
    if hashlib.sha256((ROOT / filename).read_bytes()).hexdigest() != expected:
        raise ValueError("Changed input: " + filename)

DATA = json.loads((ROOT / "inputs.json").read_text())
H = DATA["header"]
P = DATA["parent"]
RA, DEC = float(P["ra_deg"]), float(P["dec_deg"])
SCALE = float(H["CDELT2"]) * 3600
MAJOR, MINOR = (float(H[k]) * 3600 for k in ("BMAJ", "BMIN"))
PA = math.radians(float(H["BPA"]))
NX, NY = int(H["NAXIS1"]), int(H["NAXIS2"])
MJD0 = dt.datetime(1858, 11, 17)


def check(ok, label):
    if not ok:
        raise ValueError(label)


def separation(a, d, a0=RA, d0=DEC):
    da, dd = math.radians(float(a)-a0), math.radians(float(d)-d0)
    h = math.sin(dd/2)**2 + math.cos(math.radians(float(d))) * math.cos(
        math.radians(d0)) * math.sin(da/2)**2
    return 7200 * math.degrees(math.asin(math.sqrt(h)))


def pixel():
    # Orthographic SIN, identity PC, no slant, zero-based array indices.
    da = math.radians(RA - float(H["CRVAL1"]))
    d, d0 = map(math.radians, (DEC, float(H["CRVAL2"])))
    u = math.cos(d) * math.sin(da)
    v = math.sin(d)*math.cos(d0) - math.cos(d)*math.sin(d0)*math.cos(da)
    return tuple(float(H["CRPIX"+i])-1 + math.degrees(z)/float(H["CDELT"+i])
                 for i, z in zip("12", (u, v)))


def footprint():
    x, y = pixel()
    r = MAJOR / SCALE
    return [(i, j, (x-i)*SCALE, (j-y)*SCALE)
            for j in range(math.ceil(y-r), math.floor(y+r)+1)
            for i in range(math.ceil(x-r), math.floor(x+r)+1)
            if math.hypot(x-i, y-j) <= r]


def grid(mask):
    # Same fractional pixel centre and full mask at every control.
    yield "target", 0, 0
    xmin, xmax = min(i for i, *_ in mask), max(i for i, *_ in mask)
    ymin, ymax = min(j for _, j, *_ in mask), max(j for _, j, *_ in mask)
    for dy in range(-NY, NY+1):
        if dy % 5 or ymin+dy < 0 or ymax+dy >= NY:
            continue
        for dx in range(-NX, NX+1):
            if dx % 5 or xmin+dx < 0 or xmax+dx >= NX:
                continue
            if 60 < SCALE*math.hypot(dx, dy) < 180:
                yield "control", dx, dy
    # Shift just the kernel in the fixed target aperture, east/north in arcsec.
    for n in range(-math.floor(MAJOR), math.floor(MAJOR)+1):
        for e in range(-math.floor(MAJOR), math.floor(MAJOR)+1):
            if math.hypot(e, n) <= MAJOR:
                yield "position", e, n


def kernel(mask, east=0, north=0):
    s, c = math.sin(PA), math.cos(PA)
    for _, _, x, y in mask:
        e, n = x-east, y-north
        q = ((e*s+n*c)/MAJOR)**2 + ((e*c-n*s)/MINOR)**2
        yield math.exp(-4*math.log(2)*q)


def read_image(path):
    raw = path.read_bytes()
    check(hashlib.sha256(raw).hexdigest() == DATA["cutout_sha256"], "cutout hash")
    cards = {}
    for k in range(0, len(raw), 80):
        line = raw[k:k+80].decode("ascii")
        if line.startswith("END "):
            break
        if line[8:10] == "= ":
            v = line[10:].strip()
            cards[line[:8].strip()] = v.split("'")[1].strip() if v[0]=="'" else v.split("/")[0].strip()
    check(all(cards[key] == val for key, val in H.items()), "header mismatch")
    start = ((k+80+2879)//2880)*2880
    return struct.unpack_from(f">{NX*NY}f", raw, start)


def fit(image=None):
    mask = footprint()
    base = list(kernel(mask))
    controls, best = [], None
    with (ROOT/"sums.csv").open(newline="") as f:
        rows = csv.reader(f)
        check(next(rows) == ["fit","dx_or_e","dy_or_n","sum_I","sum_I_beam"], "columns")
        for kind, x, y in grid(mask):
            label, a, b, total, weighted = next(rows)
            check((label, int(a), int(b)) == (kind, x, y), "incomplete grid")
            total, weighted = float(total), float(weighted)
            shift = kind == "position"
            beam = list(kernel(mask, x, y)) if shift else base
            if image is not None:
                dx, dy = (0, 0) if shift else (x, y)
                vals = [1000*image[(j+dy)*NX+i+dx] for i,j,*_ in mask]
                for calc, saved in [(math.fsum(vals), total),
                                    (math.fsum(t*g for t,g in zip(vals, beam)), weighted)]:
                    check(abs(calc-saved)<1e-7, "image sum mismatch")
            # Regression of I on a unit-peak beam plus an unconstrained constant.
            avg = math.fsum(beam)/len(beam)
            cov = weighted-avg*total
            amp = cov / math.fsum((v-avg)**2 for v in beam)
            if shift:
                # Largest reduction in squared residuals over a constant sky.
                if amp > 0 and (best is None or amp*cov > best[0]):
                    best = amp*cov, x, y
            elif kind == "target":
                signal = amp
            else:
                controls.append(amp)
        check(next(rows, None) is None, "extra rows")
    med = median(controls)
    noise = 1.4826*median(abs(v-med) for v in controls)
    print("Centre, aperture pixels, grid optimum (E,N arcsec)", pixel(), len(mask), best[1:])
    print("Controls, median, max, >= target", len(controls), med, max(controls),
          sum(v >= signal for v in controls))
    print("Fixed peak, scaled MAD, ratio", signal, noise, signal/noise)
    check(len(controls) == 896 and max(controls) < signal and best[1:] == (1, 0), "controls or position")
    check(round(signal/noise, 2) == 7.57 and signal/noise >= 5, "local detection")
    old = DATA["previous_fit"]
    ratio = float(old["peak_mJy_beam"]) / float(old["scatter_mJy_beam"])
    print("Earlier fit from log, controls and ratio", old["vetoed_sample_size"], ratio)
    check(old["vetoed_sample_size"] == 300 and round(ratio, 1) == 7.8, "earlier fit")
    return signal, noise


def check_photometry():
    for oid, other in DATA["ztf_other_nights_catflags_zero"].items():
        night = [r for r in DATA["ztf"] if r["oid"] == oid]
        for r in night:
            check(float(r["mag"]) < other["min_mag"] and
                  float(r["limitmag"]) < other["min_limitmag"], "ZTF selection ranks")
            print(oid, r["expid"], "limitmag, sharp", r["limitmag"], r["sharp"])
        brightest = min(night, key=lambda r: float(r["mag"]))
        sharp = float(brightest["sharp"])
        check(sharp > other["max_sharp"] and
              sharp == max(float(r["sharp"]) for r in night), "ZTF maximum sharp")

    visits = DATA["neowise_w2_visits"]
    total = missing = changed = 0
    for visit in visits:
        good, extra = visit["with_error"], visit["missing_error"]
        total += len(good) + len(extra)
        missing += len(extra)
        changed += median(good + extra) != median(good)
    print("W2 rows, missing errors, changed medians, visits", total, missing, changed, len(visits))
    check((total, missing, changed, len(visits)) == (503, 22, 11, 20), "W2 sensitivity")


def run(image):
    print(P["iau_name"], P["at"], P["sha"], RA, DEC, "cone separation", separation(*DATA["query_deg"]))
    print("Approximate cutout centre, side (pixels), half-width (arcmin)",
          [round(x, 5) for x in DATA["query_deg"]], (NX, NY), NX*SCALE/120)
    print("Beam and scale (arcsec)", MAJOR, MINOR, SCALE, "PA", H["BPA"])
    signal, noise = fit(image)
    mid, high, low = (DATA["components"]["AS110.racs_"+t] for t in
                      ("mid_components_v01", "high_components_v01", "low2_v02"))
    t0 = MJD0 + dt.timedelta(days=float(mid["scan_start_mjd"]))
    t1 = dt.datetime.fromisoformat(H["DATE-OBS"])
    field = mid["source_id"].rsplit("_", 1)[0]
    pair = [r for r in DATA["images"] if f".{field}." in r["filename"]]
    check([r["obs_id"] for r in pair] == ["ASKAP-"+mid["sbid"], "ASKAP-"+H["SBID"]]
          and pair[1]["obs_publisher_did"] == "cube-"+DATA["previous_fit"]["cube"], "field pair")
    area_ratio = float(mid["psf_maj"]) * float(mid["psf_min"]) / (MAJOR * MINOR)
    print("Matched field, earlier/later beam area", field, area_ratio)
    check(round(area_ratio, 2) == 2.14, "beam areas")
    for sb, when in [(mid["sbid"], t0), (H["SBID"], t1)]:
        row, = [r for r in DATA["images"] if r["obs_id"] == "ASKAP-"+sb]
        freq = 299792458 / ((float(row["em_min"])+float(row["em_max"]))/2) / 1e6
        print(row["obs_publisher_did"], sb, when, freq, row["quality_level"])
        check(abs(freq-float(H["CRVAL3"])/1e6)<0.01 and
              abs(((when-MJD0).total_seconds()-86400*float(row["t_min"])))<10, "epoch/band")
    for row in [mid, high, low]:
        print(row["source_id"], "peak, error, beam, raw/corrected offsets, RA residual/e_ra",
              row["peak_flux"], row["e_peak_flux"], row["psf_maj"], row["psf_min"],
              separation(row["ra"], row["dec"]), separation(row["ra"], row["dec_corr"]),
              (float(row["ra"])-RA)/float(row["e_ra"]))
    check(t0.date().isoformat() == P["radio"][0]["date_obs"] and
          t1.date().isoformat() == "2024-10-19", "dates")
    check(round(separation(*DATA["query_deg"]), 3) == 0.022, "parent position")
    check([round(separation(r["ra"],r["dec_corr"]),2) for r in (mid,high,low)]
          == [0.84,1.28,3.54], "coordinate offsets")
    for row, published in zip([mid, high], P["radio"]):
        check(round(float(row["peak_flux"]), 2)==float(published["value"]), "parent peak")
    print("Parent", P["radio"])
    print("Mid deconvolved major/error", mid["dc_maj_axis"], mid["e_dc_maj_axis"])
    for row in DATA["ps1"]:
        a, d = float(row["raMean"]), float(row["decMean"])
        print(row["objName"], row["nDetections"], "parent/raw mid/corrected mid offsets",
              separation(a,d), *(separation(mid["ra"],mid[k],a,d) for k in ("dec","dec_corr")))
    check([round(separation(r["raMean"],r["decMean"]),2) for r in DATA["ps1"]]
          == [1.88,0.08], "optical neighbours")
    check(round((float(high["ra"])-RA)/float(high["e_ra"]),2) == 6.05, "high RA")
    check(len(DATA["ztf"]) == 3, "selected photometry")
    for row in DATA["ztf"]:
        date = (MJD0+dt.timedelta(days=float(row["mjd"]))).date()
        check(date.isoformat()=="2018-11-13" and int(row["catflags"])==0, "ZTF selection")
        print(date, int(float(row["mjd"])), row["filtercode"], row["mag"], row["magerr"], "offset", separation(row["ra"], row["dec"]))
    check_photometry()
    early, err = float(mid["peak_flux"]), float(mid["e_peak_flux"])
    delta, scale = signal-early, math.hypot(noise,err)
    print("Difference, nominal uncertainty, ratio", delta, scale, delta/scale)
    check([round(x,2) for x in (delta, scale, delta/scale)] == [0.40,0.42,0.94], "contrast")
    check((round(delta,3),round(scale,3)) == (0.398,0.425), "reported difference")
    plots = []
    for t, s, e in [(t0,early,err),(t1,signal,noise)]:
        start = dt.datetime(t.year,1,1)
        plots.append([round(t.year+(t-start)/(dt.datetime(t.year+1,1,1)-start),5),
                       round(s,3), round(e,3)])
    print("Plot", plots)
    check(plots == [[2020.99221, 2.389, 0.212], [2024.79895, 2.787, 0.368]], "plot")
    print("PASS" + (" including original cutout" if image is not None else " from bundled inputs"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", type=Path, help="optional original CASDA cutout")
    args = parser.parse_args()
    run(read_image(args.image) if args.image else None)
