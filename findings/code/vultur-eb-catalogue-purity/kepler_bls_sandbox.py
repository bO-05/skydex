import warnings, os
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor, as_completed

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
    sec,_=box_depth(t,y,period,t0,dur,0.5)
    depth_ppm=depth*1e6
    credible=bool(depth_ppm>1000 and depth_ppm>3*cmax and depth_ppm>5*derr and n_in>=10)
    return dict(bls_period_d=period,bls_duration_d=dur,bls_t0=t0,depth_ppm=depth_ppm,
        depth_err_ppm=derr,n_in_eclipse=n_in,control_max_ppm=cmax,
        secondary_ppm=sec*1e6,credible=credible)

def diff_centroid(tpf, period, bjd0, dur, shift=0.0):
    t=np.asarray(tpf.time.value,float)
    cube=np.asarray(tpf.flux.value,float)
    ph=((t-(bjd0-4833.0))/period+0.5+shift)%1.0-0.5
    half=max(dur/period/2, 0.01)
    inn=np.abs(ph)<half
    out=(np.abs(ph)>3*half)&(np.abs(ph-0.5)>3*half)&(np.abs(ph+0.5)>3*half)
    if inn.sum()<3 or out.sum()<50: return dict(n_in_tpf=int(inn.sum()))
    med_out=np.nanmedian(cube[out],axis=0); med_in=np.nanmedian(cube[inn],axis=0)
    diff=med_out-med_in
    mad=np.nanmedian(np.abs(diff-np.nanmedian(diff)))*1.4826
    snr=float(np.nanmax(diff)/mad) if mad>0 else np.nan
    w=np.clip(diff-2*mad,0,None); w[~np.isfinite(w)]=0
    if w.sum()<=0: return dict(n_in_tpf=int(inn.sum()),diff_snr=snr)
    yy,xx=np.mgrid[0:diff.shape[0],0:diff.shape[1]]
    cx=float((w*xx).sum()/w.sum()); cy=float((w*yy).sum()/w.sum())
    by,bx=np.unravel_index(np.nanargmax(med_out),med_out.shape)
    return dict(n_in_tpf=int(inn.sum()),diff_snr=snr,centroid_offset_px=float(np.hypot(cx-bx,cy-by)),
                bright_x=int(bx),bright_y=int(by),diff_cx=cx,diff_cy=cy)

def process(row):
    kic=int(row["kic"])
    res=dict(kic=kic,stratum=row["stratum"],cat_period=row["period"],morph=row["morph"],
             kmag=row["kmag"],status="",quarter="",n_points=0)
    try:
        import lightkurve as lk
        search=lk.search_lightcurve(f"KIC {kic}",mission="Kepler",cadence="long")
        if len(search)==0: res["status"]="no LC"; return res
        missions=[str(m) for m in search.table["mission"]]
        idx=None
        for i,m in enumerate(missions):
            q=m.split()[-1]
            if q.isdigit() and int(q)>=2: idx=i; res["quarter"]=m; break
        if idx is None: idx=0; res["quarter"]=missions[0]
        lc=search[idx].download(download_dir="./work/cache")
        lc=lc.remove_nans().normalize()
        try: lc=lc.flatten(window_length=401,polyorder=2,break_tolerance=5)
        except Exception: pass
        t=np.asarray(lc.time.value,float); y=np.asarray(lc.flux.value,float)
        ok=np.isfinite(t)&np.isfinite(y); t,y=t[ok],y[ok]
        med=np.median(y); mad=np.median(np.abs(y-med))*1.4826
        keep=(y<med+5*mad)&(y>med-0.6); t,y=t[keep],y[keep]
        res["n_points"]=len(t)
        if len(t)<500: res["status"]="too few"; return res
        res.update(bls_measure(t,y)); res["status"]="ok"
        if res["credible"]:
            try:
                q=int(res["quarter"].split()[-1])
                ts=lk.search_targetpixelfile(f"KIC {kic}",mission="Kepler",cadence="long",quarter=q)
                if len(ts)==0: res["tpf_status"]="no TPF"
                else:
                    tpf=ts[0].download(download_dir="./work/cache")
                    d=diff_centroid(tpf,float(row["period"]),float(row["bjd0"]),res["bls_duration_d"])
                    res.update({k:v for k,v in d.items()})
                    ds=diff_centroid(tpf,float(row["period"]),float(row["bjd0"]),res["bls_duration_d"],shift=0.25)
                    res["shift_offset_px"]=ds.get("centroid_offset_px"); res["shift_snr"]=ds.get("diff_snr")
                    res["tpf_status"]="ok"
            except Exception as e:
                res["tpf_status"]=f"error: {type(e).__name__}: {str(e)[:120]}"
    except Exception as e:
        res["status"]=f"error: {type(e).__name__}: {str(e)[:140]}"
    return res

if __name__=="__main__":
    samp=pd.read_csv('./work/sample.csv').drop_duplicates('kic')
    os.makedirs('./work/out',exist_ok=True); os.makedirs('./work/cache',exist_ok=True)
    rows=[]
    with ProcessPoolExecutor(max_workers=12) as ex:
        for f in as_completed([ex.submit(process,r.to_dict()) for _,r in samp.iterrows()]):
            r=f.result(); rows.append(r); print(r['kic'],r['status'],r.get('credible'),r.get('centroid_offset_px'),flush=True)
            pd.DataFrame(rows).to_csv('./work/out/kepler_cloud.csv',index=False)
    print('done',len(rows))
