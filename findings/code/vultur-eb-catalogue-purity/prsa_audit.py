#!/usr/bin/env python3
"""Prsa EB purity/localisation audit. Gates frozen in GATES.md before sampling.
Reuses kostov_purity BLS machinery unchanged (identical credible gate)."""
import os,sys,json,warnings
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
BASE="."; OUT=f"{BASE}/results/prsa_purity"
os.makedirs(OUT,exist_ok=True); os.makedirs(f"{OUT}/qlp_cache",exist_ok=True)
import importlib.util
spec=importlib.util.spec_from_file_location("kaudit",f"{BASE}/results/kostov_purity/audit.py")
ka=importlib.util.module_from_spec(spec); spec.loader.exec_module(ka)
ka.OUT=OUT

def stage_sample():
    d=pd.read_csv(f"{BASE}/results/prsa_sweep/prsa2022.csv")
    d["tic"]=d.TIC.astype(str).str.lstrip("0").astype(np.int64)
    n_rows=len(d); d=d.drop_duplicates("tic")
    n_unique=len(d)
    excl_long=int((d.Per>12).sum()); excl_nan=int(d.Per.isna().sum())
    d=d[(d.Per>0)&(d.Per<=12)].copy()
    d=d.rename(columns={"RAJ2000":"ra_deg","DEJ2000":"dec_deg","Per":"cat_period_d","Morph":"morph"})
    d["morph_bin"]=pd.cut(d.morph,[-2,0.3,0.6,0.8,2],labels=["<0.3","0.3-0.6","0.6-0.8",">0.8"]).astype(str)
    d["per_bin"]=np.where(d.cat_period_d<3,"<3d",">=3d")
    d["stratum"]=d.morph_bin+"|"+d.per_bin; d["group"]="prsa"; d["tmag"]=np.nan
    rng=np.random.default_rng(20261214); rows=[]; pop={}
    for strat,sub in sorted(d.groupby("stratum")):
        pop[strat]=len(sub)
        rows.append(sub.sample(n=min(25,len(sub)),random_state=int(rng.integers(1e9))))
    samp=pd.concat(rows)
    cols=["tic","ra_deg","dec_deg","tmag","cat_period_d","morph","morph_bin","per_bin","stratum","group","Sectors"]
    samp[cols].to_csv(f"{OUT}/sample.csv",index=False)
    json.dump({"rows":n_rows,"unique_tic":n_unique,"excluded_per_gt12":excl_long,
               "excluded_per_missing":excl_nan,"population":len(d),
               "population_by_stratum":pop},open(f"{OUT}/population.json","w"),indent=1)
    print(pop,"pop",len(d),"sample",len(samp),flush=True)

def _proc(r): return ka.process(r)
def stage_bls():
    from concurrent.futures import ProcessPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv")
    path=f"{OUT}/bls.csv"; done=set()
    if os.path.exists(path):
        dd=pd.read_csv(path); done=set(dd.loc[dd.status=="ok","tic"].astype(int))
    todo=[r for _,r in samp.iterrows() if int(r.tic) not in done]
    print("todo",len(todo),"done",len(done),flush=True)
    with ProcessPoolExecutor(max_workers=8,mp_context=__import__("multiprocessing").get_context("fork")) as ex:
        futs={ex.submit(_proc,r.to_dict()):r.tic for r in todo}
        for f in as_completed(futs):
            r=f.result()
            pd.DataFrame([r]).to_csv(path,mode="a",header=not os.path.exists(path),index=False)
            print(r["tic"],r["stratum"],r["status"],r.get("credible"),flush=True)

def stage_catalogue():
    sys.path.insert(0,BASE)
    from vizier_http import cone_query
    from concurrent.futures import ThreadPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv")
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
    {"sample":stage_sample,"bls":stage_bls,"catalogue":stage_catalogue}[sys.argv[1]]()
