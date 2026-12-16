"""Offline numerical audit for TIC 651059545. Python 3.10+, standard library."""
import csv
import hashlib
import json
import math
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for line in (ROOT/'hashes.txt').read_text().splitlines():
    expected, name = line.split()
    if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
        raise ValueError(f'Changed input: {name}')


def read(name):
    return json.loads((ROOT/name).read_text())


def line_fit(rows, origin):
    """Independent errors. Return intercept at origin, slope, formal errors and residuals."""
    w = [s**-2 for x,y,s in rows]
    sw = sum(w)
    xb,yb = (sum(a*r[j] for a,r in zip(w,rows))/sw for j in (0,1))
    xx = sum(a*(x-xb)**2 for a,(x,y,s) in zip(w,rows))
    slope = sum(a*(x-xb)*(y-yb) for a,(x,y,s) in zip(w,rows))/xx
    res = [(y-yb)-slope*(x-xb) for x,y,s in rows]
    chi = sum(a*r*r for a,r in zip(w,res))
    dof = len(rows)-2
    print(f'chi2 {chi:.6f}/{dof}, factor {max(1,math.sqrt(chi/dof)):.6f}')
    return (yb+(origin-xb)*slope, slope, math.sqrt(1/sw+(origin-xb)**2/xx),
            1/math.sqrt(xx),chi,dof,res)


obj = read('target.json')
print('TIC',obj['tic'],obj['gaia'],obj['wd'],obj['ra'],obj['dec'],obj['epoch'])
for key in ('gaia_offsets_G','tractor_offsets_type'):
    print(key, sorted((round(math.hypot(x,y),3),z) for x,y,z in obj[key]))
print('ATLAS pointing offset, arcsec',3600*math.hypot(
    (45.82375-obj['ra'])*math.cos(math.radians(obj['dec'])),-42.11639-obj['dec']))
name,ra,dec = obj['ned']
print(name, 'offset, arcsec', 3600*math.hypot(
    (ra-obj['ra'])*math.cos(math.radians(obj['dec'])),dec-obj['dec']))
rows = [(r['n_cycle'],r['tc_btjd'],r['sig_min']/1440) for r in obj['timings']]
ref = round(sum(n/e**2 for n,t,e in rows)/sum(e**-2 for n,t,e in rows))
t,p,et,ep,chi,df,res = line_fit(rows,ref)
scale = max(1,math.sqrt(chi/df))
print(f'TESS cycle {ref}, span {rows[-1][0]-rows[0][0]}, T0 {2457000+t:.9f} +/- {et*scale*86400:.4f} s')
print(f'P {p:.12f} +/- {ep*scale:.6g} d, {p*1440:.7f} min, 2P {p*2880:.7f} min')
t0,p0 = round(2457000+t,6),round(p,10)
assert (t0,p0)==(2461031.508429,.0750248466)


def paired_depth(n, sums):
    """Depth and standard error from paired core and flank means."""
    a,b,aa,bb,ab = sums
    ratio = a/b
    # Delta method for 1 - mean(A)/mean(B), preserving within-cycle covariance.
    se = math.sqrt((aa+ratio**2*bb-2*ratio*ab)*n/(n-1))/b
    return 1-ratio, se


tess = read('tess_moments.json')
parity = []
for r,oc in zip(obj['timings'],res):
    z = tess[str(r['sector'])]
    groups = z['groups']
    n = sum(g['n'] for g in groups)
    print(r['sector'],r['cad'],r['n_cycle'],r['tc_btjd'],round(r['sig_min']*60,2),
          f'O-C {oc*86400:+.3f}s, crowd {z["crowd"]:.6f}, cycles {n}, kept {z["kept"]}/{z["total"]}')
    for band in ('sap','pdc'):
        depth,se = paired_depth(n, map(sum,zip(*(g[band] for g in groups))))
        (even,ee),(odd,eo) = (paired_depth(g['n'],g[band]) for g in groups)
        # Disjoint sets of cycles. Assume independent cycles within each sector.
        contrast = (even-odd)/math.hypot(ee,eo)
        parity.append((abs(contrast),r['sector'],band))
        print(f'  {band} D {depth:.6f} +/- {se:.6f}, even/odd '
              f'{even:.6f} +/- {ee:.6f}, {odd:.6f} +/- {eo:.6f}, difference {contrast:+.4f} SE')
        assert depth>0
print('Largest absolute even/odd difference (SE, sector, flux)',max(parity))

