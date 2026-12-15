#!/usr/bin/env python3
"""Gaia DR4 ECL classifier purity census. Gates frozen in GATES.md 2026-12-13."""
import os,sys,json,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
BASE="."; OUT="."
os.makedirs(OUT,exist_ok=True); os.makedirs(f"{OUT}/qlp_cache",exist_ok=True)
PBINS=[(0.0,0.8,"p<0.8",565773),(0.8,0.95,"0.8-0.95",526758),
       (0.95,0.99,"0.95-0.99",646930),(0.99,1.01,">=0.99",1829520)]

def tap():
    import pyvo
    return pyvo.dal.TAPService("https://gea.esac.esa.int/tap-server/tap")
def run(svc,q,label):
    for a in range(3):
        try: return svc.run_async(q).to_table().to_pandas()
        except Exception as e:
            print(label,"fail",a,str(e)[:160],flush=True); time.sleep(15*(a+1))
    raise SystemExit(f"FAILED {label}")

def stage_pool():
    svc=tap(); rng=np.random.default_rng(20261214)
    pix=rng.choice(12*4**8,size=4000,replace=False); W=2**43
    pools=[]
    for i in range(0,len(pix),250):
        conds=" OR ".join(f"(source_id>={int(x)*W} AND source_id<{(int(x)+1)*W})" for x in pix[i:i+250])
        q=f"""SELECT source_id, prob_ecl, prob_ea_eb, prob_ew, prob_ell, used_in_training
        FROM gaiadr4.vari_classifier_result
        WHERE classifier_name='Ovr' AND classifier_best_class_name='ECL' AND ({conds})"""
        d=run(svc,q,f"pool ecl {i}"); pools.append(d); print("ecl",i,len(d),flush=True)
        q=f"""SELECT TOP 2000 source_id, prob_ecl, used_in_training
        FROM gaiadr4.vari_classifier_result
        WHERE classifier_name='Ovr' AND classifier_best_class_name='SOLARLIKE'
        AND prob_ecl<0.01 AND ({conds})"""
        d=run(svc,q,f"pool sol {i}")
        d["stratum"]="solarlike-control"
        for c in ["prob_ea_eb","prob_ew","prob_ell"]: d[c]=np.nan
        pools.append(d); print("sol",i,len(d),flush=True)
    pool=pd.concat(pools,ignore_index=True)
    pool.loc[pool.stratum.isna(),"stratum"]=pd.cut(pool.loc[pool.stratum.isna(),"prob_ecl"],
        [-0.01,0.8,0.95,0.99,1.01],labels=[b[2] for b in PBINS]).astype(str)
    rows=[]; ids=pool.source_id.astype(np.int64).tolist()
    for i in range(0,len(ids),5000):
        chunk=",".join(map(str,ids[i:i+5000]))
        q=f"""SELECT source_id, ra, dec, phot_g_mean_mag, phot_variable_best_class
        FROM gaiadr4.gaia_source WHERE source_id IN ({chunk})"""
        rows.append(run(svc,q,f"src {i}")); print("src",i,flush=True)
    src=pd.concat(rows,ignore_index=True)
    pool=pool.merge(src,on="source_id",how="left")
    pool.to_csv(f"{OUT}/pool.csv",index=False)
    print(pool.groupby("stratum").apply(lambda d: pd.Series(
        {"n":len(d),"g_le16":(d.phot_g_mean_mag<=16).mean(),
         "g_med":d.phot_g_mean_mag.median()}),include_groups=False),flush=True)

def stage_sample():
    pool=pd.read_csv(f"{OUT}/pool.csv")
    rng=np.random.default_rng(20261214); rows=[]; meta={}
    for plo,phi,name,pop in PBINS:
        sub=pool[(pool.stratum==name)]
        frac=float((sub.phot_g_mean_mag<=16).mean())
        meta[name]={"population":pop,"pool_n":len(sub),"g_le16_frac":frac,
                    "auditable_pop":pop*frac}
        elig=sub[sub.phot_g_mean_mag<=16]
        s=elig.sample(n=75,random_state=int(rng.integers(1e9))).copy()
        s["group"]="ecl"; rows.append(s)
    neg=pool[(pool.stratum=="solarlike-control")&(pool.phot_g_mean_mag<=16)]
    s=neg.sample(n=50,random_state=20261216).copy(); s["group"]="solarlike-control"
    rows.append(s)
    samp=pd.concat(rows,ignore_index=True)
    # Prsa controls from ijspeert pilot overlap
    ij=pd.read_csv(f"{BASE}/results/essential_dig2/ijspeert_pilot.csv")
    ctrl=ij[ij.prsa==True].sample(n=30,random_state=20261215)
    crow=pd.DataFrame(dict(source_id=np.nan,prob_ecl=np.nan,prob_ea_eb=np.nan,
        prob_ew=np.nan,prob_ell=np.nan,used_in_training=np.nan,
        stratum="prsa-control",ra=ctrl.RAJ2000.values,dec=ctrl.DEJ2000.values,
        phot_g_mean_mag=np.nan,phot_variable_best_class="",group="prsa-control",
        tic_preset=ctrl.TIC.values.astype(np.int64),tmag_preset=ctrl.Tmag.values))
    samp["tic_preset"]=np.nan; samp["tmag_preset"]=np.nan
    samp=pd.concat([samp,crow],ignore_index=True)
    samp.to_csv(f"{OUT}/sample.csv",index=False)
    json.dump(meta,open(f"{OUT}/population.json","w"),indent=1)
    print(meta); print(samp.groupby(["group","stratum"]).size(),flush=True)

