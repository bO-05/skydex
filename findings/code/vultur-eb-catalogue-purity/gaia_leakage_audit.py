#!/usr/bin/env python3
"""Gaia ECL gate-leakage control. Gates frozen in GATES.md 2026-12-14.
Population Ovr prob_ecl>=0.9, best_class != ECL: strata named-other vs null-best.
Identical pool pixels / TIC / BLS credible gate / PSF as parent census."""
import os,sys,json,warnings,time
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
BASE="."; OUT="."
os.makedirs(OUT,exist_ok=True)

def tap():
    import pyvo
    return pyvo.dal.TAPService("https://gea.esac.esa.int/tap-server/tap")
def run(svc,q,label):
    for a in range(3):
        try: return svc.run_async(q).to_table().to_pandas()
        except Exception as e:
            print(label,"fail",a,str(e)[:200],flush=True); time.sleep(15*(a+1))
    raise SystemExit(f"FAILED {label}")

def stage_population():
    svc=tap(); out={}
    queries={
      "ecl_best_pge09":"classifier_best_class_name='ECL' AND prob_ecl>=0.9",
      "named_other_pge09":"classifier_best_class_name IS NOT NULL AND classifier_best_class_name<>'ECL' AND prob_ecl>=0.9",
      "null_best_pge09":"classifier_best_class_name IS NULL AND prob_ecl>=0.9",
      "named_other_pge099":"classifier_best_class_name IS NOT NULL AND classifier_best_class_name<>'ECL' AND prob_ecl>=0.99",
      "null_best_pge099":"classifier_best_class_name IS NULL AND prob_ecl>=0.99",
    }
    for k,cond in queries.items():
        d=run(svc,f"""SELECT COUNT(*) AS n FROM gaiadr4.vari_classifier_result
            WHERE classifier_name='Ovr' AND {cond}""",k)
        out[k]=int(d.n.iloc[0]); print(k,out[k],flush=True)
    d=run(svc,"""SELECT classifier_best_class_name AS best_class, COUNT(*) AS n
        FROM gaiadr4.vari_classifier_result WHERE classifier_name='Ovr'
        AND prob_ecl>=0.9 AND classifier_best_class_name IS NOT NULL
        AND classifier_best_class_name<>'ECL'
        GROUP BY classifier_best_class_name ORDER BY n DESC""","breakdown")
    out["named_other_breakdown"]={str(r.best_class):int(r.n) for r in d.itertuples()}
    print(out["named_other_breakdown"],flush=True)
    json.dump(out,open(f"{OUT}/population.json","w"),indent=1)