atlas = read('atlas_scans.json')
with (ROOT/'atlas_moments.csv').open() as fp:
    next(fp)
    moments = {(b,int(y),k):(int(n),float(w),float(wf),float(wff))
               for b,y,k,n,w,wf,wff in csv.reader(fp)}
plot = {}
for b,raw in sorted(atlas['input_counts'].items()):
    def pool(keys):
        n,w,a,aa = map(sum,zip(*(moments[k] for k in keys)))
        return n,a/w,1/math.sqrt(w),aa-a*a/w

    totals = [k for k in moments if k[0]==b and k[1]]
    bins = [k for k in moments if k[0]==b and not k[1]]
    kept = pool(totals)[0]
    assert kept == pool(bins)[0]
    def window(which,skip=None):
        return pool(k for k in totals if k[2] in which and k[1]!=skip)
    n,core,err,q = window(['core'])
    m,base,_,base_q = window(['out'])
    depth = 1-core/base
    seasons = sorted({k[1] for k in totals if k[2] in ('core','out')})
    loo = [1-window(['core'],y)[1]/window(['out'],y)[1] for y in seasons]
    se = st.pstdev(loo)*math.sqrt(len(loo)-1)
    print(f'{b}: kept {kept}/{raw}, dropped {raw-kept}, full {window(["core","wing"])[0]}, '
          f'baseline {m} {base:.5f}, core {n} {core:.5f} +/- {err:.5f}, chi2 {q:.3f}/{n-1}')
    print(f'  D {depth:.6f} +/- {se:.6f} season jackknife ({len(loo)}), '
          f'range {min(loo):.6f} to {max(loo):.6f}')
    print(f'  constant baseline chi2 {base_q:.4f}/{m-1}')
    for y in seasons:
        counts = [moments.get((b,y,k),(0,))[0] for k in ('core','out')]
        if 0 in counts or str(y) not in atlas['scans']:
            print(f'  {y} {b} depth samples: core {counts[0]}, baseline {counts[1]}')
    # Post-selection comparison at the selected period, with disjoint windows.
    def level(center):
        return pool(k for k in bins if abs((int(k[2])+.5)/2-center)<1.5)[1]/base
    controls = [level(i) for i in range(-51,52,3) if abs(i)>=9]
    print(f'  3 min: center {level(0):.6f}, off {min(controls):.6f}..{max(controls):.6f}, '
          f'{sum(x<=level(0) for x in controls)}/{len(controls)} as low')
    assert min(controls)>level(0)
    plot[b] = []
    for k in sorted(bins,key=lambda k:int(k[2])):
        x = (int(k[2])+.5)/2
        if abs(x)<9:
            count,f,e,q = pool([k])
            plot[b].append([x,round(f/base,4),round(e/base,4)])
    print('  plotted bins',len(plot[b]),'range',min(a[1] for a in plot[b]),max(a[1] for a in plot[b]))
print('ATLAS input',sum(atlas['input_counts'].values()),'retained',
      sum(v[0] for k,v in moments.items() if k[1]))
print('Full-window counts per season')
for yr in sorted({year for _,year,_ in moments if year}):
    print(yr,sum(v[0] for k,v in moments.items() if k[1]==yr and k[2] in ('core','wing')))
rows = []
for yr,s in atlas['scans'].items():
    q = s['chi2']
    low = min(q)
    mid = (q.index(low)-400)/100
    inside = [i-400 for i,x in enumerate(q) if x-low<=max(1,low/(s['n']-1))]
    ranges = []
    for i in inside:
        if not ranges or i>ranges[-1][1]+1:
            ranges.append([i,i])
        ranges[-1][1] = i
    width = (inside[-1]-inside[0])/200
    print(yr,s['cycle'],mid,width,[(a/100,b/100) for a,b in ranges],
          f"minimum chi2 {low:.4f}/{s['n']-1}")
    rows.append((s['cycle'],mid,width))
a,b,ea,eb,chi,df,res = line_fit(rows,0)
assert df%2==0
tail = math.exp(-chi/2)*sum((chi/2)**i/math.factorial(i) for i in range(df//2))
print(f'ATLAS intercept {60*a:.4f} +/- {60*ea:.4f} s formal, nominal tail {tail:.6f}')
print(f'P {p0+b/1440:.12f} d, formal {eb/1440:.5g}, scaled {eb/1440*math.sqrt(chi/df):.5g}')
assert round(p0+b/1440,12)==.075024842687
if '--plot' in sys.argv:
    print(json.dumps(plot))
