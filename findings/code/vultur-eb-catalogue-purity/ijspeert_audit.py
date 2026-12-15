#!/usr/bin/env python3
"""IJspeert 69,057 OBAF EB catalogue stratified purity audit. FROZEN GATES (2026-12-13, before sampling):
Strata score {1,2,3,4+} x Tmag {<=10,10-12,>12}; 25 random/cell seed 20261216 (300).
Controls: 30 Prsa-overlap known EBs (seed+1), shuffle positions +1deg RA catalogue control.
QLP one sector (first listed), flatten 201/2, BLS P 0.25-12d 20000 log grid, dur 0.03/0.06/0.12/0.2d.
TESSCut 5x5 aperture fallback where no QLP. Credible eclipse: depth>1000ppm AND
depth>3*phase-control-max AND depth>5*depth_err AND n_in>=10 (identical to kostov_purity).
Catalogue: VSX + ASAS-SN II/366 cones 21", Prsa flag from pilot ledger.
PSF: credible subset stratified round-robin up to 60 + credible controls up to 12,
cloud TESSCut 5x5 diff-image Gaussian PSF, <=3 sectors, clean offset<0.35px & SNR>=2.5.
Purity = credible fraction per stratum, Wilson 95% CI; population-weighted overall.
Localised purity = credible x PSF-clean fraction among PSF-tested credible (stated separately).
"""
import os,sys,json,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
BASE="."; OUT=f"{BASE}/results/ijspeert_purity"
os.makedirs(OUT,exist_ok=True); os.makedirs(f"{OUT}/qlp_cache",exist_ok=True)
sys.path.insert(0,f"{BASE}/results/kostov_purity")
# reuse bls_measure/box_depth/process_tesscut logic by importing module without running main
import importlib.util
spec=importlib.util.spec_from_file_location("kaudit",f"{BASE}/results/kostov_purity/audit.py")
ka=importlib.util.module_from_spec(spec); spec.loader.exec_module(ka)
ka.OUT=OUT  # redirect caches/outputs of reused functions

def _proc(r): return ka.process(r)
def _proc_tc(r): return ka.process_tesscut(r)
def stage_sample():
    d=pd.read_csv(f"{BASE}/results/essential_dig2/ijspeert_pilot.csv")
    d=d.rename(columns={"TIC":"tic","RAJ2000":"ra_deg","DEJ2000":"dec_deg","Tmag":"tmag"})
    d["score_bin"]=np.where(d.score>=4,"4+",d.score.astype(int).astype(str))
    d["tmag_bin"]=pd.cut(d.tmag,[-99,10,12,99],labels=["<=10","10-12",">12"]).astype(str)
    d["stratum"]=d.score_bin+"|"+d.tmag_bin
    rng=np.random.default_rng(20261216); rows=[]; pop={}
    for strat,sub in d.groupby("stratum"):
        pop[strat]=len(sub)
        s=sub.sample(n=25,random_state=int(rng.integers(1e9))).copy(); s["group"]="ijspeert"; rows.append(s)
    samp=pd.concat(rows)
    ctrl_pool=d[d.prsa==True]
    ctrl=ctrl_pool.sample(n=30,random_state=20261217).copy(); ctrl["group"]="prsa-control"; ctrl["stratum"]="prsa-control"
    cols=["tic","ra_deg","dec_deg","tmag","score","score_bin","tmag_bin","stratum","group","prsa"]
    allr=pd.concat([samp[cols],ctrl[cols]],ignore_index=True)
    allr["tic"]=allr.tic.astype(np.int64)
    # controls may overlap sample; keep both rows but flag
    allr.to_csv(f"{OUT}/sample.csv",index=False)
    json.dump({"population_by_stratum":pop,"total":len(d),"prsa_overlap":int(d.prsa.sum())},
              open(f"{OUT}/population.json","w"),indent=1)
    print(pop,"total",len(d),"sample",len(allr),flush=True)

