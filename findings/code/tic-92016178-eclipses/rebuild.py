"""Optional rebuild from public IRSA and MAST files. Pass a cache directory.
Paths are relative to that cache; nothing is uploaded or overwritten in the submission.
"""
from pathlib import Path
import sys, csv, hashlib, urllib.request, time
from urllib.parse import urlencode
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from analyze import HERE, EVENTS

def image_fit(path):
    # Gaia DR3 target, nearest catalog neighbor, and local reference in ICRS.
    pts=np.array([[89.08183473656,16.22387330769],
                  [89.07991417266,16.22411398353],
                  [89.08702416634,16.22845389077]])
    v,h=fits.getdata(path,header=True)
    v=v.astype(float)
    xy=WCS(h).all_world2pix(pts,0)
    Y,X=np.indices(v.shape)
    mask=np.min([np.hypot(X-u,Y-w) for u,w in xy],axis=0)<5.6
    sky=np.nanmedian(v)
    g=mask&np.isfinite(v)
    x,y,f=X[g],Y[g],v[g]
    assert max(f)<h['SATURATE']
    def resid(p):
        ax,ay,r,b,bg=p[:5]
        model=bg
        for amp,u,w in p[5:].reshape(3,3):
            dx,dy=(x-u)/ax,(y-w)/ay
            model=model+amp*(1+dx*dx+dy*dy+2*r*dx*dy)**(-b)
        return (model-f)/np.sqrt(np.maximum(f,100)+50)
    start=[2,2,0,3,sky]
    lo=[.5,.5,-.45,1.3,sky-150]
    hi=[12,12,.45,9,sky+150]
    for u,w in xy:
        start.extend([np.max(v[np.hypot(X-u,Y-w)<2])-sky,u,w])
        lo.extend([0,u-1.4,w-1.4])
        hi.extend([80000,u+1.4,w+1.4])
    fit=least_squares(resid,start,bounds=(lo,hi),x_scale='jac',loss='soft_l1')
    assert fit.success
    A,B,C=fit.x[5::3]
    return A/C,B/C

def build(cache):
    manifest=list(csv.DictReader((HERE/'inputs.csv').open()))
    for row in manifest:
        path=cache/row['name']
        if not path.exists():
            with urllib.request.urlopen(row['url'],timeout=90) as r:
                body=r.read()
            if not body: raise ValueError('Empty archive response')
            path.write_bytes(body)
            time.sleep(2)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=row['sha256']:
            print('Archive byte change, check derived results:',path.name)
    rows=list(csv.DictReader((cache/'ztf.csv').open()))
    # Keep only the file IDs used here, since the online archive can grow.
    ids=set((HERE/'exposures.txt').read_text().split())
    rows=[r for r in rows if r['filefracday'] in ids and int(r['catflags'])==0 and r['filtercode']=='zg']
    assert len(rows)==459
    t=np.array([float(r['hjd'])-2457000 for r in rows])
    d=np.array([float(r['mag']) for r in rows])
    oid=np.array([r['oid'] for r in rows])
    for o in set(oid):
        d[oid==o]-=np.median(d[(oid==o)&(t<2000)])
    nights=[[t[t.astype(int)==i].mean(),np.median(d[t.astype(int)==i])] for i in np.unique(t.astype(int))]
    pixels=[]
    for day,r in zip(t,rows):
        e=min(EVENTS,key=lambda n:abs(day-n))
        if r['field']=='562' and abs(day-e)<13:
            pixels.append([day,e,*image_fit(cache/(r['filefracday']+'.fits'))])
    assert len(pixels)==59
    curves=[]
    for s in [6,33]:
        p=cache/f's{s}.fits'
        a,h=fits.getdata(p),fits.getheader(p)
        assert int(h['TICID'])==92016178 and int(h['SECTOR'])==s
        ok=(a['QUALITY']==0)&np.isfinite(a['TIME'])&np.isfinite(a['SAP_FLUX'])
        x=a['TIME'][ok];y=a['SAP_FLUX'][ok].astype(float)
        ref=(x>1487)&(x<1489) if s==6 else (abs(x-2209.15)>4)&(abs(x-2209.15)<6)
        curves.extend(zip([s]*len(x),x,y/np.median(y[ref])))
    return [('ztf_nights.csv','hjd_minus_2457000,delta_g',nights),
            ('tess.csv','sector,btjd,relative_SAP',curves),
            ('resolved.csv','hjd_minus_2457000,epoch,target_ref,neighbor_ref',pixels)]

if __name__=='__main__':
    cache=Path(sys.argv[1]);cache.mkdir(parents=True,exist_ok=True)
    for name,header,rows in build(cache):
        expected=np.loadtxt(HERE/name,delimiter=',',skiprows=1)
        np.savetxt(cache/('rebuilt_'+name),rows,delimiter=',',header=header,comments='')
        np.testing.assert_allclose(rows,expected,rtol=1e-6,atol=1e-7)
        print('Matched',name,len(rows))
