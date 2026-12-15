#!/usr/bin/env python3
"""Kostov unvetted-list stratified purity audit. FROZEN GATES (2026-12-13, before sampling):
Strata Tmag: <=10, 10-12, 12-13, 13-14, 14-15, >15. Sample 50/stratum, seed 20261213.
Controls: 50 Kostov table3 validated EBs (random, seed+1), shuffle positions +1deg RA catalogue control.
QLP one sector (first listed), flatten 201/2, BLS P 0.25-12d 20000 log grid, dur 0.03/0.06/0.12/0.2d.
Credible eclipse: depth>1000ppm AND depth>3*phase-control-max AND depth>5*depth_err AND n_in>=10.
Catalogue: VSX bulk + IJspeert bulk 21" (3" flagged), ASAS-SN II/366 cone 21".
PSF: credible subset up to 36 (stratified round-robin), psf_core, gate as psf_confirm.
Injection: 36 lightcurves (6/stratum from sample), depths 0.3/1/3%, P random 0.5-8d, dur 0.1d, same credible gate (BLS 8000 grid).
Purity = credible fraction per stratum, Wilson 95% CI; population-weighted overall.
"""
import os, sys, json, warnings, re
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
BASE="."; OUT=f"{BASE}/results/kostov_purity"
os.makedirs(OUT,exist_ok=True); os.makedirs(f"{OUT}/qlp_cache",exist_ok=True)
BINS=[(-99,10,"<=10"),(10,12,"10-12"),(12,13,"12-13"),(13,14,"13-14"),(14,15,"14-15"),(15,99,">15")]
def load_tsv(path,usecols=None):
    d=pd.read_csv(path,sep="\t",comment="#",dtype=str,usecols=usecols,engine="c",on_bad_lines="skip")
    d.columns=[c.strip() for c in d.columns]; d=d.iloc[2:].reset_index(drop=True)
    for c in d.columns:
        if d[c].dtype==object: d[c]=d[c].str.strip()
    return d
def unit(ra,dec):
    ra,dec=np.radians(np.asarray(ra,float)),np.radians(np.asarray(dec,float))
    return np.column_stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)])
def match(ra,dec,cra,cdec,radius=21.0):
    tree=cKDTree(unit(cra,cdec)); chord=2*np.sin(np.radians(radius/3600)/2)
    dist,idx=tree.query(unit(ra,dec),k=1,distance_upper_bound=chord,workers=-1)
    sep=np.degrees(2*np.arcsin(np.clip(dist/2,0,1)))*3600
    idx=np.where(np.isfinite(dist),idx,-1)
    return idx,np.where(idx>=0,sep,np.nan)

def stage_sample():
    k2=load_tsv(f"{BASE}/results/kostov_mining/catalogues/kostov_table2_tmag.tsv")
    for c in ["TIC","RAJ2000","DEJ2000","Tmag"]: k2[c]=pd.to_numeric(k2[c],errors="coerce")
    k2=k2.dropna().drop_duplicates("TIC").reset_index(drop=True)
    rng=np.random.default_rng(20261213); rows=[]; pop={}
    for lo,hi,name in BINS:
        sub=k2[(k2.Tmag>lo)&(k2.Tmag<=hi)] if lo>-99 else k2[k2.Tmag<=hi]
        if name==">15": sub=k2[k2.Tmag>15]
        pop[name]=len(sub)
        s=sub.sample(n=50,random_state=int(rng.integers(1e9))).copy(); s["stratum"]=name; s["group"]="unvetted"; rows.append(s)
    samp=pd.concat(rows).rename(columns={"TIC":"tic","RAJ2000":"ra_deg","DEJ2000":"dec_deg","Tmag":"tmag"})
    k3=load_tsv(f"{BASE}/results/variable_mining/catalogues/kostov_table3.tsv")
    for c in ["TIC","RAJ2000","DEJ2000","Tmag","Per"]: k3[c]=pd.to_numeric(k3[c],errors="coerce")
    k3=k3.dropna(subset=["TIC","RAJ2000","DEJ2000","Tmag"]).drop_duplicates("TIC")
    ctrl=k3.sample(n=50,random_state=20261214).copy()
    ctrl=ctrl.rename(columns={"TIC":"tic","RAJ2000":"ra_deg","DEJ2000":"dec_deg","Tmag":"tmag","Per":"known_period_d"})
    ctrl["stratum"]="validated-control"; ctrl["group"]="validated"
    samp["known_period_d"]=np.nan
    allr=pd.concat([samp[["tic","ra_deg","dec_deg","tmag","stratum","group","known_period_d"]],
                    ctrl[["tic","ra_deg","dec_deg","tmag","stratum","group","known_period_d"]]],ignore_index=True)
    allr["tic"]=allr.tic.astype(np.int64)
    allr.to_csv(f"{OUT}/sample.csv",index=False)
    json.dump({"population_by_stratum":pop,"total":len(k2),"table3_rows":len(k3)},open(f"{OUT}/population.json","w"),indent=1)
    print(pop,"total",len(k2),"sample",len(allr),flush=True)

