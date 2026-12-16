"""Recompute the light curves and field checks. Python 3.10+, standard library."""
import argparse
import csv
import hashlib
import json
import math
import struct
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from statistics import mean, median, stdev
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
INFO = json.loads((ROOT / 'inputs.json').read_text())
RA, DEC = INFO['pointing']
DAY0 = datetime(1858, 11, 17)


def table(name):
    with (ROOT / name).open() as f:
        return list(csv.DictReader(f))


def separation(ra, dec):
    a, d, d0 = map(math.radians, [ra - RA, dec, DEC])
    h = math.sin((d - d0) / 2)**2 + math.cos(d) * math.cos(d0) * math.sin(a / 2)**2
    return 7200 * math.degrees(math.asin(math.sqrt(h)))


def aggregate(rows):
    """Keep sufficient statistics for disjoint quality subsets."""
    sums = defaultdict(lambda: [0, 0., 0.])
    for r in rows:
        n, band = int(float(r['MJD'])), r['F']
        e, depth = float(r['duJy']), float(r['mag5sig'])
        good = int(r['err']) == 0 and float(r['chi/N']) < 5 and e > 0
        if good and e < 100 and depth > 18.5:
            cut = 'strict'
        elif good and e < 150 and depth > 17.5:
            cut = 'extra'
        else:
            sums[n, band, 'reject'][0] += 1
            continue
        s = sums[n, band, cut]
        s[0] += 1
        s[1] += 1 / e**2
        s[2] += float(r['uJy']) / e**2
    return sums


def download(name, meta):
    if 'url' in meta:
        with urlopen(meta['url'], timeout=60) as r:
            return r.read()
    url = INFO['cadc'] + quote(name)

    def block(start, size):
        req = Request(url, headers={'Range': f'bytes={start}-{start+size-1}'})
        with urlopen(req, timeout=60) as r:
            assert r.status == 206 and r.headers['Content-Range'].startswith(f'bytes {start}-')
            data = r.read()
            assert len(data) == size
            return data

    h, stride = meta['header'], meta['width'] * 4
    return block(0, h) + block(h + stride * meta['first'], stride * meta['rows'])


def mad(values):
    centre = median(values)
    return median(abs(x - centre) for x in values)


