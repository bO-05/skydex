"""Offline reanalysis for LSPM J2310+2652. Python standard library only."""
import csv
from collections import Counter, defaultdict, namedtuple
from datetime import date, timedelta
from hashlib import sha256
import json
from math import atan2, cos, floor, hypot, radians, sin, sqrt, tau
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent
HASHES = {
    'ztf.csv': '27292b8354c2c83915ffbe69a92576734eb9b5136a4b91f4240776e5c071957f',
    's56.csv': '7a12f0d0d974ee233568b82b519870d211a1f42c4126886609ddf25f3170962c',
    's83.csv': 'c8ecd33c0d9bc26c0bedc27dc130da574383db717cb0ea1decca70fd4ede6af9',
    'field.json': '9b8a99bde17631d643d2f6e3c8a751b37122029f43c3732d38de39d6e4dd0d2c',
}
ORIGIN = date(1858, 11, 17)
J2016 = 57388.5
SEED_F = 1440 / 8.64717  # historical ZTF trial, distinct from the TESS peak
GRID = [SEED_F + j * 0.000025 for j in range(-400, 401)]
Point = namedtuple('Point', 't y w group block band sep')


def field_check(d):
    star, *others = d['gaia']
    ident, ra, dec, pmx, pmy = star
    print('Gaia DR3', star)
    assert ident == d['variability']['source_id']
    print('Catalogue flags', d['variability'])
    h = d['historical']
    assert SEED_F == 1440/h['ZTF_trial_min']
    print('Recorded TESS sector, period (min), low peak (/day)',
          h['TESS_sector'], 1440/h['TESS_peak_per_day'], h['TESS_low_per_day'])
    ratio = h['TESS_peak_per_day']/h['TESS_low_per_day']
    multiple = round(ratio)
    print('Recorded fast-cadence S/N', h['TESS_extra_terms_snr'])
    assert max(h['TESS_extra_terms_snr'].values()) < 2
    print('Peak ratio', ratio, 'rounded', multiple, 'leak', h['TESS_leak'])
    assert multiple == 362 and not (2 <= multiple <= 15) and h['TESS_leak'] is False
    scale = 3600*cos(radians(dec))
    print('J2016 nearest listed neighbour, arcsec',
          min((hypot((a-ra)*scale,(b-dec)*3600), i) for i,a,b,*_ in others))
    a = d['master']
    mjd = (date.fromisoformat(a['ut_date'])-ORIGIN).days + a['fraction']
    years = (mjd-J2016)/365.25
    def decimal(h,m,s):
        return h+m/60+s/3600
    dx = (15*decimal(*a['ra_hms'])-ra)*scale - years*pmx/1000
    dy = (decimal(*a['dec_dms'])-dec)*3600 - years*pmy/1000
    print('MASTER', mjd, a['unfiltered'], 'offset arcsec', hypot(dx,dy))
    for t,y,e,separate in d['crts']:
        print('CRTS days later, mag, error, galaxy separate',t-mjd,y+17,e,separate)


def load_ztf(star):
    rows = []
    flags = Counter()
    # Transform the rounded MASTER query centre onto the same tangent plane.
    east = (347.682583-star[1])*3600*cos(radians(star[2]))
    north = (26.872278-star[2])*3600
    distances = []
    with (ROOT/'ztf.csv').open() as stream:
        for r in csv.DictReader(stream):
            flags[int(r['flags'])] += 1
            if int(r['flags']):
                continue
            mjd = float(r['mjd'])
            distances.append(hypot(float(r['east_as'])-east, float(r['north_as'])-north))
            years = (mjd-J2016)/365.25
            sep = hypot(float(r['east_as'])-star[3]*years/1000,
                        float(r['north_as'])-star[4]*years/1000)
            key = (r['oid'],floor((mjd-58150)/365.25))
            rows.append(Point(float(r['hjd_minus_2459000_5']),float(r['mmag_minus_17']),
                              float(r['err_mmag'])**-2,key,floor(mjd),r['band'],sep))
    print('ZTF flags',flags,'total',sum(flags.values()),'rejected',sum(flags.values())-len(rows))
    print('object IDs',Counter(r.group[0] for r in rows))
    print('outside 2.9 arcsec, maximum',sum(x>2.9 for x in distances),max(distances))
    print('dates',*(ORIGIN+timedelta(days=fn(p.block for p in rows)) for fn in (min,max)))
    return sorted(rows)


