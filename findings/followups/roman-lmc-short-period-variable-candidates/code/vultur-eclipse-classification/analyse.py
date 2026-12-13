import numpy as np, pandas as pd
ev=pd.read_csv('eclipse_events.csv'); ev['det']=ev.id.str.split('-').str[0].str[-2:].astype(int)
rows=[]; controls={}
import sys
for det in [int(a) for a in sys.argv[1:]] or list(range(1,19)):
    z=np.load(f'lc_det{det}.npz',allow_pickle=True)
    flux,aper,x,y,sep,mjd,kind,mag=z['flux'],z['aper'],z['x'],z['y'],z['sep'],z['mjd'],z['kind'],z['mag']
    flux=np.where(sep<0.5,flux,np.nan); aper=np.where(sep<0.5,aper,np.nan)
    # ensemble centroid shift per epoch (controls)
    ci=np.where(kind=='control')[0]
    xsh=x-np.nanmedian(x[ci],axis=0); ysh=y-np.nanmedian(y[ci],axis=0)
    med=np.nanmedian(flux,axis=1,keepdims=True); rel=flux/med-1
    amed=np.nanmedian(aper,axis=1,keepdims=True); arel=aper/amed-1
    controls[det]=(rel[ci],mjd,mag[ci])
    tgt=ev[ev.det==det].reset_index(drop=True)
    ti=np.where(kind=='target')[0]; ni=np.where(kind=='neighbour')[0]
    for k,row in tgt.iterrows():
        i=ti[k]; t0,dur=row.t_mid_mjd,row.dur_h/24
        inw=np.abs(mjd-t0)<=dur/2; out=(np.abs(mjd-t0)>dur)&(np.abs(mjd-t0)<1.0)
        inner=np.abs(mjd-t0)<=dur/4
        r=rel[i]; sig=1.4826*np.nanmedian(np.abs(r[out]-np.nanmedian(r[out]))) if out.sum()>20 else np.nan
        depth=-np.nanmedian(r[inw]) if inw.sum()>=3 else np.nan
        depth_inner=-np.nanmedian(r[inner]) if inner.sum()>=2 else np.nan
        adepth=-np.nanmedian(arel[i][inw]) if inw.sum()>=3 else np.nan
        # secondary: box search outside primary +-1.5dur, same width, date B
        w=max(int(round(dur/np.median(np.diff(mjd[mjd>61370])))),3)
        rb=np.where(mjd>61370,r,np.nan)
        cs=np.nancumsum(np.where(np.isfinite(rb),rb,0)); cn=np.cumsum(np.isfinite(rb))
        box=-(cs[w:]-cs[:-w])/np.maximum(cn[w:]-cn[:-w],1)
        tt=mjd[w//2:w//2+len(box)]
        mask=np.abs(tt-t0)>1.5*dur
        sec=np.nanmax(np.where(mask,box,-np.inf)) if mask.any() else np.nan
        # neighbour copy: max neighbour depth in window (absolute flux drop / target median)
        nb_depth=np.nan; nb_sep=np.nan
        seps=np.hypot((z['ra'][ni]-row.ra)*np.cos(np.radians(-69.5)),z['dec'][ni]-row.dec)*3600
        near=ni[seps<2.0]; near_sep=seps[seps<2.0]
        if len(near):
            nd=-np.nanmedian(rel[near][:,inw],axis=1)
            absd=nd*np.nanmedian(flux[near],axis=1)/med[i,0]
            if np.isfinite(absd).any():
                j=np.nanargmax(absd); nb_depth=float(absd[j]); nb_sep=float(near_sep[j])
        cshift=np.hypot(np.nanmedian(xsh[i][inw])-np.nanmedian(xsh[i][out]),np.nanmedian(ysh[i][inw])-np.nanmedian(ysh[i][out])) if inw.sum()>=3 else np.nan
        # date A dip at same phase unknown; measure min box depth date A
        rows.append(dict(id=row.id,det=det,ra=row.ra,dec=row.dec,f146=row.f146,col=row.col,depth_pub=row.depth,dur_h=row.dur_h,
            n_events=row.n_events,S=row.S,known=row.known,dipA=row.dipA,pix=row.pix,
            depth_meas=depth,depth_inner=depth_inner,flat_ratio=depth_inner/depth if depth>0 else np.nan,
            aper_depth=adepth,aper_ratio=adepth/depth if depth>0 else np.nan,sig=sig,sec_depth=sec,
            sec_ratio=sec/depth if depth>0 else np.nan,nb_abs_depth=nb_depth,nb_ratio=nb_depth/depth if depth>0 else np.nan,
            nb_sep_arcsec=nb_sep,centroid_shift_pix=cshift,n_in=int(np.isfinite(r[inw]).sum()),n_tot=int(np.isfinite(r).sum())))
d=pd.DataFrame(rows)
def classify(r):
    if not np.isfinite(r.depth_meas) or r.n_in<3: return 'inconclusive-nodata'
    if r.nb_ratio>0.8: return 'artifact-neighbour-copy'
    if r.centroid_shift_pix>0.5: return 'artifact-centroid-shift'
    if r.aper_ratio<0.5 or r.aper_ratio>2.0: return 'artifact-aperture-mismatch'
    if r.depth_meas<0.02 and r.flat_ratio>0.8 and r.sec_ratio<0.3: return 'single-transit-like'
    if r.sec_ratio>0.3 or r.n_events>=2 or r.depth_meas>=0.02: return 'EB-like'
    return 'inconclusive'
d['class']=d.apply(classify,axis=1)
d.to_csv('table.csv',index=False)
print(d['class'].value_counts()); print(d.groupby('det')['class'].value_counts())
print(d[['depth_meas','depth_pub']].corr()); print('depth ratio med',np.nanmedian(d.depth_meas/d.depth_pub))
print(d[d['class']=='single-transit-like'][['id','det','f146','col','depth_meas','dur_h','known','centroid_shift_pix','nb_ratio']].to_string())
# injection into controls date B
rng=np.random.default_rng(11); inj=[]
for det,(rel,mjd,mag) in controls.items():
    bmask=mjd>61370; tb=mjd[bmask]; rb=rel[:,bmask]
    cad=np.median(np.diff(tb))
    for depth in (0.005,0.01,0.02,0.05,0.1,0.2):
        for durh in (1,2.3,3.3):
            w=max(int(round(durh/24/cad)),3); rec=0; tot=0
            for trial in range(60):
                i=rng.integers(len(rb)); y=rb[i].copy()
                if np.isfinite(y).sum()<200: continue
                sig=1.4826*np.nanmedian(np.abs(y-np.nanmedian(y)))
                if not np.isfinite(sig) or sig>0.05: continue
                start=rng.integers(50,len(y)-w-50); y[start:start+w]-=depth
                z=y/sig; zz=np.clip(np.nan_to_num(z),-8,8); ok=np.isfinite(z)
                cs=np.r_[0,np.cumsum(zz)]; cn=np.r_[0,np.cumsum(ok)]
                S=-(cs[w:]-cs[:-w])/np.sqrt(np.maximum(cn[w:]-cn[:-w],1))
                k=np.argmax(S); tot+=1
                if S[k]>=20 and abs(k-start)<=w: rec+=1
            inj.append(dict(det=det,depth=depth,dur_h=durh,n=tot,recovered=rec,frac=rec/tot if tot else np.nan))
inj=pd.DataFrame(inj); inj.to_csv('injection.csv',index=False)
print(inj.groupby(['depth','dur_h']).agg(n=('n','sum'),rec=('recovered','sum')).assign(frac=lambda x:x.rec/x.n))
