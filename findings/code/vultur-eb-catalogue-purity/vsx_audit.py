#!/usr/bin/env python3
"""VSX EB purity/localisation audit. Gates frozen in GATES.md 2026-12-14."""
import os,sys,json,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
BASE="."; OUT=f"{BASE}/results/vsx_purity"
TYPES=["EA","EB","EW"]; MBINS=[(-99,12,"<=12"),(12,14,"12-14"),(14,16.001,"14-16")]

def stage_sample():
    pop=pd.read_csv(f"{OUT}/population_pull.csv")
    pop=pop.rename(columns={"RAJ2000":"ra_deg","DEJ2000":"dec_deg","max":"mag_max","min":"mag_min_amp",
                            "Period":"vsx_period_d","Epoch":"vsx_epoch_jd","Name":"vsx_name","Type":"vsx_type"})
    # enforce frozen cuts exactly (pull already constrained; verify)
    pop=pop[(pop.vsx_period_d>=0.25)&(pop.vsx_period_d<=12)&(pop.mag_max<=16)].copy()
    pop=pop.drop_duplicates("OID")
    rng=np.random.default_rng(20261215); rows=[]; meta={}
    for typ in TYPES:
        for lo,hi,name in MBINS:
            sub=pop[(pop.vsx_type==typ)&(pop.mag_max>lo)&(pop.mag_max<=hi)]
            strat=f"{typ}|{name}"; meta[strat]={"population":int(len(sub))}
            s=sub.sample(n=min(40,len(sub)),random_state=int(rng.integers(1e9))).copy()
            s["stratum"]=strat; s["group"]="vsx-eb"; rows.append(s)
            print(strat,len(sub),"sampled",len(s),flush=True)
    samp=pd.concat(rows,ignore_index=True)
    # ROT comparison controls, same cuts
    rot=pop[pop.vsx_type=="ROT"]
    print("ROT pool",len(rot),flush=True)
    s=rot.sample(n=min(50,len(rot)),random_state=20261217).copy()
    s["stratum"]="rot-control"; s["group"]="rot-control"; samp=pd.concat([samp,s],ignore_index=True)
    # Prsa controls from ijspeert pilot overlap (same pool as gaia_ecl_purity)
    ij=pd.read_csv(f"{BASE}/results/essential_dig2/ijspeert_pilot.csv")
    ctrl=ij[ij.prsa==True].sample(n=30,random_state=20261216)
    crow=pd.DataFrame(dict(OID=np.nan,vsx_name="",vsx_type="PrsaEB",vsx_period_d=np.nan,
        vsx_epoch_jd=np.nan,ra_deg=ctrl.RAJ2000.values,dec_deg=ctrl.DEJ2000.values,
        mag_max=np.nan,mag_min_amp=np.nan,stratum="prsa-control",group="prsa-control",
        tic_preset=ctrl.TIC.values.astype(np.int64),tmag_preset=ctrl.Tmag.values))
    samp["tic_preset"]=np.nan; samp["tmag_preset"]=np.nan
    samp=pd.concat([samp,crow],ignore_index=True)
    samp.to_csv(f"{OUT}/sample.csv",index=False)
    meta["auditable_total"]=int(sum(v["population"] for v in meta.values()))
    meta["rot_pool"]=int(len(rot))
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
                res=Catalogs.query_region(SkyCoord(r.ra_deg*u.deg,r.dec_deg*u.deg),
                    radius=5*u.arcsec,catalog="TIC")
                if len(res):
                    dra=(np.asarray(res["ra"],float)-r.ra_deg)*np.cos(np.radians(r.dec_deg))
                    ddec=np.asarray(res["dec"],float)-r.dec_deg
                    sep=np.hypot(dra,ddec)*3600; j=int(np.argmin(sep))
                    out.update(tic=int(res["ID"][j]),tic_sep_arcsec=float(sep[j]),
                               tmag=float(res["Tmag"][j]) if np.isfinite(res["Tmag"][j]) else np.nan)
                return out
            except Exception:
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

def merged_sample():
    samp=pd.read_csv(f"{OUT}/sample.csv"); tic=pd.read_csv(f"{OUT}/tic.csv")
    return samp.join(tic.set_index("idx"))

def stage_bls_input():
    samp=merged_sample()
    uniq=samp[samp.tic.notna()].copy()
    uniq["tic"]=uniq.tic.astype(np.int64)
    # duplicate TIC across rows: keep first for BLS, ledger merges back on tic
    uniq=uniq.drop_duplicates("tic")
    uniq[["tic","stratum","group","ra_deg","dec_deg","tmag"]].to_csv(f"{OUT}/sample_bls.csv",index=False)
    print("bls input",len(uniq),flush=True)

