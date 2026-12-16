#!/usr/bin/env python3
"""OGLE bulge EB purity/localisation audit. Gates frozen in GATES.md
before sampling (2026-12-14). Machinery identical to asassn_purity."""
import os,sys,json,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
BASE="."; OUT=f"{BASE}/results/ogle_purity"
os.makedirs(OUT,exist_ok=True); os.makedirs(f"{OUT}/qlp_cache",exist_ok=True)
import importlib.util
spec=importlib.util.spec_from_file_location("kaudit",f"{BASE}/results/kostov_purity/audit.py")
ka=importlib.util.module_from_spec(spec); spec.loader.exec_module(ka)
ka.OUT=OUT

def imag_bin(m):
    return "<14" if m<14 else ("14-15" if m<15 else "15-16")

def stage_sample():
    d=pd.read_csv(f"{OUT}/population.csv")
    from astropy.coordinates import SkyCoord
    import astropy.units as u
    c=SkyCoord(d.RAJ2000.astype(str),d.DEJ2000.astype(str),unit=(u.hourangle,u.deg))
    d["ra_deg"]=c.ra.deg; d["dec_deg"]=c.dec.deg
    d["imag_bin"]=d.Imag.map(imag_bin)
    d["stratum"]=d.Type+"|"+d.imag_bin
    rng=np.random.default_rng(20261214); rows=[]; pop={}
    for strat,sub in sorted(d.groupby("stratum")):
        pop[strat]=int(len(sub))
        s=sub.sample(n=min(50,len(sub)),random_state=int(rng.integers(1e9))).copy()
        s["group"]="ogle"; rows.append(s)
    samp=pd.concat(rows,ignore_index=True)
    samp=pd.DataFrame(dict(name=samp.Star,ra_deg=samp.ra_deg,dec_deg=samp.dec_deg,
        type=samp.Type,cat_period_d=samp.Porb,imag=samp.Imag,vmag=samp.Vmag,
        depth_mag=samp.Depth,depth2_mag=samp.Depth2,imag_bin=samp.imag_bin,
        stratum=samp.stratum,group=samp.group))
    prsa=pd.read_csv(f"{BASE}/results/prsa_sweep/prsa2022.csv")
    prsa=prsa[(prsa.Per>=0.25)&(prsa.Per<=12)]
    ctrl=prsa.sample(n=30,random_state=20261215).copy()
    ctrl=pd.DataFrame(dict(name="TIC"+ctrl.TIC.astype(str),ra_deg=ctrl.RAJ2000,dec_deg=ctrl.DEJ2000,
        type="Prsa",cat_period_d=ctrl.Per,imag=np.nan,vmag=np.nan,depth_mag=np.nan,
        depth2_mag=np.nan,imag_bin="control",stratum="prsa-control",group="prsa-control"))
    allr=pd.concat([samp,ctrl],ignore_index=True)
    allr.insert(0,"tic",np.arange(1,len(allr)+1))
    allr["tmag"]=allr.imag
    allr.to_csv(f"{OUT}/sample.csv",index=False)
    json.dump({"catalogue_total_ecl_ident":450598,"auditable_total":int(len(d)),
               "population_by_stratum":pop,"prsa_pool":int(len(prsa))},
              open(f"{OUT}/population.json","w"),indent=1)
    print(pop,"auditable",len(d),"sample",len(allr),flush=True)

