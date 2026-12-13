import numpy as np, pandas as pd, glob, re
WIDTHS=[6,12,18,24]; S_MIN,DEPTH_MIN=20.0,0.02
def box_search(rel,sig,sign=-1,widths=WIDTHS):
    z=np.clip(np.nan_to_num(rel/sig[:,None]),-8,8); ok=np.isfinite(rel)
    z=np.where(ok,z,0.0); r0=np.where(ok,rel,0.0); n,m=rel.shape
    bestS=np.full(n,-np.inf); bestD=np.zeros(n); bestW=np.zeros(n,int); bestJ=np.zeros(n,int)
    for w in widths:
        if w>=m: continue
        cs=np.c_[np.zeros(n),np.cumsum(sign*z,axis=1)]; cr=np.c_[np.zeros(n),np.cumsum(sign*r0,axis=1)]
        cn=np.c_[np.zeros(n),np.cumsum(ok,axis=1)]
        cnt=cn[:,w:]-cn[:,:-w]
        S=(cs[:,w:]-cs[:,:-w])/np.sqrt(np.maximum(cnt,1)); D=(cr[:,w:]-cr[:,:-w])/np.maximum(cnt,1)
        S=np.where(cnt>=0.7*w,S,-np.inf); j=np.argmax(S,axis=1); s=S[np.arange(n),j]; upd=s>bestS
        bestS[upd]=s[upd]; bestJ[upd]=j[upd]; bestW[upd]=w; bestD[upd]=D[np.arange(n),j][upd]
    return bestS,bestD,bestW,bestJ

rows=[]; vrows=[]; controls=[]; rng=np.random.default_rng(13)
for fn in sorted(glob.glob('lc_det*_f*.npz')):
    mm=re.match(r'lc_det(\d\d)_(f\d+)\.npz',fn); det,filt=int(mm.group(1)),mm.group(2)
    z=np.load(fn); flux=np.where(z['sep']<0.5,z['flux'],np.nan); mjd,ra,dec,mag,ext=z['mjd'],z['ra'],z['dec'],z['mag'],z['is_extended']
    med=np.nanmedian(flux,axis=1,keepdims=True); rel=flux/med-1
    sig=1.4826*np.nanmedian(np.abs(rel-np.nanmedian(rel,axis=1,keepdims=True)),axis=1)
    amp=np.nanpercentile(rel,95,axis=1)-np.nanpercentile(rel,5,axis=1)
    finite=np.isfinite(rel).mean(axis=1)
    good=np.isfinite(sig)&(sig>0)&(sig<0.05)&(finite>=0.8)
    cad_h=np.median(np.diff(mjd))*24
    S,D,W,J=box_search(rel[good],sig[good])
    cand=(S>=S_MIN)&(D>=DEPTH_MIN); idx=np.where(good)[0][cand]
    for k,i in enumerate(idx):
        kk=np.where(cand)[0][k]; j,w=J[kk],W[kk]
        rows.append(dict(det=det,filter=filt,ra=ra[i],dec=dec[i],mag=mag[i],is_extended=float(ext[i]),
            S=float(S[kk]),depth=float(D[kk]),width_ep=int(w),dur_h=float(w*cad_h),
            t_mid_mjd=float(mjd[j+w//2]),sig=float(sig[i]),amp=float(amp[i]),n_ep=int(np.isfinite(rel[i]).sum())))
    Si,Di,_,_=box_search(rel[good],sig[good],sign=+1)
    inv=int(((Si>=S_MIN)&(Di>=DEPTH_MIN)).sum())
    rel_s=rel[good].copy(); keys=rng.random(rel_s.shape); keys[~np.isfinite(rel_s)]=2.0
    rel_s=np.take_along_axis(rel_s,np.argsort(keys,axis=1),axis=1)
    Ss,Ds,_,_=box_search(rel_s,sig[good])
    scr=int(((Ss>=S_MIN)&(Ds>=DEPTH_MIN)).sum())
    controls.append(dict(det=det,filter=filt,stars=len(ra),good=int(good.sum()),cand=int(cand.sum()),inverted=inv,scrambled=scr,sig_med=float(np.nanmedian(sig[good]))))
    # variability gate
    base=np.full(len(sig),np.nan)
    for lo in np.arange(12,22.5,0.5):
        m=(mag>=lo)&(mag<lo+0.5)&np.isfinite(sig)
        if m.sum()>10: base[m]=np.median(sig[m])
    vsel=(sig>4*base)&(amp>0.05)&(ext==0)&(finite>=0.8)&np.isfinite(base)
    for i in np.where(vsel)[0]:
        vrows.append(dict(det=det,filter=filt,ra=ra[i],dec=dec[i],mag=mag[i],is_extended=float(ext[i]),
            sig=float(sig[i]),sig_base=float(base[i]),sig_ratio=float(sig[i]/base[i]),amp=float(amp[i]),
            n_ep=int(np.isfinite(rel[i]).sum())))
    print(fn,'stars',len(ra),'good',int(good.sum()),'dip',int(cand.sum()),'inv',inv,'scr',scr,'var',int(vsel.sum()),flush=True)
pd.DataFrame(rows).to_csv('events_raw.csv',index=False)
pd.DataFrame(vrows).to_csv('variables_raw.csv',index=False)
pd.DataFrame(controls).to_csv('controls.csv',index=False)
print('dip events',len(rows),'var rows',len(vrows))
