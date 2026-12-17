"""Recompute the fixed-position radio photometry, associations and search cones.
Python 3.10+. Default offline, --fetch or --archive-dir to remeasure images. All angles below are in
degrees on the sky or arcseconds in the image plane. Fluxes are in mJy/beam.
"""
import argparse
import csv
import urllib.request
import hashlib
import json
import math
import struct
from datetime import datetime, timedelta
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
MJD0 = datetime(1858, 11, 17)
data = json.loads((ROOT / 'measurements.json').read_text())
info = data['position_and_stamps']
ra, dec = (round(info[k], 6) for k in ('ra', 'dec'))
times = {r['survey']: r for r in data['timeline']}
if not __debug__:
    raise RuntimeError('Run without -O')
assert len(times) == 8
plot = {}
table = []


def one(rows):
    row, = rows
    return row


def sep(a, d, ra=ra, dec=dec):
    x, y, z = map(math.radians, (float(a)-ra, float(d), dec))
    h = math.sin((y-z)/2)**2 + math.cos(y)*math.cos(z)*math.sin(x/2)**2
    return 7200*math.degrees(math.asin(math.sqrt(h)))


def offset(row):
    return sep(row['ra'], row['dec'])


def noise(samples):
    m = median(samples)
    return 1.4826*median(abs(t-m) for t in samples)


def measurement(name, mjd, freq, major, minor, value, error):
    row = times[name]
    assert abs(mjd-float(row['mjd'])) < 1e-8
    date = MJD0 + timedelta(days=mjd)
    assert abs((date-datetime.fromisoformat(row['utc'])).total_seconds()) < .001
    assert freq == float(row['MHz'])
    assert [major, minor] == list(map(float, row['beam'].split(' × ')))
    assert abs(value-float(row['peak'])) < 1e-10
    assert abs(error-float(row['error'])) < 1e-10
    print(name, date.isoformat(), freq, 'MHz', major, minor,
          f'{value:.7f} ± {error:.7f}  ratio {value/error:.3f}')
    if value/error >= 5:
        label = name.replace('VLASS', 'VLASS ')
        off = f"{offset(data['components'][name[5:]]):.2f}" if name.startswith('RACS-') else 'fixed'
        table.append(f"| {date.date()} | {label} | {freq:g} | {value:.3f} ± {error:.3f} | {row['beam']} | {off} |")
        series = (f'ASKAP {name} {freq:g} MHz · peak' if name.startswith('RACS-')
                  else f'VLASS {freq:g} MHz · fixed position')
        plot.setdefault(series, []).append(f'[{mjd:.5f}, {value:.3f}, {error:.3f}]')


def fit_core(image, cx, cy):
    """Free elliptical Gaussian plus constant. Profile amplitude and background
    analytically and minimize unweighted SSE by halving coordinate steps.
    This is a shape diagnostic only, with no independent-pixel inference.
    """
    pixels = [(x-cx, y-cy, image[y][x]) for y in range(27, 38) for x in range(27, 38)]
    mean = sum(z for _, _, z in pixels)/len(pixels)

    def loss(p):
        dx, dy, a, b, angle = p
        if max(abs(dx), abs(dy)) > 2 or min(a, b) < 1 or max(a, b) > 9:
            return math.inf
        c, s = math.cos(angle), math.sin(angle)
        t = -4*math.log(2)
        g = [math.exp(t*((((x-dx)*c+(y-dy)*s)/a)**2 +
                         (((y-dy)*c-(x-dx)*s)/b)**2)) for x, y, _ in pixels]
        avg = sum(g)/len(g)
        cov = sum((z-mean)*v for (_, _, z), v in zip(pixels, g))
        return -max(0, cov)**2/sum((v-avg)**2 for v in g)

    p = [0., 0., 2.5, 2.5, 0.]
    for level in range(15):
        step = .5 / 2**level
        for _ in range(100):
            old = p[:]
            for i in range(5):
                p = min((p[:i]+[p[i]+u]+p[i+1:] for u in (0, step, -step)), key=loss)
            if p == old:
                break
    return math.hypot(*p[:2]), max(p[2:4]), min(p[2:4])


