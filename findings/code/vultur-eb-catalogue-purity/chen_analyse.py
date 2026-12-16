import pandas as pd, numpy as np, json, math
BASE="."  # run in a working directory holding the Chen inputs
sample=pd.read_csv(f"{BASE}/sample.csv")
cat=pd.read_csv(f"{BASE}/catalogue.csv")
lc=pd.read_csv(f"{BASE}/lc_fold.csv")
sens=pd.read_csv(f"{BASE}/lc_fold_sensitivity_merged1arcsec.csv")
dup=pd.read_csv(f"{BASE}/duplicates.csv")
pop=json.load(open(f"{BASE}/population.json"))["population"]
def wilson(k,n):
    if n==0: return (np.nan,np.nan)
    p=k/n; z=1.96; d=1+z*z/n; c=p+z*z/(2*n); h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))
    return ((c-h)/d,(c+h)/d)
m=sample.merge(cat,on="ID",how="left").merge(
    lc[["ID","credible","unmeasurable_reason","depth_mag","depth_snr","alias_flag"]].rename(columns={"credible":"credible_frozen","depth_mag":"depth_frozen","depth_snr":"depth_snr_frozen","alias_flag":"alias_frozen","unmeasurable_reason":"unmeas_frozen"}),on="ID",how="left").merge(
    sens[["ID","credible","unmeasurable_reason","depth_mag","depth_err","depth_snr","shift_depth_mag","odd_even_ratio","alias_flag","n_clean","n_in_eclipse","n_oids_merged"]].rename(columns={"credible":"credible_merged","depth_mag":"depth_merged","alias_flag":"alias_merged","unmeasurable_reason":"unmeas_merged"}),on="ID",how="left").merge(dup,on="ID",how="left",suffixes=("","_dup"))
s=m[m.role=="sample"].copy()
s["measurable_merged"]=s.unmeas_merged.isna()|(s.unmeas_merged=="")
s["measurable_frozen"]=s.unmeas_frozen.isna()|(s.unmeas_frozen=="")
s["localised_clean"]=s.credible_merged & (~s.capable_neigh_5as.fillna(True)) & (s.gaia_nearest_sep<=2)
rows=[]
for stratum,g in sorted(s.groupby("stratum")):
    gm=g[g.measurable_merged]; gf=g[g.measurable_frozen]
    k=int(gm.credible_merged.sum()); n=len(gm); lo,hi=wilson(k,n)
    kl=int(gm.localised_clean.sum())
    rows.append(dict(stratum=stratum,population=pop[stratum],sampled=len(g),measurable=n,
        credible=k,purity=k/n if n else np.nan,ci_lo=lo,ci_hi=hi,
        localised=kl,localised_purity=kl/n if n else np.nan,
        frozen_credible=int(gf.credible_frozen.sum()),frozen_measurable=len(gf),
        frozen_purity=float(gf.credible_frozen.mean()) if len(gf) else np.nan,
        capable_neigh=int(g.capable_neigh_5as.sum()),gaia_eb=int(g.gaia_eb_match.sum()),
        asassn=int(g.asassn_match.sum()),vsx=int(g.vsx_match.sum()),alias=int(gm.alias_merged.sum())))
tab=pd.DataFrame(rows); tab.to_csv(f"{BASE}/table.csv",index=False)
print(tab.to_string())
tot_pop=sum(pop.values())
for col in ["purity","localised_purity","frozen_purity"]:
    w=sum(r.population/tot_pop*getattr(r,col) for r in tab.itertuples())
    print("pop-weighted",col,round(w,4))
for typ,g in s.groupby("Type"):
    gm=g[g.measurable_merged]
    print(typ,"merged",int(gm.credible_merged.sum()),"/",len(gm),"localised",int(gm.localised_clean.sum()),
          "capable",int(g.capable_neigh_5as.sum()),"gaia_eb",int(g.gaia_eb_match.sum()),"asassn",int(g.asassn_match.sum()))
sr=m[m.role=="sr_control"]
print("SR merged credible",int(sr.credible_merged.sum()),"/",len(sr),"frozen",int(sr.credible_frozen.sum()))
print("shuffle",int(s.shuffle_vsx_match.sum()),int(s.shuffle_asassn_match.sum()),int(s.shuffle_gaia_eb_match.sum()))
print("cone errors",int(s.cone_errors.sum()))
# failure reasons merged
fail=s[s.measurable_merged & ~s.credible_merged]
print("merged failures",len(fail),"depth<0.08",int((fail.depth_merged<0.08).sum()),"median depth fail",fail.depth_merged.median(),"median depth credible",s[s.credible_merged].depth_merged.median())
m.to_csv(f"{BASE}/ledger.csv",index=False)
print("ledger rows",len(m))
