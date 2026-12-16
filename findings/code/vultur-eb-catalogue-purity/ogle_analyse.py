#!/usr/bin/env python3
"""Build ledger.csv + table.csv. Primary period-anchored gate per GATES.md."""
import json,math
import numpy as np,pandas as pd
OUT="."
def wilson(k,n):
    if n==0: return (np.nan,np.nan)
    p=k/n; z=1.96; den=1+z*z/n; c=(p+z*z/(2*n))/den
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return c-h,c+h
s=pd.read_csv(f"{OUT}/sample.csv"); b=pd.read_csv(f"{OUT}/bls_cloud.csv")
v=pd.read_csv(f"{OUT}/period_gate2.csv"); cat=pd.read_csv(f"{OUT}/catalogue.csv")
pr=pd.read_csv(f"{OUT}/prsa_match.csv"); psf=pd.read_csv(f"{OUT}/psf.csv")
sh=pd.read_csv(f"{OUT}/psf_shift.csv")
d=s.merge(b,on=["tic","stratum","group"],suffixes=("","_b")).merge(v,on="tic",suffixes=("","_v"))
d=d.merge(cat,on="tic",how="left").merge(pr,on="tic",how="left")
d["pmatch"]=[any(abs(r.period_d-r.cat_period_d*m)/(r.cat_period_d*m)<0.01
                 for m in (0.5,1,2)) if pd.notna(r.period_d) else False
             for _,r in d.iterrows()]
d["sh_max"]=d[["shuffle1_depth_ppm","shuffle2_depth_ppm"]].max(axis=1)
d["depth_ratio"]=d.v3_depth_ppm/d.sh_max
d["credible_amended"]=d.credible_v3.fillna(False).astype(bool)&(d.pmatch|(d.depth_ratio>1.5))
d=d.merge(psf[["tic","psf_verdict","offset_px","amp_snr","sigma_px","sectors_used"]],on="tic",how="left")
d=d.merge(sh[["tic","psf_verdict"]].rename(columns={"psf_verdict":"psf_shift_verdict"}),on="tic",how="left")
d.to_csv(f"{OUT}/ledger.csv",index=False)
pop=json.load(open(f"{OUT}/population.json"))["population_by_stratum"]
rows=[]
for strat,g in d.groupby("stratum"):
    meas=g[g.status=="ok"]; cred=meas[meas.credible_amended]
    ps=cred[cred.psf_verdict.notna()]; clean=int((ps.psf_verdict=="PSF-CLEAN").sum())
    lo,hi=wilson(len(cred),len(meas))
    rows.append(dict(stratum=strat,population=pop.get(strat,np.nan),sampled=len(g),
        measurable=len(meas),blind_credible=int(meas.credible.sum()),
        amended_credible=len(cred),purity=len(cred)/len(meas),purity_lo=lo,purity_hi=hi,
        pmatch=int(meas.pmatch.sum()),
        psf_tested=len(ps),psf_clean=clean,
        psf_offset=int((ps.psf_verdict=="PSF-OFFSET-FLAG").sum()),
        psf_inconclusive=int((ps.psf_verdict=="INCONCLUSIVE").sum()),
        psf_noresult=int((ps.psf_verdict=="NO-RESULT").sum()),
        median_offset_px=ps.offset_px.median(),
        localised_est=(len(cred)/len(meas))*(clean/len(ps)) if len(ps) else np.nan,
        shift_clean=int((ps.psf_shift_verdict=="PSF-CLEAN").sum()),
        vsx21=int((g.vsx_sep_arcsec<=21).sum()),vsx3=int((g.vsx_sep_arcsec<=3).sum()),
        vsx_shuffle21=int((g.vsx_shuffle_sep_arcsec<=21).sum()),
        asassn21=int((g.asassn_sep_arcsec<=21).sum()),asassn3=int((g.asassn_sep_arcsec<=3).sum()),
        prsa21=int((g.prsa_sep_arcsec<=21).sum()),prsa3=int((g.prsa_sep_arcsec<=3).sum())))
tab=pd.DataFrame(rows); tab.to_csv(f"{OUT}/table.csv",index=False)
a=tab[tab.stratum!="prsa-control"]
print(tab.to_string())
print("popw purity",np.average(a.purity,weights=a.population))
print("popw blind",np.average(a.blind_credible/a.measurable,weights=a.population))
print("popw localised",np.average(a.localised_est,weights=a.population))
print("popw pmatch",np.average(a.pmatch/a.measurable,weights=a.population))
o=d[d.group=="ogle"]; meas=o[o.status=="ok"]
print("ogle measurable",len(meas),"amended",int(meas.credible_amended.sum()),
      "blind",int(meas.credible.sum()),"pmatch",int(meas.pmatch.sum()))
print("psf ogle",o.psf_verdict.value_counts(dropna=False).to_dict())
print("psf shift ogle",o.psf_shift_verdict.value_counts(dropna=False).to_dict())
c=d[d.group=="prsa-control"]
print("control amended",int(c.credible_amended.sum()),"/",len(c),"blind",int(c.credible.sum()),
      "psf",c.psf_verdict.value_counts(dropna=False).to_dict(),
      "shift",c.psf_shift_verdict.value_counts(dropna=False).to_dict())
print("vsx ogle21",int((o.vsx_sep_arcsec<=21).sum()),"3",int((o.vsx_sep_arcsec<=3).sum()),
      "shuffle",int((o.vsx_shuffle_sep_arcsec<=21).sum()),
      "asassn21",int((o.asassn_sep_arcsec<=21).sum()),"3",int((o.asassn_sep_arcsec<=3).sum()),
      "prsa21 ogle",int((o.prsa_sep_arcsec<=21).sum()))
print("median v3 depth ppm by stratum"); print(meas.groupby("stratum").v3_depth_ppm.median())
print("median offset credible ogle",o[o.credible_amended].offset_px.median(),
      "control",c[c.credible_amended].offset_px.median())
assert len(d)==330 and d.tic.is_unique
print("recount ok ledger 330")