def read_fits(url, directory, name, digest, sky=False):
    if directory is None:
        print('Fetching', name, flush=True)
        with urllib.request.urlopen(url, timeout=180) as response:
            buf = response.read()
    else:
        buf = (directory/name).read_bytes()
    header = {}
    for i in range(0, len(buf), 80):
        card = buf[i:i+80].decode('ascii')
        key = card[:8].strip()
        if key == 'END':
            break
        if sky and card.startswith('COMMENT Copyright:') and 'notice' not in header:
            header['notice'] = card.rstrip()
        if card[8:10] == '= ':
            field = card[10:].strip()
            if field.startswith("'"):
                header[key] = field.split("'")[1].strip()
            else:
                header[key] = field.split('/')[0].strip()
    else:
        raise ValueError('Missing END')
    start = (i//2880+1)*2880
    assert int(header['BITPIX']) == -32 and header['BUNIT'].upper() == 'JY/BEAM'
    assert float(header.get('BSCALE', 1)) == 1 and float(header.get('BZERO', 0)) == 0
    width, height = (int(header[k]) for k in ('NAXIS1','NAXIS2'))
    array = memoryview(buf)[start:start+4*width*height]
    # SkyView writes a fresh generation time into the header of each response.
    assert hashlib.sha256(array if sky else buf).hexdigest() == digest, name
    return header, array


def sky_noise(url, directory, name, record):
    h, pixels = read_fits(url, directory, name+'.fits', record['array_sha256'], sky=True)
    assert h['notice'].startswith(record['header_notice'])
    for axis in '12':
        assert int(h['NAXIS'+axis]) == 101 and float(h['CRPIX'+axis]) == 51
    values = struct.unpack('>10201f', pixels)
    assert values[5100]*1000 == record['center_mJy_beam']
    return [v*1000 for j, v in enumerate(values) if math.isfinite(v)
            and 144 <= (j%101-50)**2 + (j//101-50)**2 <= 2304]


def native_image(record, directory, info, date, beam):
    h, pixels = read_fits(record['url'], directory, record['uri'].split('/')[-1], record['sha256'])
    assert h['DATE-OBS'] == date
    assert tuple(round(float(h[k])*3600, 3) for k in ('BMAJ','BMIN')) == beam
    assert h['CTYPE4'] == 'STOKES' and float(h['CRVAL4']) == 1
    assert (h['CTYPE1'], h['CTYPE2']) == ('RA---SIN', 'DEC--SIN')
    assert all(float(h[f'PC{i}_{j}']) == (i == j) for i in (1, 2) for j in (1, 2))
    # Unrotated orthographic projection. FITS CRPIX is one-based.
    a, d, a0, d0 = map(math.radians, (info['ra'], info['dec'], float(h['CRVAL1']), float(h['CRVAL2'])))
    u = math.cos(d)*math.sin(a-a0)
    v = math.sin(d)*math.cos(d0) - math.cos(d)*math.sin(d0)*math.cos(a-a0)
    xy = [float(h['CRPIX'+k])-1 + math.degrees(t)/float(h['CDELT'+k])
          for k, t in zip('12', (u, v))]
    delta = math.dist(xy, (info['x'], info['y']))
    print('  zero-based sky projection', xy, 'shift in pixels', delta)
    assert delta < (.000001 if record['productID'].startswith('VLASS1.') else .13)
    assert [round(v) for v in xy] == [round(info['x']),round(info['y'])]
    assert float(h['CRVAL3']) == info['nominal_MHz']*1e6
    x, y = round(info['x']), round(info['y'])
    width = int(h['NAXIS1'])
    # Reproduce the original float32 multiply before rounding to binary16.
    def convert(z):
        scaled, = struct.unpack('f', struct.pack('f', 1000*z))
        return struct.unpack('e', struct.pack('e', scaled))[0]
    return [[convert(z) for z in struct.unpack_from('>65f', pixels, 4*(j*width+x-32))]
            for j in range(y-32, y+33)]


def off_source(images, samples, cx, cy):
    """Reuse the target fractional offsets and the same noise for every shift."""
    h = info['stamp_h']
    # The upper neighbour of each lower-left pixel must fit in the crop.
    assert int(cx) == int(cy) == h
    shifts = [(x, y) for x in range(-h, h) for y in range(-h, h) if x*x+y*y > 12**2]
    assert len(shifts) == 3655

    def shifted(epoch, x, y):
        return sum(images[epoch][j+y][k+x]*(1-abs(k-cx))*(1-abs(j-cy))
                   for j in (h, h+1) for k in (h, h+1))

    for label, i, j, expected in [('rise', 2, 3, 3.10), ('decline', 3, 4, 3.69)]:
        rec = data['off_source_extrema'][label]
        xy = tuple(rec['shift_xy_pixels'])
        a, b = rec['samples_mJy_beam']
        sigma = math.hypot(samples[i][1], samples[j][1])
        peak = abs(b-a)/sigma
        assert xy in shifts and round(peak, 2) == expected < 5
        if archive:
            scores = {p: abs(shifted(j, *p)-shifted(i, *p))/sigma for p in shifts}
            assert max(scores, key=scores.get) == xy
            assert all(abs(shifted(k, *xy)-z) < 1e-12 for k, z in ((i, a), (j, b)))
            assert sum(z >= 5 for z in scores.values()) == 0
        print('Off-source', label, len(shifts), 'shifts, maximum |σ|', round(peak, 6), 'at', xy)


def vlass():
    h = info['stamp_h']
    assert h == 32 and info['native_arcsec'] == 1
    cx, cy = (h+info[k]-round(info[k]) for k in ('x', 'y'))
    print('ICRS', ra, dec, info['tile'], 'stamp x,y', cx, cy)
    binary = bytearray()
    samples = {}
    images = {}
    for i, meta in enumerate(info['epoch_meta'].split(';'), 1):
        name, fields = meta.split(':', 1)
        a, b, pa, date = fields.split(',')
        maj, minor = float(a), float(b)
        mjd = (datetime.fromisoformat(date)-MJD0).total_seconds()/86400
        obs = name+'.'+info['tile']
        assert obs == times[name]['product']
        rec = info['images'][name]
        pid = obs + '.quicklook'
        assert rec['productID'] == pid
        assert rec['uri'] == ('nrao:VLASS/'+name+'.ql.'+info['tile']+
                              '.10.2048.v1.I.iter1.image.pbcor.tt0.subim.fits')
        assert rec['url'] == 'https://ws-uv.canfar.net/minoc/files/'+rec['uri']
        chosen = one(r for r in data['cadc'] if r['obs_id'] == obs and
                     r['obs_publisher_did'] == 'ivo://cadc.nrc.ca/VLASS?'+obs+'/'+pid)
        assert float(chosen['s_resolution']) == rec['resolution_arcsec']
        diff = abs(mjd-float(chosen['t_min']))*86400
        assert diff < 5
        strips = rec['x_interpolants']
        value = sum(z*(1-abs(j-cy)) for j,z in enumerate(strips,32))
        rms = 1.4826*rec['mad']
        ring = rec['ring_max']
        if archive:
            image = native_image(rec, directory, info, date, (maj, minor))
            images[i] = image
            for line in image:
                binary.extend(struct.pack('<65e', *line))
            assert strips == [sum(line[k]*(1-abs(k-cx)) for k in (32,33))
                              for line in image[32:34]]
            field = [(math.hypot(x-cx,y-cy), z) for y, line in enumerate(image)
                     for x, z in enumerate(line)]
            assert rms == noise([z for r, z in field if r > 12])
            assert ring == max(z for r, z in field if 4 < r <= 12)

        measurement(name, mjd, info['nominal_MHz'], maj, minor, value, rms)
        samples[i] = (value, rms, maj*minor, mjd)
        print(f'  5 rms {5*rms:.6f}, ring max/rms {ring/rms:.4f}, CADC Δs {diff:.3f}')
        assert (value >= 5*rms) == (i >= 2) and ring < 4*rms
        if i >= 2:
            off, major_fit, minor_fit = rec['fit']
            if archive:
                fitted = fit_core(image, cx, cy)
                assert all(abs(a-b) < .0001 for a,b in zip(fitted, rec['fit']))
            print(f'  fit offset {off:.5f}, FWHM {major_fit:.5f} × {minor_fit:.5f}')
            assert off < .5 and max(abs(major_fit/maj-1), abs(minor_fit/minor-1)) < .22
    if archive:
        assert hashlib.sha256(binary).hexdigest() == info['binary16_sha256']
    off_source(images, samples, cx, cy)
    for i, j in ((1,3), (1,4), (2,3), (3,4)):
        a, e, _, u = samples[i]
        b, f, _, v = samples[j]
        local = math.hypot(e, f)
        scale = math.hypot(local, .10*a, .10*b)
        print(f'E{j} − E{i} over {v-u:.3f} d = {b-a:.6f} ± {local:.6f}, '
              f'local {(b-a)/local:.6f}, with 10% {(b-a)/scale:.6f}')
        if i >= 2:
            sigma = b/a*math.hypot(f/b, e/a)
            print(f'  ratio {b/a:.5f} ± {sigma:.5f}, change {100*(b/a-1):.3f} ± {100*sigma:.3f}%')
    return samples


def askap(v):
    products = data['products']
    low = data['low1']
    assert all(15 < offset(r) < 600 for r in low)
    sb = one({r['sbid'] for r in low})
    field = one({r['tile_id'] for r in low})
    mosaic = one(r for r in products if r['filename']=='RACS-DR1_'+field[5:]+'.fits')
    assert not mosaic['t_min'] and round(float(mosaic['s_resolution'])) == 25
    proxy = one(r for r in products if r['obs_id']=='ASKAP-'+sb and field in r['filename'])
    rms = median(float(r['noise']) for r in low)
    time = float(proxy['t_min'])
    assert abs(5*rms-float(times['RACS-low1']['limit5'])) < 1e-9
    assert time == float(times['RACS-low1']['mjd']) < v[2][3]
    dates = sorted((MJD0+timedelta(days=float(r['t_min']))).date().isoformat()
                   for r in products if 'cres.fcor.components' in r['filename'])
    assert (dates[0],dates[-1]) == ('2019-04-22','2020-05-01')
    later = [r for r in products if r['t_min'] and
             (MJD0+timedelta(days=float(r['t_min']))).year == 2024]
    assert all(r['filename'].endswith('.components.xml') for r in later)
    assert sorted(r['obs_id'] for r in later) == ['ASKAP-'+k for k in ('56535','57085','68903','69434')]
    assert [r['obs_id'] for r in later if r['quality_level']=='UNCERTAIN'] == ['ASKAP-56535']
    assert {r['obs_id'] for r in later if not r['em_min']} == {'ASKAP-68903','ASKAP-69434'}
    print('2024 metadata only', [r['obs_id'] for r in later])
    print('low1 field', field, sb, MJD0+timedelta(days=time), dates, len(low),
          'noise', rms, '5×', 5*rms, 'MHz', data['MHz']['low1'])
    for key, src in data['components'].items():
        name = 'RACS-'+key
        prefix = {'mid':'MID1','high':'HIGH1','low2':'LOW2'}[key]
        file = 'RACS-'+prefix+'_'+src['field_id'][5:]+'.fits'
        prod = one(r for r in products if r['filename']==file)
        assert prod['quality_level']=='GOOD' and times[name]['product']==file
        freq = data['MHz'][key]
        assert abs(299.792458/float(prod['em_min'])-freq) < 1
        mjd = float(prod['t_min'])
        a, b, flux, err = (float(src[k]) for k in ('psf_maj','psf_min','peak_flux','e_peak_flux'))
        assert abs(a-float(prod['s_resolution'])) < .01
        measurement(name, mjd, freq, a, round(b, 1), flux, err)
        dist = offset(src)
        assert abs(dist-float(times[name]['separation'])) < .001
        assert dist < 1.31 and flux/err > 5 and flux/float(src['noise']) > 5
        print(' ', src['source_id'], prod['obs_publisher_did'], 'separation raw/corrected',
              round(dist,5), round(sep(src['ra'],src['dec_corr']),5),
              'area/E3', round(a*b/v[3][2],3), 'deconvolved major', src['dc_maj_axis'],
              'flag', src['flag'], 'days after E2/before E3', mjd-v[2][3], v[3][3]-mjd)
        assert v[2][3] < mjd < v[3][3]
        if key == 'high':
            definition = one(r for r in data['catalogue_definitions'] if 'high' in r['table_name'])
            assert src['flag']=='0' and '0 == unresolved' in definition['description']
        if key == 'low2':
            assert flux < 5*rms
        else:
            block = one(r for r in products if r['obs_id'].startswith('ASKAP-')
                        and src['field_id'] in r['filename'] and abs(float(r['t_min'])-mjd)*86400 < 1)
            assert block['obs_id']=='ASKAP-'+times[name]['sbid']
            print(' ', block['obs_id'])


def context():
    for control in data['control_J140953']:
        dt = MJD0 + timedelta(days=float(control['mjd']))
        assert abs((dt-datetime.fromisoformat(control['utc'])).total_seconds()) < .001
        if control['peak']:
            assert float(control['peak'])/float(control['error']) > 5
        print('J140953',dt.date(),control['survey'],control['peak'],control['error'])
    for row in sorted(data['sdss'], key=offset):
        print('SDSS', row['ra'], row['dec'], f'{offset(row):.5f} arcsec',
              'photo-z', row['photoz'], row['zErr'], 'spec-z', row['specz'] or 'absent')
    print('GLADE+', data['glade'], 'NED', data['ned']['prefname'], offset(data['ned']))
    assert len(data['references']) == int(data['ned']['n_crosref'])
    print('NED references', data['references'])
    mid = data['components']['mid']
    for g, expected in zip(sorted(data['sdss'], key=offset)[:2], [(1.27,1.15),(.88,.67)]):
        distances = tuple(round(sep(mid['ra'],mid[k],float(g['ra']),float(g['dec'])),2)
                          for k in ('dec','dec_corr'))
        print('RACS-mid to SDSS raw/corrected', distances)
        assert distances == expected
    logs = json.loads((ROOT/'searches.json').read_text())
    for survey, rec in data['limits'].items():
        rms = 1.4826*rec['mad']
        if archive:
            ann = sky_noise(logs['archive_queries'][survey+'_sky'], directory, survey, rec)
            assert len(ann) == rec['n'] and noise(ann) == rms
        value = rec['center_mJy_beam']
        nearest = min(map(offset, rec['catalogue']))
        print(survey, rec['nominal_GHz'], 'GHz', 'nearest', nearest, 'pixel', value, 'rms', rms, '5 rms', 5*rms)
        assert abs(value) < 5*rms and nearest > 10
    samples = json.loads((ROOT/'literature.json').read_text())
    assert {k for k,v in samples.items() if v['excluded']} == {'2203.01461','2506.12729'}
    assert sum(v['count'] for v in samples.values() if v['excluded']) == 18
    nearest = min(sep(*v['nearest_pair']) for v in samples.values() if v['nearest_pair'])
    print('arXiv IDs', len({key.split('__')[0] for key in samples}), 'nearest', nearest)
    with (ROOT/'gordon.csv').open() as f:
        rows = list(csv.DictReader(f))
    distance = min(map(offset, rows))
    assert len(rows) == 4124 and round(distance, 2) == 5286.37
    print('Gordon et al.', len(rows), 'nearest', distance)
    assert round(nearest, 2) == 9804.43 and min(nearest, distance) > 60
    for row in logs['NED_15arcsec']:
        print(row['prefname'], f'{offset(row):.3f} arcsec')
    for key in ('Gaia_DR3', 'ALeRCE'):
        for row in logs[key]:
            print(key, row, f'{offset(row):.3f} arcsec')
            assert offset(row) > 10
    for commit, counts in logs['Skydex']['main'].items():
        print('Recorded scan', commit, counts)
        assert counts[-3:] == [0, 0, 0]
    for key in ('TNS','SIMBAD_CfA','ADS','Zenodo'):
        print(key, logs[key])


def check_entry(text):
    """Check the finding's fixed Markdown and front matter layout without a YAML dependency."""
    _, front, body = text.split('---\n', 2)
    assert f'  ra_deg: {ra}\n  dec_deg: {dec}\n' in front
    measured = body.split('## Measured\n')[1].split('## Inferred\n')[0]
    header = '| Date | Survey | MHz | mJy/beam | Beam FWHM (″) | Offset (″) |'
    expected = [header, '|---|---|---:|---:|---:|---:|', *sorted(table)]
    assert len(table) == 6
    assert [s.strip() for s in body.splitlines() if '|' in s] == expected, 'measurement rows'
    assert '\n\n' + '\n'.join(expected) + '\n\n' in measured, 'measurement table'

    series = front.split('    series:\n')[1].split('\nreproduce:')[0]
    actual = {}
    for block in series.split('      - label: ')[1:]:
        label, points = block.split('        points:\n')
        name = json.loads(label.splitlines()[0])
        assert name not in actual, name
        actual[name] = [s.strip().removeprefix('- ') for s in points.splitlines()]
    assert actual == plot, (actual, plot)

    # The timeline peaks, dates and frequencies were checked in measurement().
    v = [times[f'VLASS{i}.1'] for i in (2, 3, 4)]
    a, b, c = (f"{float(r['peak']):.3f}" for r in v)
    dates = [datetime.fromisoformat(r['utc']) for r in v]
    t0, t1, t2 = (d.year for d in dates)
    ghz = f"{info['nominal_MHz']/1000:g} GHz"
    bands = [times['RACS-'+k] for k in data['components']]
    assert len(bands) == 3
    years = [int(r['utc'][:4]) for r in bands]
    radius = math.ceil(100*max(map(offset, data['components'].values())))/100
    near = f'within {radius:.2f}″'
    claim = ' '.join(front.split('claim: >-\n')[1].split('\nclaim_type:')[0].split())
    assert claim == (f'VLASS recorded a candidate nuclear radio flare at {ghz}, with brightness rising from '
                     f'{a} to {b} mJy/beam between {t0} and {t1} and falling to {c} mJy/beam in {t2}, '
                     f'and ASKAP RACS independently detected emission in three bands {near} of the '
                     f'VLASS position in {min(years)}–{max(years)}.'), 'claim'
    assert (f'short_description: "VLASS tracked a candidate {ghz} flare. ASKAP RACS '
            f'detected emission in three bands {near} of the VLASS position."') in front.splitlines(), 'description'
    assert (f'  export_pill: "VLASS measured a rise and fall in brightness at {ghz}, and ASKAP RACS '
            f'detected emission {near} of the VLASS position."') in front.splitlines(), 'export'
    host = min(data['sdss'], key=offset)
    month_names = 'January February March April May June July August September October November December'.split()
    months = [f'{month_names[d.month-1]} {d.year}' for d in dates]
    summary = front.split('summary_rows:\n')[1].split('\nviewer_data:')[0]
    assert summary.splitlines() == [
        f'  - label: "VLASS at {ghz}"',
        f'    value: "{a} → {b} → {c} mJy/beam"',
        f'    dim: "{months[0]}, {months[1]} and {months[2]}"',
        '  - label: "ASKAP RACS"',
        f'    value: "Three detections {near}"',
        f'    dim: "Mid, high and low2 catalogue peaks between the {t0} and {t1} VLASS visits"',
        '  - label: "Candidate host"',
        '    value: "SDSS J160907.57+232309.1"',
        f'    dim: "{offset(host):.2f}″ from the radio position, photometric redshift '
        f'{float(host["photoz"]):.3f} ± {float(host["zErr"]):.3f}"',
    ], 'summary rows'
    for row in data['control_J140953']:
        assert row['utc'][:10] in body
        if row['peak']:
            assert f"{float(row['peak']):.3f} ± {float(row['error']):.3f}" in body


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--archive-dir', type=Path, help='directory of four original tiles and FIRST.fits, NVSS.fits')
    mode.add_argument('--fetch', action='store_true', help='retrieve all six images in memory')
    args = parser.parse_args()
    directory = args.archive_dir
    archive = args.fetch or directory is not None
    print('Full image verification' if archive else 'Offline arithmetic on derived image summaries')
    askap(vlass())
    context()
    entry = ROOT.parents[1]/(ROOT.name+'.md')
    check_entry(entry.read_text())
    print('Viewer detections', plot)
    print('PASS')
