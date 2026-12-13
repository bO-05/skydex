import json, re, time, os, sys, concurrent.futures
import numpy as np
from common import RangeReader
import pyarrow.parquet as pq
from scipy.spatial import cKDTree
from datetime import datetime, timezone

VISITS={'f146':'r0108301001001001001','f106':'r0108301002001001001','f158':'r0108301003001001001'}
keys_all=json.load(open('keys_all.json'))
COSD=np.cos(np.radians(-19.93))
COLS=['ra_psf','dec_psf','psf_flux','aper02_flux','x_psf','y_psf']

def load(key, cols):
    pf=pq.ParquetFile(RangeReader('https://stpubdata.s3.amazonaws.com/'+key))
    tab=pf.read(columns=cols)
    d={n:tab.column(n).to_numpy(zero_copy_only=False).astype(float) for n in cols}
    md=pf.metadata.metadata or {}
    t=md.get(b'roman.meta.exposure.start_time',b'').decode()
    return d,t

def mjd_of(t):
    dt=datetime.fromisoformat(t).replace(tzinfo=timezone.utc)
    return dt.timestamp()/86400.0+40587.0

def run(det,filt):
    out=f'lc_det{det:02d}_{filt}.npz'
    if os.path.exists(out): print('skip',out,flush=True); return
    pref=VISITS[filt]
    dk=sorted(k for k,s in keys_all if k.split('/')[-1].startswith(pref) and re.search(rf'_wfi{det:02d}_{filt}_cat\.parquet$',k))
    print(det,filt,'epochs',len(dk),flush=True)
    ref,_=load(dk[len(dk)//2],COLS+['kron_abmag','is_extended'])
    ok=(np.isfinite(ref['ra_psf'])&np.isfinite(ref['dec_psf'])&np.isfinite(ref['psf_flux'])&(ref['psf_flux']>0)
        &np.isfinite(ref['kron_abmag'])&(ref['kron_abmag']<=22.5))
    for k in ref: ref[k]=ref[k][ok]
    sel=np.c_[ref['ra_psf']*COSD,ref['dec_psf']]
    n,m=len(sel),len(dk)
    print(det,filt,'stars<=22.5',n,'mag med',round(float(np.median(ref['kron_abmag'])),2),flush=True)
    flux=np.full((n,m),np.nan,np.float32); aper=np.full((n,m),np.nan,np.float32)
    xx=np.full((n,m),np.nan,np.float32); yy=np.full((n,m),np.nan,np.float32)
    sep=np.full((n,m),np.nan,np.float32); times=[None]*m
    def one(j):
        for att in range(3):
            try:
                d,t=load(dk[j],COLS); break
            except Exception as e:
                if att==2: raise
                time.sleep(5*(att+1))
        ok2=np.isfinite(d['ra_psf'])&np.isfinite(d['dec_psf'])
        tr=cKDTree(np.c_[d['ra_psf'][ok2]*COSD,d['dec_psf'][ok2]])
        dist,idx=tr.query(sel); idx=np.where(ok2)[0][idx]
        return j,t,dist*3600,d['psf_flux'][idx],d['aper02_flux'][idx],d['x_psf'][idx],d['y_psf'][idx]
    t0=time.time(); done=0
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for j,t,s,f,a,x,y in ex.map(one,range(m)):
            times[j]=t; sep[:,j]=s; flux[:,j]=f; aper[:,j]=a; xx[:,j]=x; yy[:,j]=y; done+=1
            if done%24==0: print(det,filt,done,round(time.time()-t0),flush=True)
    mjd=np.array([mjd_of(t) for t in times]); order=np.argsort(mjd)
    np.savez_compressed(out,flux=flux[:,order],aper=aper[:,order],x=xx[:,order],y=yy[:,order],
        sep=sep[:,order],mjd=mjd[order],ra=ref['ra_psf'],dec=ref['dec_psf'],mag=ref['kron_abmag'],
        is_extended=ref['is_extended'])
    print('saved',out,'span_h',round((mjd.max()-mjd.min())*24,2),'elapsed',round(time.time()-t0),flush=True)

if __name__=='__main__':
    dets=[int(a) for a in sys.argv[1:]] or list(range(1,19))
    for det in dets:
        for filt in ('f146','f106','f158'):
            run(det,filt)
