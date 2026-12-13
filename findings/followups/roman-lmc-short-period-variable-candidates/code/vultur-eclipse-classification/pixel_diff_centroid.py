import json, csv, numpy as np
from scipy.ndimage import shift as ndshift
targets=json.load(open('targets_reduced.json')); z=np.load('cutouts.npz')
HALF=20; yy,xx=np.mgrid[-HALF:HALF+1,-HALF:HALF+1]; rr=np.hypot(xx,yy)
MASK=rr<=6; X,Y=xx[MASK],yy[MASK]
def prep(ti,kind):
    t=targets[ti]; arr=z[f'{ti}_{kind}'].astype(float); out=[]
    for e,cut in zip(t[kind],arr):
        fx=e['x']-round(e['x']); fy=e['y']-round(e['y'])
        out.append(ndshift(cut,shift=(-fy,-fx),order=1,mode='constant',cval=np.nan))
    return np.array(out)
def fit_grid(diff,sig=0.6):
    d=diff[MASK]; ok=np.isfinite(d); Xx,Yy,dd=X[ok],Y[ok],d[ok]
    best=None
    for cx in np.arange(-3,3.01,0.1):
        for cy in np.arange(-3,3.01,0.1):
            g=np.exp(-((Xx-cx)**2+(Yy-cy)**2)/(2*sig**2))+0.08*np.exp(-((Xx-cx)**2+(Yy-cy)**2)/(2*1.8**2))
            D=np.c_[g,np.ones_like(g)]
            coef,_,_,_=np.linalg.lstsq(D,dd,rcond=None)
            rss=np.sum((dd-D@coef)**2)
            if best is None or rss<best[0]: best=(rss,cx,cy,coef[0],coef[1])
    # fixed centre rss
    g=np.exp(-((Xx)**2+(Yy)**2)/(2*sig**2))+0.08*np.exp(-((Xx)**2+(Yy)**2)/(2*1.8**2))
    D=np.c_[g,np.ones_like(g)]; coef,_,_,_=np.linalg.lstsq(D,dd,rcond=None)
    rss0=np.sum((dd-D@coef)**2)
    return best,rss0,coef[0]
rng=np.random.default_rng(3); rows=[]
for ti,t in enumerate(targets):
    ein,eout=prep(ti,'ein'),prep(ti,'eout')
    diff=np.nanmedian(eout,axis=0)-np.nanmedian(ein,axis=0)
    (rss,cx,cy,A,bg),rss0,A0=fit_grid(diff)
    boots=[]
    for b in range(0):
        bd=np.nanmedian(eout[rng.integers(0,len(eout),len(eout))],axis=0)-np.nanmedian(ein[rng.integers(0,len(ein),len(ein))],axis=0)
        (br,bcx,bcy,bA,bbg),_,_=fit_grid(bd); boots.append((bcx,bcy,bA))
    boots=np.array(boots).reshape(-1,3) if boots else np.zeros((1,3))
    rows.append(dict(id=t['id'],sample=t['sample'],diff_cx=cx,diff_cy=cy,offset_pix=float(np.hypot(cx,cy)),
        diff_A=float(A),diff_A_fixed=float(A0),rss_free=float(rss),rss_fixed=float(rss0),
        boot_cx_std=float(np.std(boots[:,0])),boot_cy_std=float(np.std(boots[:,1])),
        boot_off_med=float(np.median(np.hypot(boots[:,0],boots[:,1])))))
    print(t['sample'],t['id'],'off',round(float(np.hypot(cx,cy)),2),'A',round(float(A),1),'Afix',round(float(A0),1),flush=True)
with open('diff_centroid.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