def stage_catalogue():
    # VSX bulk file OOMs this VM; cone queries instead (checkpointed)
    sys.path.insert(0,BASE)
    from vizier_http import cone_query
    from concurrent.futures import ThreadPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv")
    path=f"{OUT}/vsx_cone.csv"; done=set()
    if os.path.exists(path): done=set(pd.read_csv(path).tic.astype(int))
    def q(r):
        out=dict(tic=int(r.tic),vsx_sep_arcsec=np.nan,vsx_name="",vsx_type="",vsx_period_d="",vsx_shuffle_sep_arcsec=np.nan)
        try:
            def seps(tab,ra,dec):
                dra=(np.asarray(tab["RAJ2000"],float)-ra)*np.cos(np.radians(dec)); ddec=np.asarray(tab["DEJ2000"],float)-dec
                return np.hypot(dra,ddec)*3600
            tab=cone_query("B/vsx/vsx","Name,Type,Period,RAJ2000,DEJ2000",r.ra_deg,r.dec_deg,21.0,pace=0.1)
            if len(tab):
                ss=seps(tab,r.ra_deg,r.dec_deg); j=int(np.argmin(ss))
                out.update(vsx_sep_arcsec=float(ss[j]),vsx_name=str(tab["Name"][j]),
                           vsx_type=str(tab["Type"][j]),vsx_period_d=str(tab["Period"][j]))
            tab2=cone_query("B/vsx/vsx","Name,Type,Period,RAJ2000,DEJ2000",(r.ra_deg+1)%360,r.dec_deg,21.0,pace=0.1)
            if len(tab2): out["vsx_shuffle_sep_arcsec"]=float(np.min(seps(tab2,(r.ra_deg+1)%360,r.dec_deg)))
        except Exception as e:
            out["vsx_name"]=f"ERROR {e}"[:120]
        return out
    todo=[r for _,r in samp.iterrows() if int(r.tic) not in done]
    with ThreadPoolExecutor(max_workers=6) as ex:
        for f in as_completed([ex.submit(q,r) for r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["vsx_sep_arcsec"],r["vsx_type"],flush=True)
    samp=samp.merge(pd.read_csv(path),on="tic",how="left")
    ij=load_tsv(f"{BASE}/results/kostov_mining/catalogues/ijspeert_obaf_eb1.tsv",usecols=["TIC","RAJ2000","DEJ2000"])
    ij["TIC"]=pd.to_numeric(ij.TIC,errors="coerce"); ij["RAJ2000"]=pd.to_numeric(ij.RAJ2000,errors="coerce"); ij["DEJ2000"]=pd.to_numeric(ij.DEJ2000,errors="coerce")
    ij=ij.dropna().reset_index(drop=True)
    samp["ijspeert_tic_match"]=samp.tic.isin(set(ij.TIC.astype(np.int64)))
    idx3,sep3=match(samp.ra_deg,samp.dec_deg,ij.RAJ2000,ij.DEJ2000)
    samp["ijspeert_sep_arcsec"]=sep3
    samp.to_csv(f"{OUT}/catalogue.csv",index=False)
    print(samp.groupby("stratum").apply(lambda d: pd.Series({
        "n":len(d),"vsx21":d.vsx_sep_arcsec.notna().sum(),"vsx3":(d.vsx_sep_arcsec<=3).sum(),
        "shuffle21":d.vsx_shuffle_sep_arcsec.notna().sum(),"ijspeert":d.ijspeert_sep_arcsec.notna().sum()}),include_groups=False),flush=True)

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
        lc=search[0].download(download_dir=f"{OUT}/qlp_cache")
        lc=lc.remove_nans().normalize()
        try: lc=lc.flatten(window_length=201,polyorder=2,break_tolerance=5)
        except Exception: pass
        t=np.asarray(lc.time.value,float); y=np.asarray(lc.flux.value,float)
        ok=np.isfinite(t)&np.isfinite(y); t,y=t[ok],y[ok]
        med=np.median(y); mad=np.median(np.abs(y-med))*1.4826
        keep=(y<med+5*mad)&(y>med-0.6); t,y=t[keep],y[keep]
        res["n_points"]=len(t)
        if len(t)<500: res["status"]="too few"; return res
        np.savez_compressed(f"{OUT}/qlp_cache/lc_{tic}.npz",t=t,y=y)
        res.update(bls_measure(t,y)); res["status"]="ok"
    except Exception as e:
        res["status"]=f"error: {type(e).__name__}: {str(e)[:140]}"
    return res

def stage_bls():
    from concurrent.futures import ProcessPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv")
    path=f"{OUT}/bls.csv"; done=set()
    if os.path.exists(path):
        d=pd.read_csv(path); done=set(d.loc[d.status=="ok","tic"].astype(int))
    todo=[r for _,r in samp.iterrows() if int(r.tic) not in done]
    print("todo",len(todo),"done",len(done),flush=True)
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs={ex.submit(process,r.to_dict()):r.tic for r in todo}
        for f in as_completed(futs):
            r=f.result()
            pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["stratum"],r["status"],r.get("credible"),flush=True)

