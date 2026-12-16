"""Optional upstream reconstruction. Run in a scratch directory. Python 3.10+."""
import csv
import hashlib
import json
import math
import statistics as st
import struct
import sys
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

# Fixed, rounded TESS-only ephemeris used for the ground-based check.
T0, P = 2461031.508429, 0.0750248466
FILES = {
    97: ('2025258001959', '0294', '2a71931673f3c3fcda62461996b8a188d8fcb9700d8f5033ac6681fbb7c96ef3'),
    105: ('2026164183000', '0307', 'edf1c3ac26e9e752ff1aeea10638903460723a083bc23dda6c5bb0a0378f124c'),
    106: ('2026192185000', '0308', '19db417d7295c614a974010437a194014e9b00a08d833013da6113a66e4ad49f'),
    107: ('2026221103959', '0309', '813a604244282623d43fcc034c4b85abdfc4e65c7ec371d245f712033d62965c'),
}


def save(name, data):
    Path(name).write_text(json.dumps(data, indent=1) + '\n')


def header(data, start):
    cards = {}
    for i in range(start, len(data), 80):
        line = data[i:i+80].decode('ascii')
        if line[:8].strip() == 'END':
            return cards, (i//2880+1)*2880
        if line[8] == '=':
            cards[line[:8].strip()] = line[10:].split('/')[0].strip(" '")
    raise ValueError('Missing header terminator')


def tess():
    results = {}
    for s, (start, run, sha) in FILES.items():
        name = f'tess{start}-s{s:04d}-0000000651059545-{run}-s_lc.fits'
        url = f'https://stpubdata.s3.amazonaws.com/tess/public/tid/s{s:04d}/0000/0006/5105/9545/{name}'
        with urllib.request.urlopen(url, timeout=90) as f:
            data = f.read()
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError(name)
        primary, offset = header(data, 0)
        h, start = header(data, offset)
        assert int(primary['TICID']) == 651059545 and int(primary['SECTOR']) == s
        assert int(h['NAXIS1']) == 100
        assert [h['TTYPE'+str(i)] for i in (1,4,8,10)] == ['TIME','SAP_FLUX','PDCSAP_FLUX','QUALITY']
        cycles = defaultdict(lambda: [[], [], []])
        kept = 0
        for i in range(int(h['NAXIS2'])):
            t, sap, pdc, quality = struct.unpack_from('>d8xf12xf4xi', data, start+i*100)
            if quality or not all(map(math.isfinite, (t, sap, pdc))):
                continue
            kept += 1
            phase = (t-(T0-2457000))/P
            k = round(phase)
            dt = (phase-k)*P*1440
            if abs(dt) < 1:
                cycles[k][0].append((sap,pdc))
            elif 5.5 < abs(dt) < 15:
                cycles[k][1 if dt < 0 else 2].append((sap,pdc))
        # Per-cycle differences avoid division by a noisy local PDCSAP baseline.
        # Pool sector fluxes before taking the ratio. Store sums per cycle parity.
        groups = []
        for parity in (0, 1):
            pairs = []
            for k, (inside, left, right) in cycles.items():
                if k%2 != parity or not inside or min(len(left),len(right)) < 3:
                    continue
                pairs.append([(st.mean(x[j] for x in inside),
                               st.mean(x[j] for x in left+right)) for j in (0,1)])
            groups.append(dict(n=len(pairs)))
            for j, label in enumerate(('sap','pdc')):
                a,b = zip(*(pair[j] for pair in pairs))
                groups[-1][label] = [sum(a), sum(b), sum(x*x for x in a),
                                     sum(x*x for x in b), sum(x*y for x,y in zip(a,b))]
        results[s] = dict(total=int(h['NAXIS2']), kept=kept, crowd=float(h['CROWDSAP']), groups=groups)
    save('tess_moments.json', results)


def template(dt):
    # 5 midpoints across a 30-second integration. Unit-depth trapezoid.
    return sum(min(1.,max(0.,(abs(dt+j/10)-1.65)/1.1)) for j in range(-2,3))/5


def atlas(path, folded=None):
    # Preserve column names (including chi/N) and row order. The service
    # returns whitespace-separated fields with an optional ### header prefix.
    lines = Path(path).read_text().lstrip().lstrip('#').lstrip().splitlines()
    if ',' not in lines[0]:
        lines = [','.join(line.split()) for line in lines if line.strip()]
    rows = list(csv.DictReader(lines))
    good = [r for r in rows if int(r['err']) == 0 and 0 < float(r['duJy']) < 200
            and float(r['mag5sig']) > 18 and float(r['chi/N']) < 1e4]
    if folded:
        old = list(csv.DictReader(Path(folded).read_text().splitlines()))
        assert len(old) == len(good)
        for a,b in zip(old,good):
            assert a['F'] == b['F'] and all(float(a[k]) == float(b[k]) for k in ('MJD','uJy','duJy'))
        phases = [float(r['phase']) for r in old]
    else:
        # Only needed to transform a fresh archive query. Not used by verify.py.
        from astropy import units as u
        from astropy.coordinates import SkyCoord, EarthLocation
        from astropy.time import Time
        from astropy.utils import iers
        iers.conf.auto_download = False
        # Assume MJD denotes the UTC midpoint of each exposure.
        t = Time([float(r['MJD']) for r in good], format='mjd', scale='utc',
                 location=EarthLocation.from_geocentric(0,0,0,unit=u.m))
        sky = SkyCoord(45.82375, -42.11639, unit='deg')
        bjd = (t.tdb+t.light_travel_time(sky,kind='barycentric')).jd
        phases = ((bjd-T0)/P+0.5)%1-0.5
    points = [(r['F'],float(r['MJD']),float(r['uJy']),float(r['duJy']),float(p)*P*1440)
              for r,p in zip(good,phases)]
    scale = {f:st.median(y for b,_,y,_,dt in points if b==f and abs(dt)>.08*P*1440) for f in 'co'}
    by_year = defaultdict(list)
    bins = defaultdict(list)
    for f,t,y,e,dt in points:
        year = 2016+int((t-57389)//365.25)
        by_year[year].append((t,dt,y/scale[f],math.hypot(e/scale[f],.05)))
        # Aggregate the folded profile and seasonal window statistics separately.
        region = 'core' if abs(dt)<1.65 else 'wing' if abs(dt)<2.75 else 'gap' if abs(dt)<=5.5 else 'out'
        bins[f,year,region].append((y,e))
        bins[f,0,math.floor(dt*2)].append((y,e))
    with open('atlas_moments.csv','w',newline='') as fp:
        w = csv.writer(fp,lineterminator='\n')
        w.writerow(['band','season','window_or_half_min_bin','n','sum_w','sum_wy','sum_wyy'])
        for key,vals in sorted(bins.items()):
            w.writerow([*key,len(vals),*(format(sum(y**i/e**2 for y,e in vals),'.13g') for i in range(3))])
    scans = {}
    for year,items in sorted(by_year.items()):
        near = [(dt,r,e) for t,dt,r,e in items if abs(dt)<15]
        if sum(abs(dt)<2.75 for dt,r,e in near)<3:
            continue
        cycle = round((st.median(t for t,*_ in items)+2400000.5-T0)/P)
        curve = [round(sum(((r-template(dt-i/100))/e)**2 for dt,r,e in near),7)
                 for i in range(-400,401)]
        scans[year] = dict(cycle=cycle,n=len(near),chi2=curve)
    save('atlas_scans.json',dict(input_counts=Counter(r['F'] for r in rows),scans=scans))


if __name__ == '__main__':
    if sys.argv[1:] == ['tess']:
        tess()
    elif len(sys.argv) in (3,4) and sys.argv[1] == 'atlas':
        atlas(*sys.argv[2:])
    else:
        sys.exit('Specify tess or atlas input.csv [archived_fold.csv]')