def stage_pool():
    svc=tap(); rng=np.random.default_rng(20261214)  # identical pixels to parent
    pix=rng.choice(12*4**8,size=4000,replace=False); W=2**43
    pools=[]
    for i in range(0,len(pix),250):
        conds=" OR ".join(f"(source_id>={int(x)*W} AND source_id<{(int(x)+1)*W})" for x in pix[i:i+250])
        q=f"""SELECT source_id, classifier_best_class_name AS best_class, prob_ecl,
        prob_ea_eb, prob_ew, prob_ell, used_in_training
        FROM gaiadr4.vari_classifier_result
        WHERE classifier_name='Ovr' AND prob_ecl>=0.9
        AND (classifier_best_class_name IS NULL OR classifier_best_class_name<>'ECL')
        AND ({conds})"""
        d=run(svc,q,f"pool {i}"); pools.append(d); print("pool",i,len(d),flush=True)
    pool=pd.concat(pools,ignore_index=True).drop_duplicates("source_id")
    blank=pool.best_class.isna()|(pool.best_class.astype(str).str.strip()=="")|(pool.best_class.astype(str)=="nan")
    pool["stratum"]=np.where(blank,"null-best","named-other")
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
        {"n":len(d),"g_le16_n":int((d.phot_g_mean_mag<=16).sum()),
         "g_le16_frac":float((d.phot_g_mean_mag<=16).mean()),
         "g_med":float(d.phot_g_mean_mag.median()),
         "prob_med":float(d.prob_ecl.median()),
         "prob_ge099":int((d.prob_ecl>=0.99).sum())}),include_groups=False),flush=True)
    print("named pool best_class:\n",pool[pool.stratum=="named-other"].best_class.value_counts().to_string(),flush=True)
    print("named G<=16 best_class:\n",pool[(pool.stratum=="named-other")&(pool.phot_g_mean_mag<=16)].best_class.value_counts().to_string(),flush=True)
    # Amendment: enumerate named-other in full (pop only 8,523)
    d=run(svc,"""SELECT source_id, classifier_best_class_name AS best_class, prob_ecl,
        prob_ea_eb, prob_ew, prob_ell, used_in_training
        FROM gaiadr4.vari_classifier_result
        WHERE classifier_name='Ovr' AND prob_ecl>=0.9
        AND classifier_best_class_name IS NOT NULL
        AND classifier_best_class_name<>'ECL'""","named full")
    print("named full",len(d),flush=True)
    d["stratum"]="named-other"; rows=[]; ids=d.source_id.astype(np.int64).tolist()
    for i in range(0,len(ids),5000):
        chunk=",".join(map(str,ids[i:i+5000]))
        rows.append(run(svc,f"""SELECT source_id, ra, dec, phot_g_mean_mag,
            phot_variable_best_class FROM gaiadr4.gaia_source
            WHERE source_id IN ({chunk})""",f"named src {i}")); print("named src",i,flush=True)
    d=d.merge(pd.concat(rows,ignore_index=True),on="source_id",how="left")
    d.to_csv(f"{OUT}/pool_named_full.csv",index=False)
    print("named full G<=16",int((d.phot_g_mean_mag<=16).sum()),"/",len(d),
          "G med",float(d.phot_g_mean_mag.median()),flush=True)
    print(d[d.phot_g_mean_mag<=16].best_class.value_counts().to_string(),flush=True)

def stage_pool_expand():
    """Null eligible expansion v2: 12k extra pixels seed 20261218, no join."""
    svc=tap(); rng=np.random.default_rng(20261218)
    pix=rng.choice(12*4**8,size=36000,replace=False)[:12000]; W=2**43
    rows=[]; denom=0
    for i in range(0,len(pix),500):
        conds=" OR ".join(f"(source_id>={int(x)*W} AND source_id<{(int(x)+1)*W})" for x in pix[i:i+500])
        d=run(svc,f"""SELECT source_id, classifier_best_class_name AS best_class,
            prob_ecl, prob_ea_eb, prob_ew, prob_ell, used_in_training
            FROM gaiadr4.vari_classifier_result
            WHERE classifier_name='Ovr' AND prob_ecl>=0.9
            AND classifier_best_class_name IS NULL AND ({conds})""",f"expand {i}")
        denom+=len(d)
        if len(d):
            ids=d.source_id.astype("int64").tolist(); src=[]
            for j in range(0,len(ids),5000):
                chunk=",".join(map(str,ids[j:j+5000]))
                src.append(run(svc,f"""SELECT source_id, ra, dec, phot_g_mean_mag,
                    phot_variable_best_class FROM gaiadr4.gaia_source
                    WHERE source_id IN ({chunk})""",f"expand src {i} {j}"))
            d=d.merge(pd.concat(src,ignore_index=True),on="source_id",how="left")
            rows.append(d[d.phot_g_mean_mag<=16])
        elig=pd.concat(rows,ignore_index=True).drop_duplicates("source_id") if rows else pd.DataFrame()
        print("expand",i,"denom_cum",denom,"elig_cum",len(elig),flush=True)
        if len(elig):
            elig.assign(stratum="null-best").to_csv(f"{OUT}/pool_null_eligible.csv",index=False)
        json.dump({"denominator":denom,"pixels_done":int(i+500)},
                  open(f"{OUT}/pool_null_expand_meta.json","w"),indent=1)
    print("expand done denom",denom,flush=True)