def measure(b, meta):
    """Restricted to the hashed, unscaled float32 SIN projections below."""
    assert hashlib.sha256(b).hexdigest() == meta['sha256']
    h = {}
    for i in range(0, len(b), 80):
        card = b[i:i+80].decode()
        if card[:8].strip() == 'END':
            break
        if card[8] == '=':
            h[card[:8].strip()] = card[10:30].strip().strip("'").strip()
    start = (i // 2880 + 1) * 2880
    assert int(h['BITPIX']) == -32 and h['BUNIT'].upper().startswith('JY')
    assert h['CTYPE1'] == 'RA---SIN' and h['CTYPE2'] == 'DEC--SIN'
    assert float(h.get('BSCALE', 1)) == 1 and float(h.get('BZERO', 0)) == 0
    width = int(h['NAXIS1'])
    rows = meta.get('rows', int(h['NAXIS2']))
    first = meta.get('first', 0)
    pix = float(h['CDELT2']) * 3600
    dr, d, dc = map(math.radians, (RA - float(h['CRVAL1']), DEC, float(h['CRVAL2'])))
    u = math.cos(d)*math.sin(dr)
    v = math.sin(d)*math.cos(dc) - math.cos(d)*math.sin(dc)*math.cos(dr)
    x, y = [float(h['CRPIX'+i])-1 + math.degrees(t)/float(h['CDELT'+i])
            for i, t in [('1', u), ('2', v)]]
    ix, iy = round(x), round(y)

    def pixel(a, c):
        assert 0 <= a < width and first <= c < first + rows
        return struct.unpack_from('>f', b, start + 4*((c-first)*width+a))[0]*1000

    radio = 'first' in meta
    major, minor = [3600*float(h[key]) for key in ('BMAJ','BMIN')]
    inner = 60 if radio or major > 10 else 30
    outer = 180 if radio else 4*inner
    extent = math.ceil(outer / pix)
    ann = []
    for j in range(max(first, iy-extent), min(first+rows, iy+extent+1)):
        for i in range(max(0, ix-extent), min(width, ix+extent+1)):
            if inner < math.hypot(i-x, j-y)*pix < outer:
                p = pixel(i, j)
                if math.isfinite(p):
                    ann.append(p)
    result = dict(x=x, y=y, beam=[major, minor], n=len(ann), mad=mad(ann),
                  MHz=float(h['CRVAL3' if radio else 'RESTFRQ'])/1e6,
                  peak=max(pixel(ix+i, iy+j) for j in (-1,0,1) for i in (-1,0,1)))
    if radio:
        # One restoring beam plus constant at a fixed subpixel position.
        # All off-source grid positions have the same pixel phase.
        theta = math.radians(float(h['BPA']))
        s, c = math.sin(theta), math.cos(theta)
        kernel = []
        for j in range(-6, 7):
            for i in range(-6, 7):
                east, north = (x-ix-i)*pix, (iy+j-y)*pix
                r2 = ((east*s+north*c)/major)**2 + ((east*c-north*s)/minor)**2
                kernel.append((i,j,math.exp(-4*math.log(2)*r2)))
        avg = mean(t for i,j,t in kernel)
        norm = sum((t-avg)**2 for i,j,t in kernel)

        def fit(a, b):
            return sum((t-avg)*pixel(a+i,b+j) for i,j,t in kernel)/norm

        result['cross'] = sum((t-avg)*pixel(ix+i,iy+j) for i,j,t in kernel)
        result['norm'] = norm
        if ix > 180 and width - ix > 180:
            result['controls'] = [fit(ix+i,iy+j) for i in range(-180,181,10)
                                  for j in range(-180,181,10) if 60 < math.hypot(i,j) < 180]
    return result


def optical(raw):
    alerts = table('alerts.csv')
    assert all(r['sign'] == '1' for r in alerts)
    counts = Counter(r['pid'] for r in alerts)
    unique = list({r['pid']: r for r in alerts}.values())
    assert len(alerts) == 7 and len(unique) == 6
    print('ZTF positive alerts / exposures / repeated pid', len(alerts), len(unique),
          [k for k in counts if counts[k] > 1])
    times = [float(r['mjd']) for r in unique]
    limits = INFO['ZTF_upper_limits']['counts_by_integer_mjd']
    first_night = int(min(times))
    assert str(first_night) not in limits  # No ambiguity from rounding to days.
    before = sum(n for day, n in limits.items() if int(day) < first_night)
    print('ZTF upper limits before first alert', before)
    assert before == 20
    for t in (min(times), max(times)):
        print('MJD', round(t, 4), (DAY0+timedelta(days=t)).date())
    for band in 'gr':
        rows = [r for r in unique if r['band'] == band]
        print('ZTF', band, [(r['mag'], r['err']) for r in rows])
    for group in (alerts, unique):
        dx, dy = [mean(float(r[k+'_mas']) for r in group)/1000 for k in ('east','north')]
        coord = RA+dx/(3600*math.cos(math.radians(DEC))), DEC+dy/3600
        print(len(group), 'positions, mean and separation (arcsec)', coord, separation(*coord))
    sums = {(int(r['night']),r['band'],r['cut']):
            [int(r['count']),float(r['sum_w']),float(r['sum_wf'])] for r in table('atlas.csv')}
    if raw:
        with raw.open() as f:
            assert aggregate(csv.DictReader(f)) == sums
    counts = Counter()
    for (_, _, cut), (n, _, _) in sums.items():
        counts[cut] += n
    print('ATLAS rows', counts.total(), 'failed loose', counts['reject'],
          'additional failures under strict cuts', counts['extra'])
    assert counts == {'reject': 241, 'extra': 619, 'strict': 3460}
    nights = {n for n, _, _ in sums}
    adjacent = max(n for n in nights if n < 60945), min(n for n in nights if n > 60945)
    print('ATLAS nights bracketing radio date (all rows)', adjacent)
    assert 60945 not in nights and adjacent == (60942, 60948)

    def combine(samples):
        count, w, wf = map(sum, zip(*samples))
        return count, wf/w, w**-0.5, wf/math.sqrt(w)

    for strict in (False, True):
        included = defaultdict(list)
        months = defaultdict(list)
        for (n,band,cut), stats in sums.items():
            if cut == 'reject' or (strict and cut != 'strict'):
                continue
            included[n,band].append(stats)
            if n >= 60676:
                months[60676 + (n-60676)//30*30].append((band, stats))
        bins = {k:combine(v) for k,v in sorted(included.items())}
        hits = [k for k,v in bins.items() if v[3] >= 5]
        print('strict' if strict else 'loose', 'rows, bins, range, +5, -5',
              sum(v[0] for v in bins.values()), len(bins), min(bins), max(bins),
              len(hits), sum(v[3] <= -5 for v in bins.values()))
        print(hits)
        assert len(hits) == (7 if strict else 8) and all(59408 <= n <= 59436 for n,b in hits)
        for k in [(59410,'o'),(59414,'o'),(59420,'o'),(59434,'c')]:
            count, f, err, sn = bins[k]
            print(k, count, 'uJy, error, S/N, AB', f, err, sn, -2.5*math.log10(f/3.631e9))
        if strict:
            outside = [v[3] for (n, _), v in bins.items() if not 59395 <= n <= 59470]
            dip = bins[59398, 'o'][3]
            print('Outside event count, sample SD and 59398o S/N', len(outside), stdev(outside), dip)
            assert (len(outside), round(stdev(outside), 2), round(dip, 2)) == (788, 1.24, -4.85)
            monthly = {n: combine(stats for _, stats in rows) for n, rows in months.items()}
            print('30-day intervals', len(monthly), 'largest |S/N|',
                  max((abs(v[3]), n) for n, v in monthly.items()))
            print('Radio date interval', monthly[60916])
            start = (datetime(2023, 1, 1) - DAY0).days
            end = (datetime(2027, 1, 1) - DAY0).days
            refs = {}
            for band, expected in [('c', 1.53), ('o', 2.81)]:
                target, baseline = [], []
                for (n, b, cut), stats in sums.items():
                    if cut == 'strict' and b == band and start <= n < end:
                        group = target if 60886 <= n < 60916 else baseline
                        group.append(stats)
                _, flux, err, _ = combine(target)
                _, ref, ref_err, _ = combine(baseline)
                refs[band] = ref
                sn = (flux - ref) / math.hypot(err, ref_err)
                print('60886', band, 'flux, error, baseline, error, residual S/N',
                      flux, err, ref, ref_err, sn)
                assert round(sn, 2) == expected
            # The logged mixed-band comparison holds both reference means fixed.
            residuals = []
            for rows in months.values():
                corrected = [(count, w, wf - w*refs[band]) for band, (count, w, wf) in rows]
                residuals.append(combine(corrected)[3])
            print('ATLAS fixed-baseline intervals, min and max S/N',
                  len(residuals), min(residuals), max(residuals))
            assert (len(residuals), round(min(residuals), 1), round(max(residuals), 1)) == (21, -2.0, 3.2)
    return min(times)


def field():
    def sex(s):
        a,b,c = map(float,s.split(':'))
        return a+b/60+c/3600
    t = INFO['TNS']
    print('TNS',t,separation(15*sex(t['RA']),sex(t['DEC'])))
    print('ADS saved counts', Counter(INFO['ADS'].values()))
    controls = INFO['positive_controls']
    print('Saved positive controls', controls)
    assert sorted(controls['ADS'].values()) == [14, 17, 30]
    assert controls['TNS']['http'] == 200 and controls['TNS']['n'] == 1
    checks = INFO['catalogue_checks']
    assert checks['check_finding']['centre_deg'] == INFO['pointing']
    assert checks['VizieR']['centre_deg'] == INFO['GLADE+']['coords']
    assert checks['VizieR']['GLADE+_matches'] == [INFO['GLADE+']['id']]
    for k in ['GLADE+', 'NED']:
        print(k, INFO[k], separation(*INFO[k]['coords']))
    assert INFO['GLADE+']['z'] == INFO['NED']['z']


def radio(refetch, first):
    images = json.loads((ROOT/'measurements.json').read_text())
    rows = table('vlass_epochs_both_tiles.csv')
    event, = table('vlass_diff_event.csv')
    print('Search position', event['ra'], event['dec'])
    stamp_log = INFO['historical_VLASS_stamp']
    print('Logged local comparisons', stamp_log)
    fits = []
    grids = {}
    for name, m in INFO['images'].items():
        data = images[name]
        if refetch:
            rebuilt = measure(download(name,m),m)
            for k,v in rebuilt.items():
                if isinstance(v,list):
                    assert len(v) == len(data[k])
                    assert all(math.isclose(a,b,abs_tol=1e-9) for a,b in zip(v,data[k]))
                else:
                    assert math.isclose(v,data[k],abs_tol=1e-9)
        peak, noise = data['peak'], 1.4826*data['mad']
        print(name[:26], data['MHz'], 'MHz, beam', data['beam'], 'max, rms, S/N, 3 rms',
              *(round(a,6) for a in [peak,noise,peak/noise,3*noise]))
        if 'first' not in m:
            continue
        r, = [r for r in rows if name.startswith(r['epoch']) and r['tile'] in name]
        for a,k in [(peak,'peak_3x3'),(noise,'rms_ann'),(peak/noise,'SN'),
                    (data['x'],'x'),(data['y'],'y')]:
            assert math.isclose(a,float(r[k]),abs_tol=1e-8)
        if 'controls' not in data:
            continue
        i = r['epoch'][5]
        grids[i] = data['controls']
        stamp = datetime.fromisoformat(r['date'])
        mjd = (stamp-DAY0).total_seconds()/86400
        print('Logged forced flux and S/N', event['f'+i], event['s'+i])
        f = data['cross']/data['norm']
        err = 1.4826*mad(data['controls'])
        fits.append((f,err))
        print(stamp, mjd, 'fit, noise, S/N, controls', f, err, f/err, len(data['controls']))
        if i == '4':
            other, = [s for s in rows if s['epoch']==r['epoch'] and s['tile']!=r['tile']]
            print('Overlap seconds', (datetime.fromisoformat(other['date'])-stamp).total_seconds(),
                  'edge pixels',other['edge_dist_px'],'since first ZTF',mjd-first,(mjd-first)/365.25)
            print('Gaussian',r['fit_peak'],r['fit_fwhm_x'],r['fit_fwhm_y'])
            # Logged offsets use -x and +y from the nearest pixel centre.
            dx, dy = float(r['fit_dx_arcsec']), float(r['fit_dy_arcsec'])
            x, y = data['x'], data['y']
            scale = stamp_log['pixel_arcsec']
            from_pixel = math.hypot(dx, dy)
            from_search = math.hypot(dx + (x-round(x))*scale, dy - (y-round(y))*scale)
            print('Centroid from rounded pixel and search point (arcsec)', from_pixel, from_search)
            assert (round(from_pixel, 3), round(from_search, 3)) == (0.597, 0.037)
            peak_2025 = peak
    assert len(fits) == 4 and fits[-1][0] > 5*fits[-1][1]
    change = fits[3][0]-fits[2][0]
    err = math.hypot(fits[3][1],fits[2][1])
    print('2025 minus 2023', change, err, change/err)
    # measure() enumerates the same (i, j) offsets in each primary tile.
    paired = [abs(b-a) for a, b in zip(grids['3'], grids['4'], strict=True)]
    reached = sum(delta >= abs(change) for delta in paired)
    print('Paired absolute changes at least as large as target, total, max (mJy/beam)',
          reached, len(paired), max(paired))
    assert (reached, len(paired)) == (0, 892)
    neighbours = table('vlass_neighbour_fluxes.csv')
    for tile in sorted({r['tile'] for r in neighbours}):
        fs = [[float(r[k]) for k in event['epochs'].split(',')]
              for r in neighbours if r['tile']==tile]
        print(tile,len(fs),'median final / typical',median(s[-1]/median(s) for s in fs))
    bright = max(table('vlass_bright_sources_30arcmin.csv'),key=lambda r:float(r['peak_mJy']))
    ratios = [100*v/float(bright['peak_mJy']) for v in (peak_2025, fits[-1][0])]
    print('Brightest listed', bright, 'pixel and fixed fit ratios (%)', ratios)
    assert [round(v, 2) for v in ratios] == [1.28, 1.39]


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--images', action='store_true', help='download and check radio byte ranges')
    parser.add_argument('--atlas', type=Path, help='check original ATLAS difference CSV')
    args = parser.parse_args()
    field()
    radio(args.images, optical(args.atlas))
