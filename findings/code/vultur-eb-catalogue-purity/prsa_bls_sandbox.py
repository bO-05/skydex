import warnings,os
warnings.filterwarnings('ignore')
import numpy as np,pandas as pd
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
    tic=int(row["tic"]); res=dict(tic=tic,stratum=row["stratum"],group=row["group"],tmag=row["tmag"],status="",sector="",n_points=0)
    try:
        import lightkurve as lk
        search=lk.search_lightcurve(f"TIC {tic}",author="QLP")
        if len(search)==0: res["status"]="no QLP"; return res
        res["sector"]=str(search.table["mission"][0])
        lc=search[0].download(download_dir="./daytona_work/qlp_cache")
        lc=lc.remove_nans().normalize()
        try: lc=lc.flatten(window_length=201,polyorder=2,break_tolerance=5)
        except Exception: pass
        t=np.asarray(lc.time.value,float); y=np.asarray(lc.flux.value,float)
        ok=np.isfinite(t)&np.isfinite(y); t,y=t[ok],y[ok]
        med=np.median(y); mad=np.median(np.abs(y-med))*1.4826
        keep=(y<med+5*mad)&(y>med-0.6); t,y=t[keep],y[keep]
        res["n_points"]=len(t)
        if len(t)<500: res["status"]="too few"; return res
        res.update(bls_measure(t,y)); res["status"]="ok"
    except Exception as e:
        res["status"]=f"error: {type(e).__name__}: {str(e)[:140]}"
    return res
if __name__=="__main__":
    samp=pd.read_csv('./daytona_work/sample.csv').drop_duplicates('tic')
    os.makedirs('./daytona_work/out',exist_ok=True); os.makedirs('./daytona_work/qlp_cache',exist_ok=True)
    rows=[]
    with ProcessPoolExecutor(max_workers=16) as ex:
        for f in as_completed([ex.submit(process,r.to_dict()) for _,r in samp.iterrows()]):
            r=f.result(); rows.append(r); print(r['tic'],r['status'],r.get('credible'),flush=True)
            pd.DataFrame(rows).to_csv('./daytona_work/out/bls_cloud.csv',index=False)
    print('done',len(rows))