def stage_asassn():
    sys.path.insert(0,BASE)
    from vizier_http import cone_query
    from concurrent.futures import ThreadPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv"); path=f"{OUT}/asassn.csv"; done=set()
    if os.path.exists(path): done=set(pd.read_csv(path).tic.astype(int))
    def q(r):
        try:
            tab=cone_query("II/366","ASASSN-V,Type,Per,RAJ2000,DEJ2000",r.ra_deg,r.dec_deg,21.0,pace=0.2)
            if len(tab)==0: return dict(tic=int(r.tic),asassn_sep_arcsec=np.nan,asassn_name="",asassn_type="",asassn_period="")
            dra=(np.asarray(tab["RAJ2000"],float)-r.ra_deg)*np.cos(np.radians(r.dec_deg)); ddec=np.asarray(tab["DEJ2000"],float)-r.dec_deg
            ss=np.hypot(dra,ddec)*3600; j=int(np.argmin(ss))
            return dict(tic=int(r.tic),asassn_sep_arcsec=float(ss[j]),
                        asassn_name=str(tab["ASASSN-V"][j]),asassn_type=str(tab["Type"][j]),asassn_period=str(tab["Per"][j]))
        except Exception as e:
            return dict(tic=int(r.tic),asassn_sep_arcsec=np.nan,asassn_name=f"ERROR {e}"[:120],asassn_type="",asassn_period="")
    todo=[r for _,r in samp.iterrows() if int(r.tic) not in done]
    with ThreadPoolExecutor(max_workers=4) as ex:
        for f in as_completed([ex.submit(q,r) for r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r,flush=True)

def stage_injection():
    samp=pd.read_csv(f"{OUT}/sample.csv"); bls=pd.read_csv(f"{OUT}/bls_combined.csv")
    ok=bls[bls.status=="ok"]
    rng=np.random.default_rng(20261215); rows=[]
    for name in [b[2] for b in BINS]:
        sub=ok[ok.stratum==name].head(6)
        for _,r in sub.iterrows():
            d=np.load(f"{OUT}/qlp_cache/lc_{int(r.tic)}.npz"); t,y=d["t"],d["y"].copy()
            for depth in (0.003,0.01,0.03):
                period=float(rng.uniform(0.5,8.0)); t0=float(t[0]+rng.uniform(0,period)); dur=0.1
                ph=((t-t0)/period+0.5)%1.0-0.5; inn=np.abs(ph)<dur/period/2
                y2=y.copy(); y2[inn]*=(1-depth)
                m=bls_measure(t,y2,ngrid=8000)
                rec=bool(m["credible"] and abs(m["period_d"]-period)/period<0.01)
                rows.append(dict(tic=int(r.tic),stratum=name,inj_depth=depth,inj_period_d=period,
                                 recovered=rec,credible=m["credible"],meas_period_d=m["period_d"],meas_depth_ppm=m["depth_ppm"]))
                print(rows[-1],flush=True)
    pd.DataFrame(rows).to_csv(f"{OUT}/injection.csv",index=False)

def _psf_one(c):
    sys.path.insert(0,f"{BASE}/results/psf_confirm"); sys.path.insert(0,f"{BASE}/results/stacked_recheck_all")
    from psf_core import process as psf_process
    try: row,_=psf_process(c)
    except Exception as e: row=dict(tic=c["tic"],verdict="ERROR",note=f"{type(e).__name__}: {e}"[:200])
    row["stratum"]=c["group"]; return row

def stage_psf():
    from concurrent.futures import ProcessPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv").set_index("tic"); bls=pd.read_csv(f"{OUT}/bls_combined.csv")
    cred=bls[(bls.status=="ok")&(bls.credible==True)&(bls.group=="unvetted")].copy()
    cred["rank"]=cred.groupby("stratum").cumcount(); cred=cred.sort_values(["rank","stratum"]).head(36)
    path=f"{OUT}/psf.csv"; done=set()
    if os.path.exists(path): done=set(pd.read_csv(path).tic.astype(int))
    targets=[]
    for _,r in cred.iterrows():
        tic=int(r.tic)
        if tic in done: continue
        sec=int(re.search(r"(\d+)",str(r.sector)).group(1))
        targets.append(dict(tic=tic,batch="kostov_purity",group=str(r.stratum),mode="periodic",
               ra=float(samp.loc[tic,"ra_deg"]),dec=float(samp.loc[tic,"dec_deg"]),disc_sector=sec,
               period_d=float(r.period_d),duration_d=float(r.duration_d),t0=float(r.t0_btjd),
               orig_verdict="",orig_offset_px=np.nan))
    print("psf todo",len(targets),flush=True)
    with ProcessPoolExecutor(max_workers=6) as ex:
        for f in as_completed([ex.submit(_psf_one,c) for c in targets]):
            row=f.result()
            pd.DataFrame([row]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(row["tic"],row.get("stratum"),row.get("verdict"),row.get("psf_verdict"),row.get("psf_offset_px"),flush=True)

def process_tesscut(row):
    """Faint strata have no QLP HLSP. TESSCut 5x5, first sector, 3x3 aperture
    minus outer-ring background, 30-min bins, savgol detrend, same BLS gate."""
    import io, zipfile, requests
    from astropy.io import fits
    from scipy.signal import savgol_filter
    tic=int(row["tic"]); res=dict(tic=tic,stratum=row["stratum"],group=row["group"],tmag=row["tmag"],status="",sector="",n_points=0,method="tesscut")
    try:
        r=requests.get("https://mast.stsci.edu/tesscut/api/v0.1/sector",params={"ra":row["ra_deg"],"dec":row["dec_deg"]},timeout=60)
        secs=sorted(int(s["sector"]) for s in r.json()["results"])
        if not secs: res["status"]="no sector"; return res
        sector=secs[0]; res["sector"]=f"TESS Sector {sector}"
        for attempt in range(3):
            r=requests.get("https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
                params={"ra":row["ra_deg"],"dec":row["dec_deg"],"y":5,"x":5,"sector":sector},timeout=60)
            if r.status_code==200 and len(r.content)>10000: break
        else:
            res["status"]="astrocut failed"; return res
        z=zipfile.ZipFile(io.BytesIO(r.content))
        with fits.open(io.BytesIO(z.read(z.namelist()[0]))) as h:
            d=h[1].data; t=np.asarray(d["TIME"],float); flux=np.asarray(d["FLUX"],float); q=np.asarray(d["QUALITY"],int)
        ok=np.isfinite(t)&(q==0); t,flux=t[ok],flux[ok]
        ap=np.nansum(flux[:,1:4,1:4],axis=(1,2))
        ring=np.concatenate([flux[:,0,:],flux[:,-1,:],flux[:,1:-1,0],flux[:,1:-1,-1]],axis=1)
        bg=np.nanmedian(ring,axis=1)*9
        y=ap-bg
        ok=np.isfinite(y)&(y>0); t,y=t[ok],y[ok]
        # 30-min bins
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
        np.savez_compressed(f"{OUT}/qlp_cache/lc_{tic}.npz",t=tb,y=yb)
        res.update(bls_measure(tb,yb)); res["status"]="ok"
    except Exception as e:
        res["status"]=f"error: {type(e).__name__}: {str(e)[:140]}"
    return res

def stage_tesscut():
    from concurrent.futures import ProcessPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv"); bls=pd.read_csv(f"{OUT}/bls_combined.csv")
    noqlp=set(bls.loc[bls.status=="no QLP","tic"].astype(int))
    path=f"{OUT}/bls_tesscut.csv"; done=set()
    if os.path.exists(path):
        d=pd.read_csv(path); done=set(d.loc[d.status=="ok","tic"].astype(int))
    todo=[r for _,r in samp.iterrows() if int(r.tic) in noqlp and int(r.tic) not in done]
    print("tesscut todo",len(todo),flush=True)
    with ProcessPoolExecutor(max_workers=6) as ex:
        for f in as_completed([ex.submit(process_tesscut,r.to_dict()) for r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["stratum"],r["status"],r.get("credible"),flush=True)

if __name__=="__main__":
    stage=sys.argv[1]
    {"sample":stage_sample,"catalogue":stage_catalogue,"bls":stage_bls,"asassn":stage_asassn,
     "injection":stage_injection,"psf":stage_psf,"tesscut":stage_tesscut}[stage]()
