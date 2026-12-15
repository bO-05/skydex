#!/usr/bin/env python3
"""ASAS-SN II/366 EA/EB/EW purity/localisation audit. Gates frozen in GATES.md
before sampling (2026-12-14). Machinery identical to kostov_purity /
ijspeert_purity: TESSCut aperture LC, BLS credible gate, PSF diff-image."""
import os,sys,json,warnings,glob
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
BASE="."; OUT=f"{BASE}/results/asassn_purity"
os.makedirs(OUT,exist_ok=True); os.makedirs(f"{OUT}/qlp_cache",exist_ok=True)
import importlib.util
spec=importlib.util.spec_from_file_location("kaudit",f"{BASE}/results/kostov_purity/audit.py")
ka=importlib.util.module_from_spec(spec); spec.loader.exec_module(ka)
ka.OUT=OUT

def prob_bin(p):
    return "<0.9" if p<0.9 else ("0.9-0.99" if p<=0.99 else ">0.99")

def stage_sample():
    d=pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f"{OUT}/pop_*.csv"))],ignore_index=True)
    d=d.rename(columns={"ASASSN-V":"name","RAJ2000":"ra_deg","DEJ2000":"dec_deg",
                        "Type":"type","Per":"cat_period_d","Vmag":"vmag","Prob":"prob"})
    elig=d[(d.cat_period_d>=0.25)&(d.cat_period_d<=12)].copy()
    elig["prob_bin"]=elig.prob.map(prob_bin)
    elig["stratum"]=elig.type+"|"+elig.prob_bin
    rng=np.random.default_rng(20261214); rows=[]; pop={}
    for strat,sub in sorted(elig.groupby("stratum")):
        pop[strat]=int(len(sub))
        s=sub.sample(n=40,random_state=int(rng.integers(1e9))).copy()
        s["group"]="asassn"; rows.append(s)
    samp=pd.concat(rows,ignore_index=True)
    prsa=pd.read_csv(f"{BASE}/results/prsa_sweep/prsa2022.csv")
    prsa=prsa[(prsa.Per>=0.25)&(prsa.Per<=12)]
    ctrl=prsa.sample(n=30,random_state=20261215).copy()
    ctrl=pd.DataFrame(dict(name="TIC"+ctrl.TIC.astype(str),ra_deg=ctrl.RAJ2000,dec_deg=ctrl.DEJ2000,
        type="Prsa",cat_period_d=ctrl.Per,vmag=np.nan,prob=np.nan,prob_bin="control",
        stratum="prsa-control",group="prsa-control"))
    allr=pd.concat([samp,ctrl],ignore_index=True)
    allr.insert(0,"tic",np.arange(1,len(allr)+1))  # dummy id for machinery/cache
    allr["tmag"]=allr.vmag
    cols=["tic","name","ra_deg","dec_deg","type","cat_period_d","vmag","prob","prob_bin","stratum","group","tmag"]
    allr[cols].to_csv(f"{OUT}/sample.csv",index=False)
    json.dump({"population_total":int(len(d)),"eligible_total":int(len(elig)),
               "population_by_stratum":pop,"prsa_pool":int(len(prsa))},
              open(f"{OUT}/population.json","w"),indent=1)
    print(pop,"eligible",len(elig),"sample",len(allr),flush=True)

def _proc(r): return ka.process_tesscut(r)