def load_tess(sector, info):
    rows = []
    cuts = Counter()
    with (ROOT/f's{sector}.csv').open() as stream:
        for t,y in list(csv.reader(stream))[1:]:
            if not t:
                cuts[y] += 1
                continue
            t = int(t)*1e-8
            block = floor(2*t)
            rows.append(Point(t,int(y)/1e4,1.,block,block,sector,None))
    print('TESS',sector,info,'total',len(rows)+sum(cuts.values()),'excluded',cuts)
    print('BTJD range',rows[0].t,rows[-1].t,'first day',ORIGIN+timedelta(days=floor(rows[0].t+56999.5)))
    return rows


class Fit:
    """Weighted regression after projecting out all group intercepts."""
    def __init__(self, rows):
        self.rows = rows
        self.t = [r.t for r in rows]
        self.w = [r.w for r in rows]
        self.groups = defaultdict(list)
        blocks = {}
        self.b = [blocks.setdefault(r.block,len(blocks)) for r in rows]
        self.n = len(blocks)
        for i,r in enumerate(rows):
            self.groups[r.group].append(i)
        self.index = [(ii,sum(self.w[i] for i in ii)) for ii in self.groups.values()]
        self.y = self.center([r.y for r in rows])
        self.wy = [w*y for w,y in zip(self.w,self.y)]

    def center(self, v):
        for ii,sw in self.index:
            avg = sum(v[i]*self.w[i] for i in ii)/sw
            for i in ii:
                v[i] -= avg
        return v

    def solve(self, f, mode='score'):
        k = tau*f
        x = self.center([cos(k*t) for t in self.t])
        z = self.center([sin(k*t) for t in self.t])
        xx = xz = zz = xy = zy = 0.
        for c,s,w,wy in zip(x,z,self.w,self.wy):
            xx += w*c*c
            xz += w*c*s
            zz += w*s*s
            xy += c*wy
            zy += s*wy
        det = xx*zz-xz*xz
        a, b = (zz*xy-xz*zy)/det, (xx*zy-xz*xy)/det
        score = a*xy+b*zy
        if mode == 'score':
            return score
        if mode == 'null':
            # Cholesky whitening makes the improvement the squared modulus
            # of the summed projections. Sign flips preserve within-night ties.
            v = [0j]*self.n
            l, m = sqrt(xx),sqrt(det/xx)
            for j,c,s,wy in zip(self.b,x,z,self.wy):
                v[j] += complex(c/l,(s-c*xz/xx)/m)*wy
            assert abs(abs(sum(v))**2-score)<1e-6
            return v
        # Cluster sandwich projected along the amplitude gradient, at fixed f.
        amp = hypot(a,b)
        u,v = (zz*a-xz*b)/(det*amp),(xx*b-xz*a)/(det*amp)
        infl = [0.]*self.n
        for j,c,s,w,y in zip(self.b,x,z,self.w,self.y):
            infl[j] += (u*c+v*s)*w*(y-a*c-b*s)
        se = sqrt(sum(q*q for q in infl))
        print(f'n={len(x)} blocks={self.n} groups={len(self.index)} f={f:.10f} '
              f'P={1440/f:.9f} improvement={score:.5f} amp={amp:.5f} '
              f'se={se:.5f} ratio={amp/se:.3f} phase={atan2(b,a)/tau%1:.6f}')
        return amp,se

    def waveform(self, f):
        """Refit f plus each extra sine/cosine pair after removing the offsets."""
        def dot(x,y):
            return sum(w*a*b for w,a,b in zip(self.w,x,y))

        def project(x,z,y):
            xx,xz,zz = dot(x,x),dot(x,z),dot(z,z)
            xy,zy = dot(x,y),dot(z,y)
            det = xx*zz-xz*xz
            return (zz*xy-xz*zy)/det,(xx*zy-xz*xy)/det

        def residual(x,z,y,a,b):
            return [v-a*c-b*s for v,c,s in zip(y,x,z)]

        def pair(freq):
            return [self.center([fn(tau*freq*t) for t in self.t]) for fn in (cos,sin)]

        x,z = pair(f)
        a,b = project(x,z,self.y)
        e = residual(x,z,self.y,a,b)
        chi = dot(e,e)
        print('one sine chi-square, residual df',chi,len(e)-len(self.index)-2)
        for mult in (.5,1.5,2):
            # Project extra columns off f to isolate their added improvement.
            u,v = pair(mult*f)
            p,q = project(x,z,u)
            r,s = project(x,z,v)
            u,v = residual(x,z,u,p,q),residual(x,z,v,r,s)
            c,d = project(u,v,e)
            err = residual(u,v,e,c,d)
            amp = hypot(c,d)
            print('multiple',mult,'added chi-square',chi-dot(err,err),'amplitude',amp)
            if mult == 2:
                # Cluster the amplitude influence by night after both projections.
                uu,uv,vv = dot(u,u),dot(u,v),dot(v,v)
                denom = (uu*vv-uv*uv)*amp
                infl = [0.]*self.n
                for j,l,m,w,h in zip(self.b,u,v,self.w,err):
                    infl[j] += w*h*((vv*c-uv*d)*l+(uu*d-uv*c)*m)/denom
                # Recover the adjusted fundamental. Maximum magnitude is minimum light.
                def magnitude(i):
                    t = tau*i/100000
                    return ((a-p*c-r*d)*cos(t)+(b-q*c-s*d)*sin(t)
                            + c*cos(2*t)+d*sin(2*t))
                phase = max(range(100000),key=magnitude)/100000
                print('2f clustered SE',sqrt(sum(k*k for k in infl)),'joint minimum',phase)

    def peak(self, grid):
        values = [self.solve(f) for f in grid]
        i = values.index(max(values))
        if i in (0,len(grid)-1):
            raise ValueError('Grid edge')
        left,right = grid[i-1],grid[i+1]
        for _ in range(26):
            x,y = (2*left+right)/3,(left+2*right)/3
            if self.solve(x)>self.solve(y):
                right = y
            else:
                left = x
        return (left+right)/2,grid[i],values[i]

    def local_limits(self, f):
        """Profile the common-sinusoid peak under the quoted variance model."""
        target = self.solve(f)-1
        for direction in (-1,1):
            low,high = 0.,0.0001
            assert self.solve(f+direction*high)<target
            for _ in range(24):
                mid = (low+high)/2
                if self.solve(f+direction*mid)>target:
                    low = mid
                else:
                    high = mid
            print('unit drop', f+direction*mid,1440/(f+direction*mid))

    def plot(self, f):
        # Positive means brighter. Tabulate weighted mean residual by phase.
        bins = [[] for _ in range(16)]
        for t,y,w in zip(self.t,self.y,self.w):
            bins[int(16*(t*f%1))].append((-y,w))
        points = [[(i+.5)/16,round(sum(y*w for y,w in v)/sum(w for _,w in v),2)]
                  for i,v in enumerate(bins)]
        print('points:',json.dumps(points))
        return points


