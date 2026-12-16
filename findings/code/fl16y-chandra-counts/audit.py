"""Python 3.12. With no arguments use bundled tables. To refresh pass gll_psc_v41.fit and optionally a TAP cache directory."""
import csv, math, hashlib, io, sys, time
from pathlib import Path
from collections import Counter
root = Path(__file__).parent
def refresh(path):
    import numpy as np, requests
    from astropy.io import fits
    from astropy.coordinates import SkyCoord
    from astropy.table import Table
    a = fits.getdata(path,1)
    for k in ['ASSOC1','ASSOC2','CLASS1','CLASS2']:
        a = a[np.char.strip(a[k])=='']
    a = a[(a['Flags']==0)&(a['Variability_Index']<30)&(a['LP_beta']>0)&(a['LP_SigCurv']>=2)&(a['LP_EPeak']>=500)&(a['LP_EPeak']<=5000)&(a['Conf_95_SemiMinor']>0)]
    fields, matches = [], []
    for s in a[np.argsort(-a['LP_SigCurv'])]:
        name = s['Source_Name'].strip()
        ra,dec,big,small,pa = map(float,[s[k] for k in ('RAJ2000','DEJ2000','Conf_95_SemiMajor','Conf_95_SemiMinor','Conf_95_PosAng')])
        fields.append([name,ra,dec,big,small,pa])
        cols = 'name,ra,dec,error_ellipse_r0,significance,extent_flag,conf_flag,var_flag,b_flux_ap,s_photflux_ap,m_photflux_ap,h_photflux_ap'
        query = f"SELECT TOP 10000 {cols} FROM csc WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra:.8f},{dec:.8f},{2.01*big:.8f}))"
        if len(sys.argv)>2:
            data = (Path(sys.argv[2])/(hashlib.sha256(query.encode()).hexdigest()+'.xml')).read_bytes()
        else:
            time.sleep(1.5)
            r = requests.get('https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='votable',QUERY=query),timeout=90)
            r.raise_for_status()
            data = r.content
        assert b'ERROR' not in data and b'OVERFLOW' not in data
        t = Table.read(io.BytesIO(data),format='votable')
        assert len(t)<10000
        center = SkyCoord(ra,dec,unit='deg')
        sky = SkyCoord(t['ra'],t['dec'],unit='deg')
        theta = center.position_angle(sky).rad - np.radians(pa)
        radii = center.separation(sky).deg*np.hypot(np.cos(theta)/big,np.sin(theta)/small)
        for row,radius in zip(t,radii):
            if radius<=2:
                matches.append([name,row['name'].strip(),row['ra'],row['dec'],radius])
    for file,header,rows in [('fields','field,ra_deg,dec_deg,major_deg,minor_deg,pa_deg',fields),('matches','field,csc,ra_deg,dec_deg,radius',matches)]:
        with (root/(file+'.csv')).open('w') as out:
            out.write(header+'\n')
            csv.writer(out,lineterminator='\n').writerows(rows)
if len(sys.argv)>1:
    refresh(sys.argv[1])
fields = [r['field'] for r in csv.DictReader((root/'fields.csv').open())]
matches = list(csv.DictReader((root/'matches.csv').open()))
assert len(set(fields))==len(fields) and all(r['field'] in fields for r in matches)
for exclude in [None,'FL16Y J0933.7-6232']:
    rows = [r for r in matches if r['field']!=exclude]
    inner = Counter(r['field'] for r in rows if float(r['radius'])<=1)
    n = sum(inner.values())
    print('excluded',exclude,'fields',len(set(fields)-{exclude}),'occupied',len(set(r['field'] for r in rows)),'inner fields',len(inner),'inner',n,'outer',len(rows)-n,'scaled',(len(rows)-n)/3)
    print('equal area bins',sorted(Counter(max(1,math.ceil(float(r['radius'])**2)) for r in rows).items()))