def stage_catalogue():
    sys.path.insert(0,BASE)
    from vizier_http import cone_query
    from concurrent.futures import ThreadPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv")
    path=f"{OUT}/catalogue.csv"; done=set()
    if os.path.exists(path): done=set(pd.read_csv(path).tic.astype(int))
    def seps(tab,ra,dec):
        dra=(np.asarray(tab["RAJ2000"],float)-ra)*np.cos(np.radians(dec))
        ddec=np.asarray(tab["DEJ2000"],float)-dec
        return np.hypot(dra,ddec)*3600
    def q(r):
        out=dict(tic=int(r.tic),vsx_sep_arcsec=np.nan,vsx_name="",vsx_type="",
                 vsx_period_d="",vsx_shuffle_sep_arcsec=np.nan,
                 asassn_sep_arcsec=np.nan,asassn_name="",asassn_type="",asassn_period_d="")
        try:
            tab=cone_query("B/vsx/vsx","Name,Type,Period,RAJ2000,DEJ2000",r.ra_deg,r.dec_deg,21.0,pace=0.1)
            if len(tab):
                ss=seps(tab,r.ra_deg,r.dec_deg); j=int(np.argmin(ss))
                out.update(vsx_sep_arcsec=float(ss[j]),vsx_name=str(tab["Name"][j]),
                           vsx_type=str(tab["Type"][j]),vsx_period_d=str(tab["Period"][j]))
            tab2=cone_query("B/vsx/vsx","Name,Type,Period,RAJ2000,DEJ2000",(r.ra_deg+1)%360,r.dec_deg,21.0,pace=0.1)
            if len(tab2): out["vsx_shuffle_sep_arcsec"]=float(np.min(seps(tab2,(r.ra_deg+1)%360,r.dec_deg)))
            tab3=cone_query("II/366","ASASSN-V,Type,Per,RAJ2000,DEJ2000",r.ra_deg,r.dec_deg,21.0,pace=0.1)
            if len(tab3):
                ss=seps(tab3,r.ra_deg,r.dec_deg); j=int(np.argmin(ss))
                out.update(asassn_sep_arcsec=float(ss[j]),asassn_name=str(tab3["ASASSN-V"][j]),
                           asassn_type=str(tab3["Type"][j]),asassn_period_d=str(tab3["Per"][j]))
        except Exception as e: out["vsx_name"]=f"ERROR {e}"[:120]
        return out
    todo=[r for _,r in samp.iterrows() if int(r.tic) not in done]
    print("catalogue todo",len(todo),flush=True)
    with ThreadPoolExecutor(max_workers=6) as ex:
        for f in as_completed([ex.submit(q,r) for r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["vsx_sep_arcsec"],r["asassn_sep_arcsec"],flush=True)
    prsa=pd.read_csv(f"{BASE}/results/prsa_sweep/prsa2022.csv")
    idx,sep=ka.match(samp.ra_deg,samp.dec_deg,prsa.RAJ2000,prsa.DEJ2000)
    samp["prsa_sep_arcsec"]=sep
    samp[["tic","prsa_sep_arcsec"]].to_csv(f"{OUT}/prsa_match.csv",index=False)
    print("prsa within21",int(np.isfinite(sep).sum()),"within3",int((sep<=3).sum()),flush=True)

def stage_injection():
    samp=pd.read_csv(f"{OUT}/sample.csv"); bls=pd.read_csv(f"{OUT}/bls_cloud.csv")
    ok=bls[(bls.status=="ok")&(bls.group=="ogle")].merge(
        samp[["tic","stratum"]],on="tic",suffixes=("","_s"))
    rng=np.random.default_rng(20261215); rows=[]
    for strat,sub in ok.groupby("stratum_s"):
        for _,r in sub.head(6).iterrows():
            d=np.load(f"{OUT}/qlp_cache/lc_{int(r.tic)}.npz"); t,y=d["t"],d["y"].copy()
            for depth in (0.003,0.01,0.03):
                period=float(rng.uniform(0.5,8.0)); t0=float(t[0]+rng.uniform(0,period)); dur=0.1
                ph=((t-t0)/period+0.5)%1.0-0.5; inn=np.abs(ph)<dur/period/2
                y2=y.copy(); y2[inn]*=(1-depth)
                m=ka.bls_measure(t,y2,ngrid=8000)
                rec=bool(m["credible"] and abs(m["period_d"]-period)/period<0.01)
                rows.append(dict(tic=int(r.tic),stratum=strat,inj_depth=depth,inj_period_d=period,
                                 recovered=rec,credible=m["credible"],
                                 meas_period_d=m["period_d"],meas_depth_ppm=m["depth_ppm"]))
                print(rows[-1],flush=True)
    pd.DataFrame(rows).to_csv(f"{OUT}/injection.csv",index=False)

def stage_psf_targets():
    samp=pd.read_csv(f"{OUT}/sample.csv"); bls=pd.read_csv(f"{OUT}/bls_cloud.csv")
    v=pd.read_csv(f"{OUT}/period_gate2.csv")
    d=samp.merge(bls,on=["tic","stratum","group"],suffixes=("","_b")).merge(v,on="tic",suffixes=("","_v"))
    d["pmatch"]=[any(abs(r.period_d-r.cat_period_d*m)/(r.cat_period_d*m)<0.01
                     for m in (0.5,1,2)) if pd.notna(r.period_d) else False
                 for _,r in d.iterrows()]
    d["sh_max"]=d[["shuffle1_depth_ppm","shuffle2_depth_ppm"]].max(axis=1)
    d["depth_ratio"]=d.v3_depth_ppm/d.sh_max
    d["credible_amended"]=d.credible_v3.fillna(False).astype(bool)&(d.pmatch|(d.depth_ratio>1.5))
    cred=d[(d.status=="ok")&(d.credible_amended)]
    targets=pd.DataFrame(dict(tic=cred.tic,name=cred.name,ra_deg=cred.ra_deg,dec_deg=cred.dec_deg,
        stratum=cred.stratum,group=cred.group,period_d=cred.v3_period_d,
        duration_d=cred.v3_duration_d,t0_btjd=cred.v3_t0_btjd))
    targets.to_csv(f"{OUT}/targets.csv",index=False)
    print(targets.groupby(["group","stratum"]).size(),"total",len(targets),flush=True)

if __name__=="__main__":
    stage=sys.argv[1]
    {"sample":stage_sample,"catalogue":stage_catalogue,
     "injection":stage_injection,"psf_targets":stage_psf_targets}[stage]()