def stage_catalogue():
    sys.path.insert(0,BASE)
    from vizier_http import cone_query
    from concurrent.futures import ThreadPoolExecutor,as_completed
    samp=merged_sample(); path=f"{OUT}/catalogue.csv"; done=set()
    if os.path.exists(path): done=set(pd.read_csv(path).idx.astype(int))
    # Prsa positional from local catalogue
    samp["prsa_sep_arcsec"]=np.nan
    prpath=f"{BASE}/results/prsa_sweep/prsa2022.csv"
    if os.path.exists(prpath):
        pr=pd.read_csv(prpath)
        print("prsa cols",list(pr.columns)[:12],len(pr),flush=True)
        from scipy.spatial import cKDTree
        def uv(ra,dec):
            r,d=np.radians(ra),np.radians(dec)
            return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
        racol=[c for c in pr.columns if c.lower().startswith("ra")][0]
        deccol=[c for c in pr.columns if c.lower().startswith("de")][0]
        tree=cKDTree(uv(pr[racol].values,pr[deccol].values))
        dist,idx=tree.query(uv(samp.ra_deg.values,samp.dec_deg.values),k=1)
        sep=np.degrees(2*np.arcsin(np.minimum(dist/2,1)))*3600
        samp["prsa_sep_arcsec"]=np.where(sep<=21,sep,np.nan)
    samp.to_csv(f"{OUT}/sample_catalogue_base.csv",index=False)
    def seps(tab,ra,dec):
        dra=(np.asarray(tab["RAJ2000"],float)-ra)*np.cos(np.radians(dec))
        return np.hypot(dra,np.asarray(tab["DEJ2000"],float)-dec)*3600
    def q(i,r):
        out=dict(idx=i,asassn_sep_arcsec=np.nan,asassn_name="",asassn_type="",
                 asassn_shuffle_sep_arcsec=np.nan)
        try:
            tab=cone_query("II/366","ASASSN-V,Type,Per,RAJ2000,DEJ2000",r.ra_deg,r.dec_deg,21.0,pace=0.2)
            if len(tab):
                ss=seps(tab,r.ra_deg,r.dec_deg); j=int(np.argmin(ss))
                out.update(asassn_sep_arcsec=float(ss[j]),asassn_name=str(tab["ASASSN-V"][j]),
                           asassn_type=str(tab["Type"][j]))
            tab2=cone_query("II/366","ASASSN-V,Type,Per,RAJ2000,DEJ2000",(r.ra_deg+1)%360,r.dec_deg,21.0,pace=0.2)
            if len(tab2): out["asassn_shuffle_sep_arcsec"]=float(np.min(seps(tab2,(r.ra_deg+1)%360,r.dec_deg)))
        except Exception as e: out["asassn_name"]=f"ERROR {e}"[:120]
        return out
    todo=[(i,r) for i,r in samp.iterrows() if i not in done]
    print("catalogue todo",len(todo),flush=True)
    with ThreadPoolExecutor(max_workers=6) as ex:
        for f in as_completed([ex.submit(q,i,r) for i,r in todo]):
            r=f.result(); pd.DataFrame([r]).to_csv(path,mode="a",
                header=not os.path.exists(path),index=False)
            print(r["idx"],r["asassn_sep_arcsec"],flush=True)

def bls_combined():
    return pd.read_csv(f"{OUT}/bls_cloud.csv")

