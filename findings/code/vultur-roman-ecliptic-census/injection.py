import numpy as np, pandas as pd, glob, re
from detect import box_search, WIDTHS, S_MIN, DEPTH_MIN
rng=np.random.default_rng(21); rows=[]
for fn in sorted(glob.glob('lc_det*_f*.npz')):
    mm=re.match(r'lc_det(\d\d)_(f\d+)\.npz',fn); det,filt=int(mm.group(1)),mm.group(2)
    z=np.load(fn); flux=np.where(z['sep']<0.5,z['flux'],np.nan); mjd=z['mjd']
    med=np.nanmedian(flux,axis=1,keepdims=True); rel=flux/med-1
    sig=1.4826*np.nanmedian(np.abs(rel-np.nanmedian(rel,axis=1,keepdims=True)),axis=1)
    good=np.where(np.isfinite(sig)&(sig>0)&(sig<0.03)&(np.isfinite(rel).sum(axis=1)>=0.8*rel.shape[1]))[0]
    cad_h=np.median(np.diff(mjd))*24
    for depth in (0.01,0.02,0.03,0.05,0.1,0.2):
        for durh in (0.55,1.0,2.0,3.3):
            w=max(int(round(durh/cad_h)),3)
            if w>=rel.shape[1]-20: continue
            sample=rng.choice(good,size=min(200,len(good)),replace=False)
            Y=rel[sample].copy(); SG=sig[sample]
            starts=rng.integers(5,Y.shape[1]-w-5,size=len(sample))
            for i,st in enumerate(starts): Y[i,st:st+w]-=depth
            S,D,W,J=box_search(Y,SG)
            hit=(S>=S_MIN)&(D>=DEPTH_MIN)&(np.abs(J-starts)<=w)
            rows.append(dict(det=det,filter=filt,depth=depth,dur_h=durh,n=len(sample),recovered=int(hit.sum()),frac=float(hit.mean())))
    print(fn,'done',flush=True)
inj=pd.DataFrame(rows); inj.to_csv('injection.csv',index=False)
print(inj.groupby(['depth','dur_h']).agg(n=('n','sum'),rec=('recovered','sum')).assign(frac=lambda x:x.rec/x.n))