def tess_peak_error(fit, peak):
    """Local frequency jackknife, omitting one populated BTJD half-day at a time."""
    grid = [peak+i*.002 for i in range(-5,6)]
    peaks = []
    # A free phase allows shifting the time origin for numerical precision.
    rows = [r._replace(t=r.t-fit.t[0]) for r in fit.rows]
    for block in fit.groups:
        subset = Fit([r for r in rows if r.block != block])
        peaks.append(subset.peak(grid)[0])
    n = len(peaks)
    mean = sum(peaks)/n
    return sqrt((n-1)/n * sum((p-mean)**2 for p in peaks))


def null_test(fit, observed):
    rng = Random(20261215)
    # Store only indices receiving a minus sign. Sum first, then subtract twice.
    draws = [[i for i in range(fit.n) if rng.getrandbits(1)] for _ in range(199)]
    peaks = [0.]*len(draws)
    for f in GRID:
        v = fit.solve(f,'null')
        total = sum(v)
        for i,indices in enumerate(draws):
            val = abs(total-2*sum(map(v.__getitem__,indices)))**2
            if val>peaks[i]:
                peaks[i] = val
    hits = sum(x>=observed for x in peaks)
    print('night-sign trials',len(peaks),'max',max(peaks),'at least observed',hits,
          'plus one',(hits+1)/(len(peaks)+1))
    assert hits==0


