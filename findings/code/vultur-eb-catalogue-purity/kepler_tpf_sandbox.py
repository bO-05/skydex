import warnings, os
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor, as_completed

def diff_centroid(tpf, period, bjd0, dur, shift=0.0):
    t=np.asarray(tpf.time.value,float); cube=np.asarray(tpf.flux.value,float)
    ph=((t-bjd0)/period+0.5+shift)%1.0-0.5
    half=max(dur/period/2,0.01)
    inn=np.abs(ph)<half
    out=(np.abs(ph)>3*half)&(np.abs(ph-0.5)>3*half)&(np.abs(ph+0.5)>3*half)
    if inn.sum()<3 or out.sum()<50: return dict(n_in_tpf=int(inn.sum()))
    med_out=np.nanmedian(cube[out],axis=0); med_in=np.nanmedian(cube[inn],axis=0)
    diff=med_out-med_in
    mad=np.nanmedian(np.abs(diff-np.nanmedian(diff)))*1.4826
    snr=float(np.nanmax(diff)/mad) if mad>0 else np.nan
    # target pixel from WCS + catalogue target coords on the TPF
    tx=ty=np.nan
    try:
        from astropy.coordinates import SkyCoord
        import astropy.units as u
        coord=SkyCoord(tpf.ra*u.deg, tpf.dec*u.deg)
        px,py=tpf.wcs.world_to_pixel(coord)
        tx,ty=float(px),float(py)
    except Exception as e:
        pass
    w=np.clip(diff-2*mad,0,None); w[~np.isfinite(w)]=0
    yy,xx=np.mgrid[0:diff.shape[0],0:diff.shape[1]]
    if w.sum()>0:
        cx=float((w*xx).sum()/w.sum()); cy=float((w*yy).sum()/w.sum())
    else:
        cy,cx=np.unravel_index(np.nanargmax(diff),diff.shape); cx,cy=float(cx),float(cy)
    by,bx=np.unravel_index(np.nanargmax(med_out),med_out.shape)
    return dict(n_in_tpf=int(inn.sum()),diff_snr=snr,diff_cx=cx,diff_cy=cy,
        target_x=tx,target_y=ty,bright_x=int(bx),bright_y=int(by),
        offset_target_px=float(np.hypot(cx-tx,cy-ty)) if np.isfinite(tx) else np.nan,
        offset_bright_px=float(np.hypot(cx-bx,cy-by)),
        shape=f"{diff.shape[0]}x{diff.shape[1]}")

def process(row):
    kic=int(row["kic"]); res=dict(kic=kic,tpf_status="")
    try:
        import lightkurve as lk
        q=int(str(row["quarter"]).split()[-1])
        ts=lk.search_targetpixelfile(f"KIC {kic}",mission="Kepler",cadence="long",quarter=q)
        if len(ts)==0: res["tpf_status"]="no TPF"; return res
        tpf=ts[0].download(download_dir="./work/cache")
        res.update(diff_centroid(tpf,float(row["cat_period"]),float(row["bjd0_bkjd"]),float(row["bls_duration_d"])))
        ds=diff_centroid(tpf,float(row["cat_period"]),float(row["bjd0_bkjd"]),float(row["bls_duration_d"]),shift=0.25)
        res["shift_offset_target_px"]=ds.get("offset_target_px"); res["shift_snr"]=ds.get("diff_snr")
        res["tpf_status"]="ok"
    except Exception as e:
        res["tpf_status"]=f"error: {type(e).__name__}: {str(e)[:140]}"
    return res

if __name__=="__main__":
    samp=pd.read_csv('./work/credible2.csv')
    os.makedirs('./work/out',exist_ok=True); os.makedirs('./work/cache',exist_ok=True)
    rows=[]
    with ProcessPoolExecutor(max_workers=12) as ex:
        for f in as_completed([ex.submit(process,r.to_dict()) for _,r in samp.iterrows()]):
            r=f.result(); rows.append(r); print(r['kic'],r['tpf_status'],r.get('offset_target_px'),flush=True)
            pd.DataFrame(rows).to_csv('./work/out/tpf2_cloud.csv',index=False)
    print('done',len(rows))