def stage_sample():
    pool=pd.read_csv(f"{OUT}/pool.csv")
    rng=np.random.default_rng(20261217); rows=[]; meta={}
    named_full=pd.read_csv(f"{OUT}/pool_named_full.csv")
    null_orig=pool[(pool.stratum=="null-best")&(pool.phot_g_mean_mag<=16)]
    if os.path.exists(f"{OUT}/pool_null_eligible.csv"):
        null_elig=pd.read_csv(f"{OUT}/pool_null_eligible.csv")
        null_elig=pd.concat([null_orig,null_elig],ignore_index=True).drop_duplicates("source_id")
    else:
        null_elig=null_orig
    elig={"named-other":named_full[named_full.phot_g_mean_mag<=16],
          "null-best":null_elig}
    take={s:min(50,len(elig[s])) for s in elig}
    # frozen fallback: top up other stratum to total 100
    short=100-sum(take.values())
    for s in ["named-other","null-best"]:
        if short>0:
            add=min(short,len(elig[s])-take[s]); take[s]+=add; short-=add
    pop=json.load(open(f"{OUT}/population.json")) if os.path.exists(f"{OUT}/population.json") else {}
    for s in ["named-other","null-best"]:
        if s=="named-other":
            sub=named_full; frac=float((sub.phot_g_mean_mag<=16).mean()); pool_n=len(sub)
        else:
            denom=int((pool.stratum=="null-best").sum())
            if os.path.exists(f"{OUT}/pool_null_expand_meta.json"):
                denom+=json.load(open(f"{OUT}/pool_null_expand_meta.json"))["denominator"]
            pool_n=denom; frac=len(elig[s])/denom if denom else np.nan
        popn=pop.get("named_other_pge09" if s=="named-other" else "null_best_pge09")
        meta[s]={"population":popn,"pool_n":int(pool_n),"g_le16_frac":frac,
                 "auditable_pop_est":(popn*frac if popn else None),
                 "pool_g_le16":len(elig[s]),"sampled":int(take[s])}
        samp=elig[s].sample(n=take[s],random_state=int(rng.integers(1e9))).copy()
        samp["group"]="leakage"; rows.append(samp)
    samp=pd.concat(rows,ignore_index=True)
    samp.to_csv(f"{OUT}/sample.csv",index=False)
    json.dump(meta,open(f"{OUT}/sample_meta.json","w"),indent=1)
    print(meta,flush=True)
    print(samp.groupby("stratum").agg(n=("source_id","size"),prob_med=("prob_ecl","median"),
          prob_ge099=("prob_ecl",lambda x:int((x>=0.99).sum())),
          g_med=("phot_g_mean_mag","median")),flush=True)
    print(samp[samp.stratum=="named-other"].best_class.value_counts().to_string(),flush=True)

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
    # merged file for sandbox BLS (ra_deg/dec_deg naming as parent)
    tic=pd.read_csv(path); m=samp.join(tic.set_index("idx"))
    m=m.rename(columns={"ra":"ra_deg","dec":"dec_deg"})
    m.to_csv(f"{OUT}/sample_merged.csv",index=False)
    print("tic matched",int(m.tic.notna().sum()),"/",len(m),
          m.groupby("stratum").tic.apply(lambda x:int(x.notna().sum())).to_dict(),flush=True)

