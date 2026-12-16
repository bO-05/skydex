"""Recompute derived results offline. Optional archive checks use only the standard library."""
import argparse
import csv
from datetime import date
import hashlib
from itertools import islice
import json
import math
from pathlib import Path
from statistics import median
import struct
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
CADC = 'https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/VLASS/'
PCG_MULT = 47026247687942121848144207491837523525


def mad(z):
    mid = median(z)
    return 1.4826 * median(abs(v-mid) for v in z)


def sep(p, q):
    a, d, b, e = map(math.radians, (*p, *q))
    h = math.sin((d-e)/2)**2 + math.cos(d)*math.cos(e)*math.sin((a-b)/2)**2
    return 7200*math.degrees(math.asin(math.sqrt(h)))


def header(raw):
    """Only for the specified single-plane, unscaled SIN images."""
    h = {}
    for off in range(0, len(raw), 80):
        s = raw[off:off+80].decode('ascii')
        key = s[:8].strip()
        if key == 'END':
            break
        if s[8:10] == '= ':
            value = s[10:].strip()
            if value.startswith("'"):
                value = value.split("'")[1].strip()
            else:
                value = value.split('/')[0].strip()
                try:
                    value = float(value)
                except ValueError:
                    pass
            h[key] = value
    else:
        raise ValueError('Truncated FITS header')
    assert h['BITPIX'] == -32 and h['BSCALE'] == 1 and h['BZERO'] == 0
    assert h['CTYPE1'] == 'RA---SIN' and h['CTYPE2'] == 'DEC--SIN'
    assert h['BUNIT'].lower() == 'jy/beam' and h['NAXIS3'] == h['NAXIS4'] == 1
    assert h['PC1_1'] == h['PC2_2'] == 1 and h['PC1_2'] == h['PC2_1'] == 0
    assert h['CDELT2'] == -h['CDELT1'] > 0
    return h, ((off+80+2879)//2880)*2880


def position(h, coord):
    a, d, a0, d0 = map(math.radians, (*coord, h['CRVAL1'], h['CRVAL2']))
    l = math.cos(d)*math.sin(a-a0)
    m = math.sin(d)*math.cos(d0) - math.cos(d)*math.sin(d0)*math.cos(a-a0)
    return (h['CRPIX1']-1 + math.degrees(l)/h['CDELT1'],
            h['CRPIX2']-1 + math.degrees(m)/h['CDELT2'])


def byte_range(name, start, length):
    req = Request(CADC + quote(name), headers={'Range': f'bytes={start}-{start+length-1}'})
    with urlopen(req, timeout=60) as reply:
        assert reply.status == 206 and reply.headers['Content-Range'].startswith(f'bytes {start}-')
        raw = reply.read()
        assert len(raw) == length
        return raw


def vlass(name, coord):
    """Hash the complete header and 101 full rows, shifted in at the edge."""
    prefix = byte_range(name, 0, 144000)
    h, size = header(prefix)
    x, y = position(h, coord)
    ix, iy = round(x), round(y)
    width = int(h['NAXIS1'])
    assert 50 <= ix < width-50 and 1 <= iy < h['NAXIS2']-1
    bottom = max(0, min(iy-50, int(h['NAXIS2'])-101))
    start = size + bottom*4*width
    block = byte_range(name, start, 101*4*width)

    def pixel(i, j):
        return 1000*struct.unpack_from('>f', block, 4*((j-bottom)*width+i))[0]

    val = sum(pixel(i, j)*(1-abs(i-x))*(1-abs(j-y))
              for i in (int(x), int(x)+1) for j in (int(y), int(y)+1))
    ann = [pixel(i, j) for i in range(ix-50, ix+51) for j in range(iy-50, iy+51)
           if bottom <= j < bottom+101 and 12 < math.hypot(i-x, j-y) <= 50 and math.isfinite(pixel(i, j))]
    assert len(ann) > 4000 and h['CRVAL3'] == 3e9
    return dict(file=name, date=h['DATE-OBS'][:10], GHz=h['CRVAL3']/1e9,
                flux=round(val, 8), rms=round(mad(ann), 8), n=len(ann),
                header_bytes=size, start=start, length=len(block),
                sha256=hashlib.sha256(prefix[:size]+block).hexdigest())


def pcg_initial(seed):
    """NumPy-compatible SeedSequence and PCG64 initialization for a single 32-bit seed."""
    mask = (1 << 32) - 1
    assert 0 <= seed <= mask
    key = 0x43b0d7e5

    def scramble(value, multiplier=0x931e8875):
        nonlocal key
        value ^= key
        key = key * multiplier & mask
        value = value * key & mask
        return value ^ (value >> 16)

    pool = [scramble(v) for v in (seed, 0, 0, 0)]
    for i in range(4):
        for j in range(4):
            if i != j:
                mixed = (0xca01f9dd * pool[j] - 0x4973f715 * scramble(pool[i])) & mask
                pool[j] = mixed ^ (mixed >> 16)
    key = 0x8b51f9dd
    words = [scramble(v, 0x58f38ded) for v in pool * 2]
    a, b, c, d = struct.unpack('<4Q', struct.pack('<8I', *words))
    inc = (((c << 64 | d) << 1) | 1) % (1 << 128)
    state = (((a << 64 | b) + inc) * PCG_MULT + inc) % (1 << 128)
    return [state, inc, None]


def permutation(n, initial):
    """PCG64 XSL-RR, low word first, then masked Fisher-Yates with rejection."""
    state, inc, pending = initial

    def words():
        nonlocal state
        if pending is not None:
            yield pending
        while True:
            state = (state*PCG_MULT + inc) % (1 << 128)
            u = ((state >> 64) ^ state) & ((1 << 64)-1)
            k = state >> 122
            value = ((u >> k) | (u << (64-k))) & ((1 << 64)-1)
            yield value & 0xffffffff
            yield value >> 32

    numbers = words()
    order = list(range(n))
    for i in range(n-1, 0, -1):
        mask = (1 << i.bit_length())-1
        j = next(numbers) & mask
        while j > i:
            j = next(numbers) & mask
        order[i], order[j] = order[j], order[i]
    return order


def control_trials(details, blanks):
    """Shuffle before masking, as in the image measurement. All annulus pixels are finite here."""
    ann = details['annulus']
    x, y = ann['centre_xy_pixels']
    scale = ann['arcsec_per_pixel']
    radius = 180 / scale
    lookup = {(i, j): value for i, j, value in blanks}
    pixels = [(i, j) for j in range(math.ceil(y-radius), math.floor(y+radius)+1)
              for i in range(math.ceil(x-radius), math.floor(x+radius)+1)
              if 60 < scale*math.hypot(i-x, j-y) < 180]
    saved = [pixels[k] for k in permutation(len(pixels), details['initial'])]
    assert [p for p in saved if p in lookup] == list(lookup)
    fits = [lookup.get(p) for p in pixels]
    below = 0
    for seed in range(300):
        order = permutation(len(pixels), pcg_initial(seed))
        accepted = (fits[k] for k in order if fits[k] is not None)
        noise = mad(list(islice(accepted, 300)))
        below += details['measurement']['flux'] / noise < 5
    print('October 21 S/N below 5:', below, 'of 300 trials of 300 fits, seeds 0–299')
    assert below == 200


def askap(path, coord, state):
    """Fixed beam + intercept. Refit centroid on the same fixed pixel mask."""
    raw = path.read_bytes()
    h, start = header(raw)
    nx, ny = int(h['NAXIS1']), int(h['NAXIS2'])
    img = [struct.unpack_from(f'>{nx}f', raw, start+j*nx*4) for j in range(ny)]
    x, y = position(h, coord)
    scale = 3600*h['CDELT2']
    a, b = h['BMAJ']/h['CDELT2'], h['BMIN']/h['CDELT2']
    angle = math.radians(h['BPA'])
    sn, cs = math.sin(angle), math.cos(angle)

    def patch(cx, cy):
        return [(i-cx, j-cy, img[j][i]*1000)
                for j in range(math.ceil(cy-a), math.floor(cy+a)+1)
                for i in range(math.ceil(cx-a), math.floor(cx+a)+1)
                if math.hypot(i-cx, j-cy) <= a and math.isfinite(img[j][i])]

    def fit(data, dx=0, dy=0):
        n = len(data)
        sg = sg2 = sz = sgz = 0.0
        for i, j, z in data:
            e, north = dx-i, j-dy
            u, v = (e*sn+north*cs)/a, (e*cs-north*sn)/b
            g = math.exp(-0.5*2.3548**2*(u*u+v*v))
            sg += g
            sg2 += g*g
            sz += z
            sgz += g*z
        cov = sgz-sg*sz/n
        amplitude = cov/(sg2-sg*sg/n)
        return amplitude, max(amplitude, 0)*cov

    data = patch(x, y)
    fixed = fit(data)[0]
    # Restrict the centroid search to one major FWHM. This is descriptive only.
    dx = dy = 0
    for step, width in ((0.5, math.ceil(2*a)), (0.05, 6), (0.005, 6)):
        points = [(dx+i*step, dy+j*step) for i in range(-width, width+1)
                  for j in range(-width, width+1) if math.hypot(dx+i*step, dy+j*step) <= a]
        dx, dy = max(points, key=lambda p: fit(data, *p)[1])

    cand = [(i, j) for j in range(ny) for i in range(nx)
            if 60 < scale*math.hypot(i-x, j-y) < 180 and math.isfinite(img[j][i])]
    cutoff = 4*mad([img[j][i] for i, j in cand])
    r = int(2*a)
    bad = {(i, j) for j in range(ny) for i in range(nx)
           if not math.isfinite(img[j][i]) or abs(img[j][i]) > cutoff}
    exclude = {(i+u, j+v) for i, j in bad for u in range(-r, r+1) for v in range(-r, r+1)}
    blanks = []
    for k in permutation(len(cand), state):
        i, j = cand[k]
        if (i, j) not in exclude:
            blanks.append((i, j, round(fit(patch(i, j))[0], 8)))
    info = dict(date=h['DATE-OBS'][:10], MHz=h['CRVAL3']/1e6,
                beam=[round(a*scale, 2), round(b*scale, 2)], flux=round(fixed, 8),
                east=round(-dx*scale, 5), north=round(dy*scale, 5),
                sha256=hashlib.sha256(raw).hexdigest())
    return info, blanks


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimization so checks remain active')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--vlass', action='store_true', help='remeasure CADC images over HTTPS')
    parser.add_argument('--askap', type=Path, help='directory of three CASDA cutouts')
    args = parser.parse_args()
    raw = (ROOT/'inputs.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == 'e5aaab7dc78a106bd39a96d8eb5ff0772ee2879dcf86b1894ca7d083c43b87c9'
    doc = json.loads(raw)
    opt = doc['simbad']
    t0 = date.fromisoformat(doc['tns']['discovery'])
    assert (date.fromisoformat(doc['tns']['received']) - t0).days == 1
    print('ICRS', opt, 'TNS', doc['tns'], 'published limits', doc['prior'])
    print('Recorded positive control', doc['search_control'])
    print('Recorded ADS results', doc['historical_ads'])
    checks = doc['sample_checks']
    misses = sum(v.startswith('no match') for v in checks.values())
    subsets = [k for k, v in checks.items() if 'subset' in v]
    limits = [k for k, v in checks.items() if v == 'limits only']
    assert (len(checks), misses, len(subsets), limits) == (23, 22, 2, ['2407.12097'])
    print(len(checks), 'samples,', misses, 'nonmatches, limits only', limits, 'subsets', subsets)
    neighbour = doc['simbad_neighbour']
    distance = sep(neighbour['position_deg'], doc['askap_position'])
    assert all(distance < d['measurement']['beam'][0] for d in doc['askap'].values())
    print(neighbour['name'], '%.2f arcsec from ASKAP target, inside all fit radii' % distance)
    cat = doc['racs_catalogues']
    nulls = [r['survey'] for r in cat['rows']
             if r['components_within_10arcmin'] > 0 and r['matches_within_radius'] == 0]
    assert len(nulls) == 4 and set(nulls) == {'low1', 'low2', 'mid', 'high'}
    print('RACS catalogue nulls within', cat['radius_arcsec'], 'arcsec at', cat['position_deg'], nulls)
    print('ASKAP position', doc['askap_position'], 'offset from optical (arcsec)',
          round(sep(opt, doc['askap_position']), 3))

    def day(r):
        return (date.fromisoformat(r['date'])-t0).days

    series = {}
    for tile, coord in doc['radio_positions'].items():
        rows = sorted([r for r in doc['vlass'] if tile in r['file']], key=day)
        series[tile] = rows
        assert len(rows) == 3 and day(rows[1]) < 0 < day(rows[2])
        print(tile, 'radio position', coord, 'offset (arcsec)', round(sep(opt, coord), 3))
        for r in rows:
            if args.vlass:
                assert vlass(r['file'], opt) == r, r['file']
            stamp, = [s for s in doc['stamp_fluxes'] if s['tile'] == tile and s['date'] == r['date']]
            sn = r['flux']/r['rms']
            print(r['date'], r['GHz'], 'GHz', day(r), 'days', r['flux'], '+/-', r['rms'],
                  'S/N %.3f, 3 rms %.4f' % (sn, 3*r['rms']), 'stamp', stamp['flux'], stamp['rms'])
            assert abs(r['flux']-stamp['flux']) < 0.3
            assert (sn > 50 if day(r) > 0 else abs(sn) < 1)
        early, late = rows[1:]
        change = late['flux']-early['flux']
        noise = math.hypot(early['rms'], late['rms'])
        print('interval', day(late)-day(early), 'days, change %.4f +/- %.4f mJy/beam' % (change, noise))
    assert len(series) == 2 and len({r['date'] for r in doc['vlass']}) == 3
    ref = series['T15t17.J122253+163000'][-1]
    dilation = 1 + doc['tns']['z']
    print('observer and nominal rest days', day(ref), day(ref)/dilation)
    # Each date only places the observation somewhere in a UTC day.
    print('rest days allowed by calendar dates: %.1f to %.1f' %
          ((day(ref)-1)/dilation, (day(ref)+1)/dilation))
    print('hypothetical 10%% scale shift %.2f vs local rms %.3f mJy/beam' %
          (0.10*ref['flux'], ref['rms']))
    print('tile position separation (arcsec)', sep(*doc['radio_positions'].values()))

    passes = []
    assert pcg_initial(42) == doc['askap']['260206']['initial']
    for cube, details in doc['askap'].items():
        r = details['measurement']
        table = ROOT/f'controls-{cube}.csv'
        assert hashlib.sha256(table.read_bytes()).hexdigest() == details['controls_sha256']
        with table.open() as f:
            blanks = [(int(k['x']), int(k['y']), float(k['mJy'])) for k in csv.DictReader(f)]
        assert len(set((i, j) for i, j, _ in blanks)) == len(blanks) >= 300
        if cube == '489840':
            control_trials(details, blanks)
        if args.askap:
            path = args.askap/f'cutout-imagecube-{cube}.fits'
            assert hashlib.sha256(path.read_bytes()).hexdigest() == r['sha256']
            info, fits = askap(path, doc['askap_position'], details['initial'])
            assert info == r and fits == blanks, cube
        z = [v for _, _, v in blanks]
        noise, allnoise = mad(z[:300]), mad(z)
        sn, sn_all = r['flux']/noise, r['flux']/allnoise
        offset = math.hypot(r['east'], r['north'])
        log_ratio = math.log(r['MHz']/(1000*ref['GHz']))
        alpha = math.log(r['flux']/ref['flux'])/log_ratio
        if sn >= 5 and -2 <= alpha <= 2.5:
            passes.append(cube)
        assert (sn >= 5) == (sn_all >= 5)
        print(cube, r['date'], day(r), 'days, vs June', day(r)-day(ref), 'days',
              r['MHz'], 'MHz', r['beam'], 'constrained offset %.3f arcsec' % offset,
              r['flux'], '+/- %.6f, S/N %.3f, all %d: %.6f, S/N %.3f' %
              (noise, sn, len(z), allnoise, sn_all))
        if cube in doc['historical_october_noise_mJy']:
            old_noise = doc['historical_october_noise_mJy'][cube]
            print('historical S/N from recorded noise only %.3f' % (r['flux']/old_noise))
        if sn >= 5:
            sigma_alpha = math.hypot(noise/r['flux'], ref['rms']/ref['flux'])/abs(log_ratio)
            print('conditional two-epoch index %+.2f +/- %.2f (local errors)' % (alpha, sigma_alpha))
    assert passes == ['492916']
    print('Qualifying ASKAP cubes', passes)


if __name__ == '__main__':
    main()
