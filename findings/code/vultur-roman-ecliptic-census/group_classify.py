import numpy as np, pandas as pd, re
from scipy.spatial import cKDTree
COSD=np.cos(np.radians(-19.93))
def group(df):
    if len(df)==0: df['group']=[]; df['n_events']=[]; return df
    xy=np.c_[df.ra.values*COSD,df.dec.values]; tree=cKDTree(xy)
    parent=list(range(len(df)))
    def find(a):
        while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
        return a
    for a,b in tree.query_pairs(1/3600):
        ra_,rb_=find(a),find(b)
        if ra_!=rb_: parent[ra_]=rb_
    df=df.copy(); df['group']=[find(i) for i in range(len(df))]
    df['n_events']=df.groupby('group')['group'].transform('size'); return df

ev=group(pd.read_csv('events_raw.csv'))
ev=ev.sort_values('S',ascending=False).reset_index(drop=True)
ev['event_id']=[f'ECL-{i:04d}' for i in range(len(ev))]
ev.to_csv('events_grouped.csv',index=False)
print('dip events',len(ev),'unique stars',ev.group.nunique() if len(ev) else 0)

# classification features from cached lc files
cache={}
def load(det,filt):
    if (det,filt) not in cache:
        z=np.load(f'lc_det{det:02d}_{filt}.npz'); cache[(det,filt)]=z
    return cache[(det,filt)]