def stage_tic():
    from astroquery.mast import Catalogs
    from astropy.coordinates import SkyCoord
    import astropy.units as u
    from concurrent.futures import ThreadPoolExecutor,as_completed
    samp=pd.read_csv(f"{OUT}/sample.csv"); path=f"{OUT}/tic.csv"
    done=set()
    if os.path.exists(path): done=set(pd.read_csv(path).idx.astype(int))
    def q(i,r):
        out=dict(idx=i,tic=np.nan,tic_sep_arcsec=np.nan,tmag=np.nan)
        if pd.notna(r.tic_preset):
            out.update(tic=int(r.tic_preset),tic_sep_arcsec=0.0,tmag=float(r.tmag_preset)); return out
        for a in range(3):
            try:
                res=Catalogs.query_region(SkyCoord(r.ra*u.deg,r.dec*u.deg),
                    radius=5*u.arcsec,catalog="TIC")
                if len(res):
                    dra=(np.asarray(res["ra"],float)-r.ra)*np.cos(np.radians(r.dec))
                    ddec=np.asarray(res["dec"],float)-r.dec
                    sep=np.hypot(dra,ddec)*3600; j=int(np.argmin(sep))
                    out.update(tic=int(res["ID"][j]),tic_sep_arcsec=float(sep[j]),
                               tmag=float(res["Tmag"][j]) if np.isfinite(res["Tmag"][j]) else np.nan)
                return out
            except Exception as e:
                if a==2: out["tic_sep_arcsec"]=-1
                time.sleep(5*(a+1))
        return out
    todo=[(i,r) for i,r in samp.iterrows() if i not in done]
    print("tic todo",len(todo),flush=True)
    with ThreadPoolExecutor(max_workers=8) as ex:
        for f in as_completed([ex.submit(q,i,r) for i,r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",
                header=not os.path.exists(path),index=False)
    d=pd.read_csv(path); print("tic matched",d.tic.notna().sum(),"/",len(d),flush=True)

def _ka():
    import importlib.util
    spec=importlib.util.spec_from_file_location("kaudit",f"{BASE}/results/kostov_purity/audit.py")
    ka=importlib.util.module_from_spec(spec); spec.loader.exec_module(ka); ka.OUT=OUT
    return ka

def _proc(r): return _ka().process(r)
def _proc_tc(r): return _ka().process_tesscut(r)
def merged_sample():
    samp=pd.read_csv(f"{OUT}/sample.csv"); tic=pd.read_csv(f"{OUT}/tic.csv")
    samp=samp.join(tic.set_index("idx"))
    samp=samp.rename(columns={"ra":"ra_deg","dec":"dec_deg"})
    return samp

def stage_bls():
    ka=_ka(); samp=merged_sample()
    uniq=samp[samp.tic.notna()].drop_duplicates("tic")
    path=f"{OUT}/bls.csv"; done=set()
    if os.path.exists(path):
        dd=pd.read_csv(path); done=set(dd.loc[dd.status=="ok","tic"].astype(int))
    todo=[r for _,r in uniq.iterrows() if int(r.tic) not in done]
    print("bls todo",len(todo),"done",len(done),flush=True)
    from concurrent.futures import ProcessPoolExecutor,as_completed
    with ProcessPoolExecutor(max_workers=12,mp_context=__import__("multiprocessing").get_context("fork")) as ex:
        for f in as_completed([ex.submit(_proc,r.to_dict()) for r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",
                header=not os.path.exists(path),index=False)
            print(r["tic"],r["stratum"],r["status"],r.get("credible"),flush=True)

def stage_tesscut():
    ka=_ka(); samp=merged_sample().drop_duplicates("tic")
    bls=pd.read_csv(f"{OUT}/bls.csv")
    noqlp=set(bls.loc[bls.status=="no QLP","tic"].astype(int))
    path=f"{OUT}/bls_tesscut.csv"; done=set()
    if os.path.exists(path):
        dd=pd.read_csv(path); done=set(dd.loc[dd.status=="ok","tic"].astype(int))
    todo=[r for _,r in samp.iterrows() if pd.notna(r.tic) and int(r.tic) in noqlp and int(r.tic) not in done]
    print("tesscut todo",len(todo),flush=True)
    from concurrent.futures import ProcessPoolExecutor,as_completed
    with ProcessPoolExecutor(max_workers=12,mp_context=__import__("multiprocessing").get_context("fork")) as ex:
        for f in as_completed([ex.submit(_proc_tc,r.to_dict()) for r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",
                header=not os.path.exists(path),index=False)
            print(r["tic"],r["status"],r.get("credible"),flush=True)

def stage_catalogue():
    sys.path.insert(0,BASE)
    from vizier_http import cone_query
    from concurrent.futures import ThreadPoolExecutor,as_completed
    samp=merged_sample(); path=f"{OUT}/catalogue.csv"; done=set()
    if os.path.exists(path): done=set(pd.read_csv(path).idx.astype(int))
    # Prsa positional
    pr=pd.read_csv(f"{BASE}/results/prsa_sweep/prsa2022.csv")
    print("prsa cols",list(pr.columns)[:12],len(pr),flush=True)
    from scipy.spatial import cKDTree
    def uv(ra,dec):
        r,d=np.radians(ra),np.radians(dec)
        return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
    racol=[c for c in pr.columns if c.lower().startswith("ra")][0]
    deccol=[c for c in pr.columns if c.lower().startswith("de")][0]
    tree=cKDTree(uv(pr[racol].values,pr[deccol].values))
    dist,idx=tree.query(uv(samp.ra_deg.values,samp.dec_deg.values),k=1)
    samp["prsa_sep_arcsec"]=np.degrees(2*np.arcsin(np.minimum(dist/2,1)))*3600
    samp.loc[samp.prsa_sep_arcsec>21,"prsa_sep_arcsec"]=np.nan
    # in vari_eclipsing_binary
    svc=tap(); ids=[int(x) for x in samp.source_id.dropna().unique()]
    ebrows=[]
    for i in range(0,len(ids),5000):
        chunk=",".join(map(str,ids[i:i+5000]))
        ebrows.append(run(svc,f"""SELECT source_id, classification_score, frequency,
            derived_primary_ecl_depth FROM gaiadr4.vari_eclipsing_binary
            WHERE source_id IN ({chunk})""",f"eb {i}"))
    eb=pd.concat(ebrows,ignore_index=True) if ebrows else pd.DataFrame(
        columns=["source_id","classification_score","frequency","derived_primary_ecl_depth"])
    eb.to_csv(f"{OUT}/eb_table.csv",index=False)
    samp=samp.merge(eb,on="source_id",how="left")
    samp["in_eb_table"]=samp.classification_score.notna()
    samp.to_csv(f"{OUT}/sample_catalogue_base.csv",index=False)
    def seps(tab,ra,dec):
        dra=(np.asarray(tab["RAJ2000"],float)-ra)*np.cos(np.radians(dec))
        return np.hypot(dra,np.asarray(tab["DEJ2000"],float)-dec)*3600
    def q(i,r):
        out=dict(idx=i,vsx_sep_arcsec=np.nan,vsx_name="",vsx_type="",
                 vsx_shuffle_sep_arcsec=np.nan,asassn_sep_arcsec=np.nan,
                 asassn_name="",asassn_type="")
        try:
            tab=cone_query("B/vsx/vsx","Name,Type,Period,RAJ2000,DEJ2000",r.ra_deg,r.dec_deg,21.0,pace=0.1)
            if len(tab):
                ss=seps(tab,r.ra_deg,r.dec_deg); j=int(np.argmin(ss))
                out.update(vsx_sep_arcsec=float(ss[j]),vsx_name=str(tab["Name"][j]),vsx_type=str(tab["Type"][j]))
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
    todo=[(i,r) for i,r in samp.iterrows() if i not in done]
    print("catalogue todo",len(todo),flush=True)
    with ThreadPoolExecutor(max_workers=6) as ex:
        for f in as_completed([ex.submit(q,i,r) for i,r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",
                header=not os.path.exists(path),index=False)
            print(r["idx"],r["vsx_sep_arcsec"],r["asassn_sep_arcsec"],flush=True)

def bls_combined():
    bls=pd.read_csv(f"{OUT}/bls.csv")
    if os.path.exists(f"{OUT}/bls_tesscut.csv"):
        tc=pd.read_csv(f"{OUT}/bls_tesscut.csv")
        ok_tc=tc[tc.status=="ok"]
        bls=bls[~bls.tic.isin(ok_tc.tic)]
        bls=pd.concat([bls,ok_tc],ignore_index=True)
    return bls

def stage_psf_targets():
    samp=merged_sample(); bls=bls_combined()
    m=samp.merge(bls,on=["tic","stratum","group"],how="left",suffixes=("","_bls"))
    cred=m[(m.status=="ok")&(m.credible==True)].copy()
    ecl=cred[cred.group=="ecl"].copy()
    ecl["rank"]=ecl.groupby("stratum").cumcount()
    ecl=ecl.sort_values(["rank","stratum"]).head(80)
    ctrl=cred[cred.group!="ecl"].head(20)
    sel=pd.concat([ecl,ctrl],ignore_index=True)
    cols=["tic","stratum","group","ra_deg","dec_deg","period_d","duration_d","t0_btjd"]
    sel[cols].to_csv(f"{OUT}/targets.csv",index=False)
    shift=sel.head(40).copy(); shift["t0_btjd"]=shift.t0_btjd+0.25*shift.period_d
    shift["group"]=shift.group+"-shift"
    pd.concat([sel[cols],shift[cols]],ignore_index=True).to_csv(
        f"{OUT}/targets_all.csv",index=False)
    print(sel.groupby(["group","stratum"]).size(),flush=True)

def wilson(k,n):
    if n==0: return (np.nan,np.nan)
    z=1.96; p=k/n; d=1+z*z/n
    c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0,c-h),min(1,c+h))

def stage_finalize():
    samp=pd.read_csv(f"{OUT}/sample_catalogue_base.csv")
    cat=pd.read_csv(f"{OUT}/catalogue.csv")
    samp=samp.join(cat.set_index("idx"),rsuffix="_cat")
    bls=bls_combined()
    led=samp.merge(bls,on=["tic","stratum","group"],how="left",suffixes=("","_bls"))
    led["measurable"]=(led.status=="ok")
    led["credible"]=led.credible.fillna(False).astype(bool)&led.measurable
    if os.path.exists(f"{OUT}/psf.csv"):
        psf=pd.read_csv(f"{OUT}/psf.csv")
        main=psf[~psf.group.str.endswith("-shift")].drop_duplicates("tic")
        led=led.merge(main[["tic","psf_verdict","offset_px","amp_snr","sectors_used"]],
                      on="tic",how="left")
    led.to_csv(f"{OUT}/ledger.csv",index=False)
    meta=json.load(open(f"{OUT}/population.json"))
    rows=[]
    for name in [b[2] for b in PBINS]+["prsa-control","solarlike-control"]:
        d=led[led.stratum==name]; meas=d[d.measurable]; k=int(meas.credible.sum()); n=len(meas)
        lo,hi=wilson(k,n)
        psf_t=meas[meas.psf_verdict.notna()] if "psf_verdict" in meas else meas.iloc[0:0]
        clean=int((psf_t.psf_verdict=="PSF-CLEAN").sum()) if len(psf_t) else 0
        rows.append(dict(stratum=name,sampled=len(d),tic_matched=int(d.tic.notna().sum()),
            measurable=n,credible=k,purity=k/n if n else np.nan,ci_lo=lo,ci_hi=hi,
            psf_tested=len(psf_t),psf_clean=clean,
            psf_offset=int((psf_t.psf_verdict=="PSF-OFFSET-FLAG").sum()) if len(psf_t) else 0,
            localised_est=(k/n)*(clean/len(psf_t)) if n and len(psf_t) else np.nan,
            auditable_pop=meta.get(name,{}).get("auditable_pop",np.nan),
            in_eb_table=int(d.in_eb_table.sum()) if "in_eb_table" in d else 0,
            vsx21=int(d.vsx_sep_arcsec.notna().sum()),
            vsx_shuffle21=int(d.vsx_shuffle_sep_arcsec.notna().sum()),
            asassn21=int(d.asassn_sep_arcsec.notna().sum()),
            prsa21=int(d.prsa_sep_arcsec.notna().sum())))
    tab=pd.DataFrame(rows); tab.to_csv(f"{OUT}/table.csv",index=False)
    ecl=tab[tab.stratum.isin([b[2] for b in PBINS])]
    w=ecl.auditable_pop.values
    print(tab.to_string(),flush=True)
    print("pop-weighted purity G<=16:",float(np.sum(w*ecl.purity)/np.sum(w)),flush=True)
    print("pop-weighted localised:",float(np.sum(w*ecl.localised_est)/np.sum(w)),flush=True)
    print("ledger",len(led),"unique source",led.source_id.nunique(),flush=True)

if __name__=="__main__":
    {"pool":stage_pool,"sample":stage_sample,"tic":stage_tic,"bls":stage_bls,
     "tesscut":stage_tesscut,"catalogue":stage_catalogue,
     "psf_targets":stage_psf_targets,"finalize":stage_finalize}[sys.argv[1]]()
