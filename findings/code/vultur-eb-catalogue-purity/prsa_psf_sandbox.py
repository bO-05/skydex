import warnings,io,zipfile,time,os,json
warnings.filterwarnings('ignore')
import numpy as np,pandas as pd,requests
from astropy.io import fits
from scipy.optimize import least_squares
from concurrent.futures import ThreadPoolExecutor,as_completed
sel=pd.read_csv('./daytona_work/targets.csv')
def sectors_for(ra,dec):
    for a in range(3):
        try:
            r=requests.get("https://mast.stsci.edu/tesscut/api/v0.1/sector",params={"ra":ra,"dec":dec},timeout=60)
            return sorted(int(s["sector"]) for s in r.json()["results"])
        except Exception: time.sleep(3*(a+1))
    return []
def fetch(ra,dec,sector):
    for a in range(3):
        try:
            r=requests.get("https://mast.stsci.edu/tesscut/api/v0.1/astrocut",params={"ra":ra,"dec":dec,"y":5,"x":5,"sector":int(sector)},timeout=90)
            if r.status_code==200 and len(r.content)>5000:
                z=zipfile.ZipFile(io.BytesIO(r.content))
                with fits.open(io.BytesIO(z.read(z.namelist()[0]))) as h:
                    return np.asarray(h[1].data["TIME"],float),np.asarray(h[1].data["FLUX"],float),np.asarray(h[1].data["QUALITY"],int),dict(h[1].header)
        except Exception: pass
        time.sleep(3*(a+1))
    return None
def target_pixel(hdr,ra,dec):
    PC=np.array([[hdr["11PC5"],hdr["12PC5"]],[hdr["21PC5"],hdr["22PC5"]]])
    dsky=np.array([(ra-hdr["1CRVL5"])*np.cos(np.deg2rad(dec)),dec-hdr["2CRVL5"]])
    pix=np.linalg.solve(PC,dsky); return pix[0]+hdr["1CRPX5"]-1.0,pix[1]+hdr["2CRPX5"]-1.0
def fit_gauss(img,tx,ty):
    yy,xx=np.mgrid[0:5,0:5]; x=xx.ravel().astype(float); y=yy.ravel().astype(float); v=img.ravel()
    ok=np.isfinite(v); x,y,v=x[ok],y[ok],v[ok]
    if len(v)<15 or v.max()<=0: return None
    def resid(p):
        amp,x0,y0,sig,c=p; return amp*np.exp(-((x-x0)**2+(y-y0)**2)/(2*sig**2))+c-v
    try:
        sol=least_squares(resid,[v.max(),tx,ty,0.8,0.0],bounds=([0,-1,-1,0.3,-np.inf],[np.inf,5,5,2.5,np.inf]))
        amp,x0,y0,sig,c=sol.x; noise=1.4826*np.median(np.abs(sol.fun-np.median(sol.fun)))+1e-12
        return dict(amp=float(amp),sigma=float(sig),offset_px=float(np.hypot(x0-tx,y0-ty)),amp_snr=float(amp/noise))
    except Exception: return None
def one(r,shift=0.0):
    P=float(r.period_d); t0=float(r.t0_btjd)+shift*P; q=float(r.duration_d)/P
    secs=sectors_for(r.ra_deg,r.dec_deg)[:3]; diffs=[];used=[]
    for sec in secs:
        got=fetch(r.ra_deg,r.dec_deg,sec)
        if got is None: continue
        t,flux,qual,hdr=got; ok=np.isfinite(t)&(qual==0)
        phase=((t-t0)/P)%1.0; dd=np.abs((phase+0.5)%1.0-0.5)
        inn=ok&(dd<0.5*q); out=ok&(dd>1.5*q)&(dd<0.45)
        if inn.sum()<3 or out.sum()<30: continue
        fin=np.nanmedian(flux[inn],axis=0); fout=np.nanmedian(flux[out],axis=0); scale=np.nansum(fout)
        if not np.isfinite(scale) or scale<=0: continue
        tx,ty=target_pixel(hdr,r.ra_deg,r.dec_deg); diffs.append(((fout-fin)/scale,tx,ty)); used.append(sec)
    verdict='NO-RESULT'; off=np.nan; snr=np.nan; sig=np.nan
    if diffs:
        fits_=[fit_gauss(img,tx,ty) for img,tx,ty in diffs]; fits_=[f for f in fits_ if f]
        if fits_:
            off=float(np.median([f['offset_px'] for f in fits_])); snr=float(np.median([f['amp_snr'] for f in fits_])); sig=float(np.median([f['sigma'] for f in fits_]))
            verdict='PSF-CLEAN' if (off<0.35 and snr>=2.5) else ('PSF-OFFSET-FLAG' if (off>=0.35 and snr>=2.5) else 'INCONCLUSIVE')
    return dict(tic=int(r.tic),stratum=r.stratum,group=r.group,sectors_tried=len(secs),sectors_used=len(used),
                sectors=';'.join(map(str,used)),psf_verdict=verdict,offset_px=off,amp_snr=snr,sigma_px=sig)
os.makedirs('./daytona_work/out',exist_ok=True)
for name,shift in [('psf',0.0),('psf_shift',0.25)]:
    rows=[]
    with ThreadPoolExecutor(max_workers=8) as ex:
        for f in as_completed([ex.submit(one,r,shift) for _,r in sel.iterrows()]):
            row=f.result(); rows.append(row); print(name,row,flush=True)
    pd.DataFrame(rows).to_csv(f'./daytona_work/out/{name}.csv',index=False)
    print(name); print(pd.DataFrame(rows).groupby(['group','psf_verdict']).size())