def stage_psf_targets():
    samp=merged_sample(); bls=bls_combined()
    m=samp.merge(bls,on="tic",how="left",suffixes=("","_bls"))
    cred=m[(m.status=="ok")&(m.credible==True)].copy()
    ratio=m.period_d/m.vsx_period_d
    m["period_agree"]=np.minimum.reduce([np.abs(ratio-1),np.abs(ratio-2),np.abs(ratio-0.5)])<0.01
    eb=m[(m.group=="vsx-eb")&(m.status=="ok")&(m.period_agree)].copy()
    eb["rank"]=eb.groupby("stratum").cumcount()
    eb=eb.sort_values(["rank","stratum"]).head(90)
    ctrl=pd.concat([cred[cred.group=="prsa-control"].head(10),cred[cred.group=="rot-control"].head(10)],ignore_index=True)
    sel=pd.concat([eb,ctrl],ignore_index=True).drop_duplicates("tic")
    sel["duration_d"]=np.minimum(sel.duration_d,0.25*sel.period_d)
    cols=["tic","stratum","group","ra_deg","dec_deg","period_d","duration_d","t0_btjd"]
    sel[cols].to_csv(f"{OUT}/targets.csv",index=False)
    shift=sel.head(40).copy(); shift["t0_btjd"]=shift.t0_btjd+0.25*shift.period_d
    shift["group"]=shift.group+"-shift"
    pd.concat([sel[cols],shift[cols]],ignore_index=True).to_csv(f"{OUT}/targets_all.csv",index=False)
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
    led=samp.merge(bls,on="tic",how="left",suffixes=("","_bls"))
    led["measurable"]=(led.status=="ok")
    led["credible"]=led.credible.fillna(False).astype(bool)&led.measurable
    # period agreement flag
    ratio=led.period_d/led.vsx_period_d
    led["period_ratio"]=ratio
    led["period_agree"]=np.minimum.reduce([np.abs(ratio-1),np.abs(ratio-2),np.abs(ratio-0.5)])<0.01
    if os.path.exists(f"{OUT}/psf.csv"):
        psf=pd.read_csv(f"{OUT}/psf.csv")
        main=psf[~psf.group.str.endswith("-shift")].drop_duplicates("tic")
        led=led.merge(main[["tic","psf_verdict","offset_px","amp_snr","sectors_used"]],
                      on="tic",how="left")
    led.to_csv(f"{OUT}/ledger.csv",index=False)
    meta=json.load(open(f"{OUT}/population.json"))
    strata=[f"{t}|{n}" for t in TYPES for _,_,n in MBINS]+["prsa-control","rot-control"]
    rows=[]
    for name in strata:
        d=led[led.stratum==name]; meas=d[d.measurable]; k=int(meas.credible.sum()); n=len(meas)
        lo,hi=wilson(k,n)
        psf_t=meas[meas.psf_verdict.notna()] if "psf_verdict" in meas else meas.iloc[0:0]
        clean=int((psf_t.psf_verdict=="PSF-CLEAN").sum()) if len(psf_t) else 0
        rows.append(dict(stratum=name,sampled=len(d),tic_matched=int(d.tic.notna().sum()),
            measurable=n,credible=k,purity=k/n if n else np.nan,ci_lo=lo,ci_hi=hi,
            period_agree=int(meas.period_agree.sum()),
            agree_frac=float(meas.period_agree.mean()) if n else np.nan,
            psf_tested=len(psf_t),psf_clean=clean,
            psf_offset=int((psf_t.psf_verdict=="PSF-OFFSET-FLAG").sum()) if len(psf_t) else 0,
            localised_est=(k/n)*(clean/len(psf_t)) if n and len(psf_t) else np.nan,
            localised_agree_est=(float(meas.period_agree.mean())*(clean/len(psf_t))) if n and len(psf_t) else np.nan,
            population=meta.get(name,{}).get("population",np.nan),
            asassn21=int(d.asassn_sep_arcsec.notna().sum()),
            asassn_shuffle21=int(d.asassn_shuffle_sep_arcsec.notna().sum()),
            prsa21=int(d.prsa_sep_arcsec.notna().sum())))
    tab=pd.DataFrame(rows); tab.to_csv(f"{OUT}/table.csv",index=False)
    eb=tab[tab.stratum.str.contains(r"\|")]
    w=eb.population.values.astype(float)
    print(tab.to_string(),flush=True)
    print("pop-weighted purity:",float(np.sum(w*eb.purity)/np.sum(w)),flush=True)
    print("pop-weighted localised:",float(np.sum(w*eb.localised_est)/np.sum(w)),flush=True)
    print("pop-weighted agree frac:",float(np.sum(w*eb.agree_frac)/np.sum(w)),flush=True)
    print("pop-weighted localised (agree basis):",float(np.sum(w*eb.localised_agree_est)/np.sum(w)),flush=True)
    print("ledger",len(led),"unique OID",led.OID.nunique(),"unique TIC",led.tic.nunique(),flush=True)
    if os.path.exists(f"{OUT}/psf.csv"):
        psf=pd.read_csv(f"{OUT}/psf.csv")
        print(psf.groupby(["group","psf_verdict"]).size(),flush=True)

if __name__=="__main__":
    {"sample":stage_sample,"tic":stage_tic,"bls_input":stage_bls_input,
     "catalogue":stage_catalogue,"psf_targets":stage_psf_targets,
     "finalize":stage_finalize}[sys.argv[1]]()