def stage_bls():
    from concurrent.futures import ProcessPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv")
    path=f"{OUT}/bls.csv"; done=set()
    if os.path.exists(path):
        dd=pd.read_csv(path); done=set(dd.loc[dd.status=="ok","tic"].astype(int))
    todo=[r for _,r in samp.iterrows() if int(r.tic) not in done]
    print("todo",len(todo),"done",len(done),flush=True)
    with ProcessPoolExecutor(max_workers=12,mp_context=__import__("multiprocessing").get_context("fork")) as ex:
        futs={ex.submit(_proc,r.to_dict()):r.tic for r in todo}
        cols=["tic","stratum","group","tmag","status","sector","n_points","method",
              "period_d","duration_d","t0_btjd","bls_power","depth_ppm","depth_err_ppm",
              "n_in_eclipse","control_max_ppm","odd_depth_ppm","even_depth_ppm",
              "secondary_ppm","credible"]
        for f in as_completed(futs):
            r=f.result()
            pd.DataFrame([r]).reindex(columns=cols).to_csv(
                path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["stratum"],r["status"],r.get("credible"),flush=True)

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
                 vsx_period_d="",vsx_shuffle_sep_arcsec=np.nan)
        try:
            tab=cone_query("B/vsx/vsx","Name,Type,Period,RAJ2000,DEJ2000",r.ra_deg,r.dec_deg,21.0,pace=0.1)
            if len(tab):
                ss=seps(tab,r.ra_deg,r.dec_deg); j=int(np.argmin(ss))
                out.update(vsx_sep_arcsec=float(ss[j]),vsx_name=str(tab["Name"][j]),
                           vsx_type=str(tab["Type"][j]),vsx_period_d=str(tab["Period"][j]))
            tab2=cone_query("B/vsx/vsx","Name,Type,Period,RAJ2000,DEJ2000",(r.ra_deg+1)%360,r.dec_deg,21.0,pace=0.1)
            if len(tab2): out["vsx_shuffle_sep_arcsec"]=float(np.min(seps(tab2,(r.ra_deg+1)%360,r.dec_deg)))
        except Exception as e: out["vsx_name"]=f"ERROR {e}"[:120]
        return out
    todo=[r for _,r in samp.iterrows() if int(r.tic) not in done]
    print("catalogue todo",len(todo),flush=True)
    with ThreadPoolExecutor(max_workers=6) as ex:
        for f in as_completed([ex.submit(q,r) for r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["vsx_sep_arcsec"],r["vsx_shuffle_sep_arcsec"],flush=True)
    # Prsa positional bulk match
    prsa=pd.read_csv(f"{BASE}/results/prsa_sweep/prsa2022.csv")
    idx,sep=ka.match(samp.ra_deg,samp.dec_deg,prsa.RAJ2000,prsa.DEJ2000)
    samp["prsa_sep_arcsec"]=sep
    samp[["tic","prsa_sep_arcsec"]].to_csv(f"{OUT}/prsa_match.csv",index=False)
    print("prsa within21",int(np.isfinite(sep).sum()),"within3",int((sep<=3).sum()),flush=True)

def stage_injection():
    samp=pd.read_csv(f"{OUT}/sample.csv"); bls=pd.read_csv(f"{OUT}/bls.csv")
    ok=bls[(bls.status=="ok")&(bls.group=="asassn")].merge(
        samp[["tic","stratum"]],on="tic",suffixes=("","_s"))
    rng=np.random.default_rng(20261215); rows=[]
    for strat,sub in ok.groupby("stratum_s"):
        for _,r in sub.head(4).iterrows():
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
    samp=pd.read_csv(f"{OUT}/sample.csv"); bls=pd.read_csv(f"{OUT}/bls.csv")
    cred=bls[(bls.status=="ok")&(bls.credible==True)].merge(
        samp[["tic","name","ra_deg","dec_deg","stratum","group"]],
        on="tic",suffixes=("","_s"))
    targets=pd.DataFrame(dict(tic=cred.tic,name=cred.name,ra_deg=cred.ra_deg,dec_deg=cred.dec_deg,
        stratum=cred.stratum_s,group=cred.group_s,period_d=cred.period_d,
        duration_d=cred.duration_d,t0_btjd=cred.t0_btjd))
    targets.to_csv(f"{OUT}/targets.csv",index=False)
    print(targets.groupby(["group","stratum"]).size(), "total",len(targets),flush=True)

if __name__=="__main__":
    stage=sys.argv[1]
    {"sample":stage_sample,"bls":stage_bls,"catalogue":stage_catalogue,
     "injection":stage_injection,"psf_targets":stage_psf_targets}[stage]()
