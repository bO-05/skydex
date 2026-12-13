import json, time, concurrent.futures, numpy as np, pandas as pd
from common import RangeReader
import pyarrow.parquet as pq
from scipy.spatial import cKDTree
from astropy.time import Time
COLS=['ra_psf','dec_psf','psf_flux','aper02_flux','x_psf','y_psf','kron_abmag']
keys=json.load(open('keys_all.json'))
ev=pd.read_csv('eclipse_events.csv'); ev['det']=ev.id.str.split('-').str[0].str[-2:].astype(int)
rng=np.random.default_rng(7)
def load(key,cols=COLS):
    pf=pq.ParquetFile(RangeReader('https://stpubdata.s3.amazonaws.com/'+key))
    tab=pf.read(columns=cols)
    d={n:tab.column(n).to_numpy(zero_copy_only=False).astype(float) for n in cols}
    md=pf.metadata.metadata or {}
    t=md.get(b'roman.meta.exposure.start_time',b'').decode()
    return d,t
import os,sys
for det in [int(sys.argv[1])] if len(sys.argv)>1 else (3,12):
    if os.path.exists(f'lc_det{det}.npz'): print('skip',det); continue
    dk_all=sorted([k for k in keys if f'_wfi{det:02d}_' in k])
    dk=[k for j,k in enumerate(dk_all) if (j<217 and j%4==0) or (j>=217 and j%2==0) or j==len(dk_all)-1]
    print('det',det,'files',len(dk),flush=True)
    ref,_=load(dk[-1])
    ok=np.isfinite(ref['ra_psf'])&np.isfinite(ref['dec_psf'])&np.isfinite(ref['psf_flux'])&(ref['psf_flux']>0)
    for k in ref: ref[k]=ref[k][ok]
    cosd=np.cos(np.radians(-69.5))
    xy=np.c_[ref['ra_psf']*cosd,ref['dec_psf']]
    tree=cKDTree(xy)
    tgt=ev[ev.det==det].reset_index(drop=True)
    txy=np.c_[tgt.ra.values*cosd,tgt.dec.values]
    dd,ii=tree.query(txy); print('target match sep arcsec med/max',np.median(dd*3600),dd.max()*3600,flush=True)
    # neighbours within 2 arcsec
    nb=set()
    for j in tree.query_ball_point(txy,2/3600): nb.update(j)
    nb=sorted(nb-set(ii.tolist()))
    # controls random mag 18-23 not target/neighbour
    cand=np.where((ref['kron_abmag']>18)&(ref['kron_abmag']<23))[0]
    cand=np.setdiff1d(cand,np.array(list(set(ii.tolist())|set(nb))))
    ctrl=rng.choice(cand,size=min(500,len(cand)),replace=False)
    sel_idx=np.concatenate([ii,np.array(nb),ctrl])
    kind=np.array(['target']*len(ii)+['neighbour']*len(nb)+['control']*len(ctrl))
    sel_xy=xy[sel_idx]
    print('stars',len(sel_idx),{k:int((kind==k).sum()) for k in set(kind)},flush=True)
    n=len(sel_idx); m=len(dk)
    flux=np.full((n,m),np.nan); aper=np.full((n,m),np.nan); xs=np.full((n,m),np.nan); ys=np.full((n,m),np.nan); sep=np.full((n,m),np.nan)
    times=[None]*m
    def one(j):
        d,t=load(dk[j])
        ok2=np.isfinite(d['ra_psf'])&np.isfinite(d['dec_psf'])
        tr=cKDTree(np.c_[d['ra_psf'][ok2]*cosd,d['dec_psf'][ok2]])
        dist,idx=tr.query(sel_xy)
        idx=np.where(ok2)[0][idx]
        return j,t,dist*3600,d['psf_flux'][idx],d['aper02_flux'][idx],d['x_psf'][idx],d['y_psf'][idx]
    t0=time.time(); done=0
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for j,t,s,f,a,x,y in ex.map(one,range(m)):
            times[j]=t; sep[:,j]=s; flux[:,j]=f; aper[:,j]=a; xs[:,j]=x; ys[:,j]=y
            done+=1
            if done%200==0: print(det,done,'elapsed',round(time.time()-t0),flush=True)
    mjd=Time(times,format='isot',scale='utc').mjd
    order=np.argsort(mjd)
    np.savez_compressed(f'lc_det{det}.npz',flux=flux[:,order],aper=aper[:,order],x=xs[:,order],y=ys[:,order],sep=sep[:,order],
        mjd=mjd[order],kind=kind,ra=ref['ra_psf'][sel_idx],dec=ref['dec_psf'][sel_idx],mag=ref['kron_abmag'][sel_idx],
        target_id=np.array(list(tgt.id)+['']*(n-len(tgt))))
    print('saved det',det,'time span',mjd.min(),mjd.max(),'elapsed',round(time.time()-t0),flush=True)
