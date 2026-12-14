import warnings,io,zipfile,time,os
warnings.filterwarnings('ignore')
import numpy as np,pandas as pd,requests
from astropy.io import fits
from scipy.signal import savgol_filter
from concurrent.futures import ProcessPoolExecutor,as_completed

def box_depth(t,y,period,t0,dur,shift=0.0):
    ph=((t-t0)/period+0.5+shift)%1.0-0.5; half=dur/period/2
    inn=np.abs(ph)<half; out=(np.abs(ph)>2*half)&(np.abs(ph)<0.4)
    if inn.sum()<5 or out.sum()<50: return np.nan,int(inn.sum())
    return float(np.median(y[out])-np.median(y[inn])),int(inn.sum())

def bls_measure(t,y,ngrid=20000):
    from astropy.timeseries import BoxLeastSquares
    bls=BoxLeastSquares(t,y)
    grid=np.exp(np.linspace(np.log(0.25),np.log(12.0),ngrid))
    power=bls.power(grid,[0.03,0.06,0.12,0.2]); i=int(np.argmax(power.power))
    period,dur,t0=float(power.period[i]),float(power.duration[i]),float(power.transit_time[i])
    depth,n_in=box_depth(t,y,period,t0,dur)
    ph=((t-t0)/period+0.5)%1.0-0.5; out=np.abs(ph)>dur/period
    scatter=np.median(np.abs(y[out]-np.median(y[out])))*1.4826
    derr=float(scatter/np.sqrt(max(n_in,1))*1e6)
    controls=[box_depth(t,y,period,t0,dur,s)[0] for s in (0.25,0.5,0.75)]
    cmax=float(np.nanmax(np.abs(controls))*1e6)
    d_odd,_=box_depth(t,y,2*period,t0,dur,0.0); d_even,_=box_depth(t,y,2*period,t0,dur,0.5)
    sec,_=box_depth(t,y,period,t0,dur,0.5)
    depth_ppm=depth*1e6
    credible=bool(depth_ppm>1000 and depth_ppm>3*cmax and depth_ppm>5*derr and n_in>=10)
    return dict(period_d=period,duration_d=dur,t0_btjd=t0,bls_power=float(power.power[i]),
        depth_ppm=depth_ppm,depth_err_ppm=derr,n_in_eclipse=n_in,control_max_ppm=cmax,
        odd_depth_ppm=d_odd*1e6,even_depth_ppm=d_even*1e6,secondary_ppm=sec*1e6,credible=credible)

def process(row):
    tic=int(row["tic"])
    res=dict(tic=tic,stratum=row["stratum"],group=row["group"],tmag=row["tmag"],
             status="",sector="",n_points=0,method="tesscut")
    try:
        secs=[]
        for attempt in range(6):
            try:
                r=requests.get("https://mast.stsci.edu/tesscut/api/v0.1/sector",
                               params={"ra":row["ra_deg"],"dec":row["dec_deg"]},timeout=60)
                secs=sorted(int(s["sector"]) for s in r.json()["results"]); break
            except Exception: time.sleep(5*(attempt+1))
        if not secs: res["status"]="no sector"; return res
        sector=secs[0]; res["sector"]=f"TESS Sector {sector}"
        for attempt in range(3):
            r=requests.get("https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
                params={"ra":row["ra_deg"],"dec":row["dec_deg"],"y":5,"x":5,"sector":sector},timeout=90)
            if r.status_code==200 and len(r.content)>10000: break
            time.sleep(3*(attempt+1))
        else:
            res["status"]="astrocut failed"; return res
        z=zipfile.ZipFile(io.BytesIO(r.content))
        with fits.open(io.BytesIO(z.read(z.namelist()[0]))) as h:
            d=h[1].data; t=np.asarray(d["TIME"],float); flux=np.asarray(d["FLUX"],float)
            q=np.asarray(d["QUALITY"],int)
        ok=np.isfinite(t)&(q==0); t,flux=t[ok],flux[ok]
        ap=np.nansum(flux[:,1:4,1:4],axis=(1,2))
        ring=np.concatenate([flux[:,0,:],flux[:,-1,:],flux[:,1:-1,0],flux[:,1:-1,-1]],axis=1)
        bg=np.nanmedian(ring,axis=1)*9
        scale=np.nanmedian(ap)
        y=1.0+(ap-bg)/scale
        ok=np.isfinite(y)&np.isfinite(ap); t,y=t[ok],y[ok]
        b=np.floor((t-t.min())/0.0208333).astype(int); nb=b.max()+1
        starts=np.searchsorted(b,np.arange(nb)); cnts=np.diff(np.append(starts,len(t))).astype(float)
        keep=cnts>0
        tb=np.add.reduceat(t,starts)[keep]/cnts[keep]; yb=np.add.reduceat(y,starts)[keep]/cnts[keep]
        yb=yb/np.median(yb)
        med=np.median(yb); mad=np.median(np.abs(yb-med))*1.4826
        keep=(yb<med+5*mad)&(yb>med-0.6); tb,yb=tb[keep],yb[keep]
        if len(yb)>201:
            trend=savgol_filter(yb,201,2); yb=yb/trend
        res["n_points"]=len(tb)
        if len(tb)<500: res["status"]="too few"; return res
        os.makedirs("./work/out/lc",exist_ok=True)
        np.savez_compressed(f"./work/out/lc/lc_{tic}.npz",t=tb,y=yb)
        res.update(bls_measure(tb,yb)); res["status"]="ok"
    except Exception as e:
        res["status"]=f"error: {type(e).__name__}: {str(e)[:140]}"
    return res

if __name__=="__main__":
    samp=pd.read_csv("./work/sample.csv")
    cols=["tic","stratum","group","tmag","status","sector","n_points","method",
          "period_d","duration_d","t0_btjd","bls_power","depth_ppm","depth_err_ppm",
          "n_in_eclipse","control_max_ppm","odd_depth_ppm","even_depth_ppm",
          "secondary_ppm","credible"]
    rows=[]
    with ProcessPoolExecutor(max_workers=8) as ex:
        futs={ex.submit(process,r.to_dict()):r.tic for _,r in samp.iterrows()}
        for f in as_completed(futs):
            r=f.result(); rows.append(r)
            print(r["tic"],r["stratum"],r["status"],r.get("credible"),flush=True)
    os.makedirs("./work/out",exist_ok=True)
    pd.DataFrame(rows).reindex(columns=cols).sort_values("tic").to_csv(
        "./work/out/bls_cloud.csv",index=False)
    print("done",len(rows),flush=True)