def main():
    for name,digest in HASHES.items():
        if sha256((ROOT/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('Changed input '+name)
    d = json.loads((ROOT/'field.json').read_text())
    field_check(d)
    rows = load_ztf(d['gaia'][0])
    fit = Fit(rows)
    f,g,score = fit.peak(GRID)
    print('grid peak',g,score,'seed',SEED_F,fit.solve(SEED_F))
    fit.solve(f,'details')
    fit.local_limits(f)
    fit.waveform(f)
    informative = [r for r in rows if len(fit.groups[r.group])>1]
    for r in rows:
        if len(fit.groups[r.group])==1:
            print('singleton',ORIGIN+timedelta(days=r.block),r.band)
    reduced = Fit(informative)
    assert abs(reduced.solve(f)-fit.solve(f))<1e-7
    for label,m in [('retained',fit),('informative',reduced)]:
        print(label,len(m.rows),m.n,'last',ORIGIN+timedelta(days=m.rows[-1].block),
              'drift cycles',(f-SEED_F)*(m.t[-1]-m.t[0]),'improvement',m.solve(f))
    old = d['historical']['ZTF_night_flips']
    assert abs(score-old['grid_peak'])<1e-4 and old['largest_null']<score
    print('recorded night flips (not rerun)',old)
    assert round(1440/f,6)==8.647053 and round(fit.solve(f),1)==808.2
    for band in 'gri':
        m = Fit([r for r in rows if r.band==band])
        print('ZTF',band,'fixed then free')
        m.solve(f,'details')
        m.solve(m.peak(GRID)[0],'details')
        plotted = Fit([r for r in informative if r.band==band])
        print('informative in band',len(plotted.rows))
        points = plotted.plot(f)
        entry = ROOT.parents[1]/(ROOT.name+'.md')
        if entry.exists() and json.dumps(points) not in entry.read_text():
            raise ValueError('Plot differs for '+band)
    for label,subset in [('within 0.5 arcsec',[r for r in rows if r.sep<.5]),
                         ('early',[r for r in informative if r.group[1]<2]),
                         ('late',[r for r in informative if r.group[1]>=2])]:
        m = Fit(subset)
        print(label,'fixed then free')
        m.solve(f,'details')
        m.solve(m.peak(GRID)[0],'details')
    for label,subset in [('equal weights',[r._replace(w=1.) for r in rows]),
                         ('one offset per ID',[r._replace(group=r.group[0]) for r in rows]),
                         ('main g',[r for r in rows if r.group[0]=='646110400001426']),
                         ('main r',[r for r in rows if r.group[0]=='646210400002900'])]:
        print(label,'local peak',Fit(subset).peak(GRID)[0])
    for j in (-2,-1,1,2):
        print('alias',j,max(fit.solve(x+j*1.002738) for x in GRID[::2]))
    for sector,info in d['tess'].items():
        m = Fit(load_tess(sector,info))
        a,se = m.solve(f,'details')
        assert a/se>5 and 1.0<a<1.2
        peak,_,_ = m.peak([SEED_F+i*.002 for i in range(-50,51)])
        m.solve(peak,'details')
        print('local offset from ZTF',peak-f,'inverse span',1/(m.t[-1]-m.t[0]))
        error = tess_peak_error(m,peak)
        print('half-day jackknife SE (/day)',error,'offset in local SEs',(peak-f)/error)
    null_test(fit,score)


if __name__ == '__main__':
    main()