rows=[]
for _,row in ev.iterrows():
    z=load(int(row.det),row['filter'])
    flux=np.where(z['sep']<0.5,z['flux'],np.nan); aper=np.where(z['sep']<0.5,z['aper'],np.nan)
    x,y,mjd=z['x'],z['y'],z['mjd']
    med=np.nanmedian(flux,axis=1,keepdims=True); rel=flux/med-1
    amed=np.nanmedian(aper,axis=1,keepdims=True); arel=aper/amed-1
    seps=np.hypot((z['ra']-row.ra)*COSD,z['dec']-row.dec)*3600
    i=int(np.argmin(seps)); assert seps[i]<1.0, seps[i]
    t0,dur=row.t_mid_mjd,row.dur_h/24
    inw=np.abs(mjd-t0)<=dur/2; out=(np.abs(mjd-t0)>dur)&(np.abs(mjd-t0)<1.0); inner=np.abs(mjd-t0)<=dur/4
    r=rel[i]
    depth=-np.nanmedian(r[inw]) if inw.sum()>=3 else np.nan
    depth_inner=-np.nanmedian(r[inner]) if inner.sum()>=2 else np.nan
    adepth=-np.nanmedian(arel[i][inw]) if inw.sum()>=3 else np.nan
    cad=np.median(np.diff(mjd)); w=max(int(round(dur/cad)),3)
    cs=np.r_[0,np.nancumsum(np.where(np.isfinite(r),r,0))]; cn=np.r_[0,np.cumsum(np.isfinite(r))]
    box=-(cs[w:]-cs[:-w])/np.maximum(cn[w:]-cn[:-w],1); tt=mjd[w//2:w//2+len(box)]
    mask=np.abs(tt-t0)>1.5*dur
    sec=np.nanmax(np.where(mask,box,-np.inf)) if mask.any() else np.nan
    nb_depth=np.nan; nb_sep=np.nan
    near=np.where((seps<2.0)&(seps>0.01))[0]
    if len(near):
        nd=-np.nanmedian(rel[near][:,inw],axis=1); absd=nd*np.nanmedian(flux[near],axis=1)/med[i,0]
        if np.isfinite(absd).any():
            j=np.nanargmax(absd); nb_depth=float(absd[j]); nb_sep=float(seps[near[j]])
    cshift=np.nan
    refs=np.where((seps<60)&(z['mag']<=21))[0]
    if len(refs)>=10 and inw.sum()>=3:
        xsh=x[i]-np.nanmedian(x[refs],axis=0); ysh=y[i]-np.nanmedian(y[refs],axis=0)
        cshift=float(np.hypot(np.nanmedian(xsh[inw])-np.nanmedian(xsh[out]),
                              np.nanmedian(ysh[inw])-np.nanmedian(ysh[out])))
    rows.append(dict(event_id=row.event_id,group=int(row.group),det=int(row.det),filter=row['filter'],
        ra=row.ra,dec=row.dec,mag=row.mag,is_extended=row.is_extended,S=row.S,depth_search=row.depth,
        dur_h=row.dur_h,t_mid_mjd=t0,n_events=int(row.n_events),depth_meas=depth,depth_inner=depth_inner,
        flat_ratio=depth_inner/depth if depth and depth>0 else np.nan,aper_depth=adepth,
        aper_ratio=adepth/depth if depth and depth>0 else np.nan,sig=row.sig,amp=row.amp,
        sec_depth=sec,sec_ratio=sec/depth if depth and depth>0 else np.nan,
        nb_abs_depth=nb_depth,nb_ratio=nb_depth/depth if depth and depth>0 else np.nan,
        nb_sep_arcsec=nb_sep,centroid_shift_pix=cshift,
        n_in=int(np.isfinite(r[inw]).sum()),n_tot=int(np.isfinite(r).sum())))
d=pd.DataFrame(rows)
def classify(r):
    if not np.isfinite(r.depth_meas) or r.n_in<3: return 'inconclusive-nodata'
    if r.depth_meas<0.3*r.depth_search: return 'artifact-dropout'
    if r.nb_ratio>0.8: return 'artifact-neighbour-copy'
    if r.centroid_shift_pix>0.5: return 'artifact-centroid-shift'
    if r.aper_ratio<0.5 or r.aper_ratio>2.0: return 'artifact-aperture-mismatch'
    if r.depth_meas<0.03 and r.flat_ratio>0.8 and r.sec_ratio<0.3 and r.n_events==1: return 'single-transit-like'
    if r.sec_ratio>0.3 or r.n_events>=2 or r.depth_meas>=0.05: return 'EB-like'
    return 'single-dip-ambiguous'
if len(d):
    d['class']=d.apply(classify,axis=1)
    d['shallow_clean']=(~d['class'].str.startswith('artifact'))&(d.depth_meas<0.05)&(d.depth_search<0.05)
    d['kind']='dip'
d.to_csv('table_dips.csv',index=False)
print(d['class'].value_counts() if len(d) else 'no dips')

# variables grouped, excluding stars already dip events within 1 arcsec
vr=group(pd.read_csv('variables_raw.csv'))
if len(ev) and len(vr):
    tree=cKDTree(np.c_[ev.ra.values*COSD,ev.dec.values])
    dist,_=tree.query(np.c_[vr.ra.values*COSD,vr.dec.values])
    vr=vr[dist*3600>1.0]
# one row per star: max sig_ratio row, count filters
vrows=[]
for g,sub in vr.groupby('group'):
    r=sub.loc[sub.sig_ratio.idxmax()]
    vrows.append(dict(event_id='',group=int(g),det=int(r.det),filter=r['filter'],ra=r.ra,dec=r.dec,mag=r.mag,
        is_extended=r.is_extended,S=np.nan,depth_search=np.nan,dur_h=np.nan,t_mid_mjd=np.nan,
        n_events=int(sub['filter'].nunique()),depth_meas=np.nan,depth_inner=np.nan,flat_ratio=np.nan,
        aper_depth=np.nan,aper_ratio=np.nan,sig=r.sig,amp=r.amp,sec_depth=np.nan,sec_ratio=np.nan,
        nb_abs_depth=np.nan,nb_ratio=np.nan,nb_sep_arcsec=np.nan,centroid_shift_pix=np.nan,
        n_in=0,n_tot=int(r.n_ep),sig_ratio=r.sig_ratio,**{'class':'variable-candidate'},shallow_clean=False,kind='variable'))
v=pd.DataFrame(vrows)
if len(d): d['sig_ratio']=np.nan
tab=pd.concat([d,v],ignore_index=True)
tab['event_id']=[f'ECL-{i:04d}' for i in range(len(tab))]
tab.to_csv('table.csv',index=False)
print(tab['class'].value_counts()); print('table rows',len(tab))