def stage_eb():
    svc=tap(); samp=pd.read_csv(f"{OUT}/sample.csv")
    ids=[int(x) for x in samp.source_id.dropna().unique()]; rows=[]
    for i in range(0,len(ids),5000):
        chunk=",".join(map(str,ids[i:i+5000]))
        rows.append(run(svc,f"""SELECT source_id, classification_score, frequency,
            derived_primary_ecl_depth FROM gaiadr4.vari_eclipsing_binary
            WHERE source_id IN ({chunk})""",f"eb {i}"))
    eb=pd.concat(rows,ignore_index=True) if rows else pd.DataFrame(
        columns=["source_id","classification_score","frequency","derived_primary_ecl_depth"])
    eb.to_csv(f"{OUT}/eb_table.csv",index=False)
    print("in vari_eclipsing_binary",len(eb),"/",len(samp),flush=True)

def wilson(k,n):
    if n==0: return (np.nan,np.nan)
    z=1.96; p=k/n; d=1+z*z/n
    c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0,c-h),min(1,c+h))

def stage_finalize():
    samp=pd.read_csv(f"{OUT}/sample_merged.csv")
    bls=pd.read_csv(f"{OUT}/bls.csv")
    led=samp.merge(bls.drop(columns=[c for c in ["stratum","group","tmag"] if c in bls.columns]),
                   on="tic",how="left",suffixes=("","_bls"))
    led["measurable"]=(led.status=="ok")
    led["credible"]=led.credible.fillna(False).astype(bool)&led.measurable
    if os.path.exists(f"{OUT}/eb_table.csv"):
        eb=pd.read_csv(f"{OUT}/eb_table.csv")
        led=led.merge(eb,on="source_id",how="left")
        led["in_eb_table"]=led.classification_score.notna()
    if os.path.exists(f"{OUT}/psf.csv"):
        psf=pd.read_csv(f"{OUT}/psf.csv")
        main=psf[~psf.group.str.endswith("-shift")].drop_duplicates("tic")
        led=led.merge(main[["tic","psf_verdict","offset_px","amp_snr","sectors_used"]],
                      on="tic",how="left")
    led.to_csv(f"{OUT}/ledger.csv",index=False)
    meta=json.load(open(f"{OUT}/sample_meta.json")); rows=[]
    for name in ["named-other","null-best"]:
        d=led[led.stratum==name]; meas=d[d.measurable]
        k=int(meas.credible.sum()); n=len(meas); lo,hi=wilson(k,n)
        psf_t=meas[meas.psf_verdict.notna()] if "psf_verdict" in meas else meas.iloc[0:0]
        clean=int((psf_t.psf_verdict=="PSF-CLEAN").sum()) if len(psf_t) else 0
        rows.append(dict(stratum=name,sampled=len(d),tic_matched=int(d.tic.notna().sum()),
            measurable=n,credible=k,purity=k/n if n else np.nan,ci_lo=lo,ci_hi=hi,
            psf_tested=len(psf_t),psf_clean=clean,
            psf_offset=int((psf_t.psf_verdict=="PSF-OFFSET-FLAG").sum()) if len(psf_t) else 0,
            psf_inconclusive=int((psf_t.psf_verdict=="INCONCLUSIVE").sum()) if len(psf_t) else 0,
            psf_no_result=int((psf_t.psf_verdict=="NO-RESULT").sum()) if len(psf_t) else 0,
            localised_est=(k/n)*(clean/len(psf_t)) if n and len(psf_t) else np.nan,
            population=meta[name]["population"],auditable_pop_est=meta[name]["auditable_pop_est"],
            pool_n=meta[name]["pool_n"],pool_g_le16=meta[name]["pool_g_le16"],
            prob_med=float(d.prob_ecl.median()),prob_ge099=int((d.prob_ecl>=0.99).sum()),
            g_med=float(d.phot_g_mean_mag.median()),
            in_eb_table=int(d.in_eb_table.sum()) if "in_eb_table" in d else 0,
            credible_in_eb=int(meas[meas.credible].in_eb_table.sum()) if "in_eb_table" in meas else 0,
            method_qlp=int((meas.method=="qlp").sum()) if "method" in meas else 0,
            method_tesscut=int((meas.method=="tesscut").sum()) if "method" in meas else 0))
    # combined row
    d=led; meas=d[d.measurable]; k=int(meas.credible.sum()); n=len(meas); lo,hi=wilson(k,n)
    psf_t=meas[meas.psf_verdict.notna()] if "psf_verdict" in meas else meas.iloc[0:0]
    clean=int((psf_t.psf_verdict=="PSF-CLEAN").sum()) if len(psf_t) else 0
    rows.append(dict(stratum="combined",sampled=len(d),tic_matched=int(d.tic.notna().sum()),
        measurable=n,credible=k,purity=k/n if n else np.nan,ci_lo=lo,ci_hi=hi,
        psf_tested=len(psf_t),psf_clean=clean,
        psf_offset=int((psf_t.psf_verdict=="PSF-OFFSET-FLAG").sum()) if len(psf_t) else 0,
        psf_inconclusive=int((psf_t.psf_verdict=="INCONCLUSIVE").sum()) if len(psf_t) else 0,
        psf_no_result=int((psf_t.psf_verdict=="NO-RESULT").sum()) if len(psf_t) else 0,
        localised_est=(k/n)*(clean/len(psf_t)) if n and len(psf_t) else np.nan,
        population=sum(meta[s]["population"] or 0 for s in meta),
        auditable_pop_est=sum(meta[s]["auditable_pop_est"] or 0 for s in meta),
        pool_n=sum(meta[s]["pool_n"] for s in meta),
        pool_g_le16=sum(meta[s]["pool_g_le16"] for s in meta),
        prob_med=float(d.prob_ecl.median()),prob_ge099=int((d.prob_ecl>=0.99).sum()),
        g_med=float(d.phot_g_mean_mag.median()),
        in_eb_table=int(d.in_eb_table.sum()) if "in_eb_table" in d else 0,
        credible_in_eb=int(meas[meas.credible].in_eb_table.sum()) if "in_eb_table" in meas else 0,
        method_qlp=int((meas.method=="qlp").sum()) if "method" in meas else 0,
        method_tesscut=int((meas.method=="tesscut").sum()) if "method" in meas else 0))
    tab=pd.DataFrame(rows); tab.to_csv(f"{OUT}/table.csv",index=False)
    print(tab.to_string(),flush=True)
    # best_class breakdown: sample / measurable / credible / psf-clean
    led["best_label"]=led.best_class.fillna("NULL").astype(str).replace({"":"NULL","nan":"NULL"})
    bd=led.groupby(["stratum","best_label"]).apply(lambda d: pd.Series(
        {"sampled":len(d),"measurable":int(d.measurable.sum()),
         "credible":int(d.credible.sum()),
         "psf_tested":int(d.psf_verdict.notna().sum()) if "psf_verdict" in d else 0,
         "psf_clean":int((d.psf_verdict=="PSF-CLEAN").sum()) if "psf_verdict" in d else 0}),
        include_groups=False).reset_index()
    bd.to_csv(f"{OUT}/best_class_breakdown.csv",index=False)
    print(bd.to_string(),flush=True)
    if os.path.exists(f"{OUT}/psf.csv"):
        psf=pd.read_csv(f"{OUT}/psf.csv")
        print("PSF all:\n",psf.groupby(["group","psf_verdict"]).size().to_string(),flush=True)
        sh=psf[psf.group.str.endswith("-shift")]
        print(f"shift clean {int((sh.psf_verdict=='PSF-CLEAN').sum())}/{len(sh)}",flush=True)
    print("ledger",len(led),"unique source",led.source_id.nunique(),
          "unique tic",led.tic.nunique(),flush=True)
    print("status counts:\n",led.status.fillna("no-tic").value_counts().to_string(),flush=True)

if __name__=="__main__":
    {"population":stage_population,"pool":stage_pool,"sample":stage_sample,
     "pool_expand":stage_pool_expand,"tic":stage_tic,"eb":stage_eb,"finalize":stage_finalize}[sys.argv[1]]()
