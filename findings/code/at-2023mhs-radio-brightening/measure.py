"""Optional remeasurement of four specific uncompressed survey images. Standard library only."""
from math import sin, cos, exp, radians, degrees, hypot, isfinite
from statistics import median
from pathlib import Path
import struct
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parent


def read_image(path, digest, ra, dec):
    b = path.read_bytes()
    if hashlib.sha256(b).hexdigest() != digest:
        raise ValueError(f"Unexpected image hash for {path.name}")
    h = {}
    for pos in range(0, len(b), 80):
        line = b[pos:pos+80].decode("ascii")
        if line.startswith("END "):
            break
        if line[8:10] == "= ":
            key = line[:8].strip()
            value = line[10:].strip()
            if value.startswith("'"):
                h[key] = value.split("'")[1].strip()
            else:
                try:
                    h[key] = float(value.split("/")[0])
                except ValueError:
                    pass
    assert h["BITPIX"] == -32 and h["CTYPE1"] == "RA---SIN" and h["CTYPE2"] == "DEC--SIN"
    width = int(h["NAXIS1"])
    start = (pos // 2880 + 1) * 2880

    def sample(i, j):
        return 1000 * struct.unpack_from(">f", b, start + 4 * (j * width + i))[0]

    # Orthographic projection, zero-based pixel centres.
    da = radians(ra - h["CRVAL1"])
    d, d0 = radians(dec), radians(h["CRVAL2"])
    x = h["CRPIX1"] - 1 + degrees(cos(d)*sin(da))/h["CDELT1"]
    y = h["CRPIX2"] - 1 + degrees(sin(d)*cos(d0) - cos(d)*sin(d0)*cos(da))/h["CDELT2"]
    scale = 3600 * h["CDELT2"]
    r = int(180 / scale) + 1
    ann = [(i, j) for j in range(round(y)-r, round(y)+r+1)
           for i in range(round(x)-r, round(x)+r+1)
           if 60 < hypot(i-x, j-y)*scale < 180 and isfinite(sample(i, j))]
    values = [sample(i,j) for i,j in ann]
    center = median(values)
    noise = 1.4826 * median(abs(f-center) for f in values)
    info = dict(date=h["DATE-OBS"][:10], beam=[h["BMAJ"]*3600, h["BMIN"]*3600],
                MHz=h["CRVAL3"]/1e6, ann_mad=noise, n_ann=len(ann))
    return h, x, y, sample, ann, info


def centroid(h, x, y, sample):
    # Profile out the constant and beam amplitude. Hold the pixels fixed as
    # the trial centroid moves, so all residual sums have the same support.
    scale = 3600*h["CDELT2"]
    a, b, pa = h["BMAJ"]*3600/scale, h["BMIN"]*3600/scale, radians(h["BPA"])
    r = 1.5*a
    points = [(i-x, j-y, sample(i,j)) for j in range(int(y-r), int(y+r)+1)
              for i in range(int(x-r), int(x+r)+1) if hypot(i-x, j-y) <= r]
    def trial(dx,dy):
        n = g = gg = f = gf = ff = 0
        for i,j,z in points:
            u = ((dx-i)*sin(pa)+(j-dy)*cos(pa))/a
            v = ((dx-i)*cos(pa)-(j-dy)*sin(pa))/b
            t = exp(-0.5*2.3548**2*(u*u+v*v))
            n += 1
            g += t
            gg += t*t
            gf += t*z
            f += z
            ff += z*z
        flux = amplitude((n,g,gg,f,gf))
        return ff-f*f/n-flux*(gf-g*f/n), dx, dy, flux
    dx = dy = 0
    step = a/4
    for level in range(12):
        width = 4 if level == 0 else 1
        offsets = range(-width, width+1)
        _,dx,dy,flux = min(trial(dx+i*step,dy+j*step) for i in offsets for j in offsets
                           if hypot(dx+i*step,dy+j*step) <= a)
        step /= 2
    return [-dx*scale, dy*scale, flux]  # east, north (arcsec), mJy


def vlass(path, digest, ra, dec):
    h, x, y, sample, _, info = read_image(path, digest, ra, dec)
    i, j = int(x), int(y)
    a, b = x-i, y-j
    terms = [sample(i+u, j+v)*s*t for u,s in enumerate((1-a,a)) for v,t in enumerate((1-b,b))]
    peak = max(sample(round(x)+u, round(y)+v) for u in (-1,0,1) for v in (-1,0,1))
    if h["DATE-OBS"].startswith("2024"):
        info["fit"] = centroid(h, x, y, sample)
    return dict(info, weighted_terms=terms, peak=peak)


def shuffle(items):
    # PCG64 initial state for seed 42. Low word first, masked rejection
    # and Fisher-Yates reproduce the per-image permutation.
    def words():
        state = 274674114334540486603088602300644985544
        while True:
            state = (state * 47026247687942121848144207491837523525
                     + 332724090758049132448979897138935081983) % (1 << 128)
            rot = state >> 122
            z = ((state >> 64) ^ state) % (1 << 64)
            out = (z >> rot) | (z << (64-rot))
            yield out % (1 << 32)
            yield (out >> 32) % (1 << 32)
    stream = words()
    for i in range(len(items)-1, 0, -1):
        mask = (1 << i.bit_length()) - 1
        j = next(stream) & mask
        while j > i:
            j = next(stream) & mask
        items[i], items[j] = items[j], items[i]


def amplitude(sums):
    n, g, gg, f, gf = sums
    return (n*gf-g*f)/(n*gg-g*g)


def askap(path, digest, ra, dec):
    h, x, y, sample, ann, info = read_image(path, digest, ra, dec)
    scale = 3600 * h["CDELT2"]
    major, minor = (v / scale for v in info["beam"])
    pa = radians(h["BPA"])
    def fit(cx, cy):
        n = g = gg = f = gf = 0
        for j in range(int(cy-major), int(cy+major)+1):
            for i in range(int(cx-major), int(cx+major)+1):
                e, north = cx-i, j-cy
                flux = sample(i,j)
                if hypot(e,north) > major or not isfinite(flux):
                    continue
                u = (e*sin(pa)+north*cos(pa))/major
                v = (e*cos(pa)-north*sin(pa))/minor
                beam = exp(-0.5*2.3548**2*(u*u+v*v))
                n += 1
                g += beam
                gg += beam*beam
                f += flux
                gf += flux*beam
        return [n,g,gg,f,gf]
    shuffle(ann)
    blanks = []
    half = int(2*major)
    for i, j in ann:
        if all(abs(sample(u,v)) <= 4*info["ann_mad"]
               for v in range(j-half,j+half+1) for u in range(i-half,i+half+1)):
            blanks.append(round(amplitude(fit(i,j)), 10))
            if len(blanks) == 300:
                break
    return dict(info, sums=fit(x,y), blanks=blanks, fit=centroid(h, x, y, sample))


def measure(folder, inputs):
    results = []
    hms, dms = inputs["tns_hms_dms"]
    def decimal(a,b,c):
        return a+b/60+c/3600
    optical = (15*decimal(*hms), decimal(*dms))
    for row in inputs["images"]:
        fn = askap if row["survey"] == "ASKAP" else vlass
        path = folder / row["file"]
        result = fn(path, row["sha256"], *inputs["position"])
        second = fn(path, row["sha256"], *optical)
        result["at_tns"] = second["sums" if fn is askap else "weighted_terms"]
        results.append(result)
    return results


if __name__ == "__main__":
    data = json.loads((ROOT/"inputs.json").read_text())
    print(json.dumps(measure(Path(sys.argv[1]), data), indent=2))