def stage_bls():
    from concurrent.futures import ProcessPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv")
    # unique TICs for processing (control overlap processed once)
    uniq=samp.drop_duplicates("tic")
    path=f"{OUT}/bls.csv"; done=set()
    if os.path.exists(path):
        dd=pd.read_csv(path); done=set(dd.loc[dd.status=="ok","tic"].astype(int))
    todo=[r for _,r in uniq.iterrows() if int(r.tic) not in done]
    print("todo",len(todo),"done",len(done),flush=True)
    with ProcessPoolExecutor(max_workers=12,mp_context=__import__("multiprocessing").get_context("fork")) as ex:
        futs={ex.submit(_proc,r.to_dict()):r.tic for r in todo}
        for f in as_completed(futs):
            r=f.result()
            pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["stratum"],r["status"],r.get("credible"),flush=True)

def stage_tesscut():
    from concurrent.futures import ProcessPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv").drop_duplicates("tic")
    bls=pd.read_csv(f"{OUT}/bls.csv")
    noqlp=set(bls.loc[bls.status=="no QLP","tic"].astype(int))
    path=f"{OUT}/bls_tesscut.csv"; done=set()
    if os.path.exists(path):
        dd=pd.read_csv(path); done=set(dd.loc[dd.status=="ok","tic"].astype(int))
    todo=[r for _,r in samp.iterrows() if int(r.tic) in noqlp and int(r.tic) not in done]
    print("tesscut todo",len(todo),flush=True)
    with ProcessPoolExecutor(max_workers=12,mp_context=__import__("multiprocessing").get_context("fork")) as ex:
        for f in as_completed([ex.submit(_proc_tc,r.to_dict()) for r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["stratum"],r["status"],r.get("credible"),flush=True)

def stage_catalogue():
    sys.path.insert(0,BASE)
    from vizier_http import cone_query
    from concurrent.futures import ThreadPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv").drop_duplicates("tic")
    path=f"{OUT}/catalogue.csv"; done=set()
    if os.path.exists(path): done=set(pd.read_csv(path).tic.astype(int))
    def seps(tab,ra,dec):
        dra=(np.asarray(tab["RAJ2000"],float)-ra)*np.cos(np.radians(dec)); ddec=np.asarray(tab["DEJ2000"],float)-dec
        return np.hypot(dra,ddec)*3600
    def q(r):
        out=dict(tic=int(r.tic),vsx_sep_arcsec=np.nan,vsx_name="",vsx_type="",vsx_period_d="",
                 vsx_shuffle_sep_arcsec=np.nan,asassn_sep_arcsec=np.nan,asassn_name="",asassn_type="")
        try:
            tab=cone_query("B/vsx/vsx","Name,Type,Period,RAJ2000,DEJ2000",r.ra_deg,r.dec_deg,21.0,pace=0.1)
            if len(tab):
                ss=seps(tab,r.ra_deg,r.dec_deg); j=int(np.argmin(ss))
                out.update(vsx_sep_arcsec=float(ss[j]),vsx_name=str(tab["Name"][j]),
                           vsx_type=str(tab["Type"][j]),vsx_period_d=str(tab["Period"][j]))
            tab2=cone_query("B/vsx/vsx","Name,Type,Period,RAJ2000,DEJ2000",(r.ra_deg+1)%360,r.dec_deg,21.0,pace=0.1)
            if len(tab2): out["vsx_shuffle_sep_arcsec"]=float(np.min(seps(tab2,(r.ra_deg+1)%360,r.dec_deg)))
        except Exception as e: out["vsx_name"]=f"ERROR {e}"[:120]
        try:
            tab=cone_query("II/366","ASASSN-V,Type,Per,RAJ2000,DEJ2000",r.ra_deg,r.dec_deg,21.0,pace=0.2)
            if len(tab):
                ss=seps(tab,r.ra_deg,r.dec_deg); j=int(np.argmin(ss))
                out.update(asassn_sep_arcsec=float(ss[j]),asassn_name=str(tab["ASASSN-V"][j]),asassn_type=str(tab["Type"][j]))
        except Exception as e: out["asassn_name"]=f"ERROR {e}"[:120]
        return out
    todo=[r for _,r in samp.iterrows() if int(r.tic) not in done]
    print("catalogue todo",len(todo),flush=True)
    with ThreadPoolExecutor(max_workers=6) as ex:
        for f in as_completed([ex.submit(q,r) for r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["vsx_sep_arcsec"],r["asassn_sep_arcsec"],flush=True)

if __name__=="__main__":
    stage=sys.argv[1]
    {"sample":stage_sample,"bls":stage_bls,"tesscut":stage_tesscut,"catalogue":stage_catalogue}[stage]()
