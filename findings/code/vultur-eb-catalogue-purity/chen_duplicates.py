import json, math
import numpy as np, pandas as pd
from scipy.spatial import cKDTree

BASE="."  # run in a working directory holding the Chen inputs
pop=pd.read_csv(f"{BASE}/chen_eb_all.csv")
samp=pd.read_csv(f"{BASE}/sample.csv")
for df in (pop,samp):
    for c in ("RAJ2000","DEJ2000","Per","rmag","rAmp","gmag","gAmp"):
        if c in df: df[c]=pd.to_numeric(df[c],errors="coerce")
print("pop rows",len(pop),"types",pop.Type.value_counts(dropna=False).to_dict())
print("rmag NaN",pop.rmag.isna().sum(),"Per NaN",pop.Per.isna().sum(),"dup IDs",pop.ID.duplicated().sum())
print("sample rows",len(samp),samp.role.value_counts().to_dict())
print("sample IDs in pop:",samp.ID.isin(set(pop.ID)).sum())

def xyz(ra,dec):
    r=np.deg2rad(ra); d=np.deg2rad(dec)
    return np.column_stack([np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)])
def chord(arcsec): return 2*np.sin(np.deg2rad(arcsec/3600)/2)
def sep_arcsec(ch): return np.rad2deg(2*np.arcsin(np.minimum(ch/2,1)))*3600

P=xyz(pop.RAJ2000.values,pop.DEJ2000.values)
tree=cKDTree(P)
S=xyz(samp.RAJ2000.values,samp.DEJ2000.values)
pop_index={id:i for i,id in enumerate(pop.ID)}

rows=[]
balls=tree.query_ball_point(S,r=chord(10))
# nearest few for nearest-other
dists,idxs=tree.query(S,k=6)
for j,row in samp.iterrows():
    k=len(rows); self_i=pop_index.get(row.ID,-1)
    neigh=[i for i in balls[k] if i!=self_i]
    seps={}
    for i in neigh:
        ch=np.linalg.norm(P[i]-S[k]); seps[i]=float(sep_arcsec(ch))
    counts={r:sum(1 for s in seps.values() if s<=r) for r in (2,5,10)}
    # nearest other
    nn=None
    for d,i in zip(dists[k],idxs[k]):
        if i!=self_i:
            nn=(float(sep_arcsec(d)),i); break
    rec=dict(ID=row.ID,Type=row.Type,stratum=row.stratum,role=row.role,
             RAJ2000=row.RAJ2000,DEJ2000=row.DEJ2000,Per=row.Per,rmag=row.rmag,
             in_population=self_i>=0,
             n_other_2arcsec=counts[2],n_other_5arcsec=counts[5],n_other_10arcsec=counts[10],
             nearest_other_sep_arcsec=round(nn[0],3) if nn else None,
             nearest_other_ID=pop.ID.iloc[nn[1]] if nn else None,
             nearest_other_Type=pop.Type.iloc[nn[1]] if nn else None,
             nearest_other_Per=pop.Per.iloc[nn[1]] if nn else None,
             nearest_other_rmag=pop.rmag.iloc[nn[1]] if nn else None,
             nearest_other_rAmp=pop.rAmp.iloc[nn[1]] if nn else None)
    rows.append(rec)
dup=pd.DataFrame(rows)
dup.to_csv(f"{BASE}/duplicates.csv",index=False)
print(dup.groupby("role")[["n_other_2arcsec","n_other_5arcsec","n_other_10arcsec"]].agg(["sum","mean"]))
print("sample(role=sample) any within 2/5/10:",[(r,int((dup[dup.role=='sample'][f'n_other_{r}arcsec']>0).sum())) for r in (2,5,10)],"of 160")
print(dup.nsmallest(10,"nearest_other_sep_arcsec")[["ID","Type","role","nearest_other_sep_arcsec","nearest_other_ID","nearest_other_Type","nearest_other_Per","Per"]].to_string())

# Population duplicate fractions: full-population nearest-neighbour (k=2), exact
d2,_=tree.query(P,k=2,workers=-1)
nn_sep=sep_arcsec(d2[:,1])
pop["_nn_sep"]=nn_sep
stats={}
for label,sub in [("ALL",pop)]+[(t,g) for t,g in pop.groupby("Type")]:
    stats[label]={"n":len(sub)}
    for r in (2,5,10):
        stats[label][f"frac_nn_le_{r}arcsec"]=float((sub._nn_sep<=r).mean())
        stats[label][f"n_nn_le_{r}arcsec"]=int((sub._nn_sep<=r).sum())
    stats[label]["median_nn_sep_arcsec"]=float(sub._nn_sep.median())
print(json.dumps(stats,indent=1))

# Period/mag stats by Type
pstats={}
for label,sub in [("ALL",pop)]+[(t,g) for t,g in pop.groupby("Type")]:
    pstats[label]={
      "n":len(sub),
      "median_Per_d":float(sub.Per.median()),"Per_p10":float(sub.Per.quantile(.1)),"Per_p90":float(sub.Per.quantile(.9)),
      "median_rmag":float(sub.rmag.median()),"median_rAmp":float(sub.rAmp.median()),
      "frac_Per_lt_0.25d":float((sub.Per<0.25).mean()),
      "frac_Per_gt_10d":float((sub.Per>10).mean()),
      "frac_alias_0.5d_pm0.01":float(((sub.Per-0.5).abs()<0.01).mean()),
      "frac_alias_1.0d_pm0.01":float(((sub.Per-1.0).abs()<0.01).mean()),
      "frac_alias_either":float((((sub.Per-0.5).abs()<0.01)|((sub.Per-1.0).abs()<0.01)).mean()),
      "n_Per_lt_0.25d":int((sub.Per<0.25).sum()),"n_Per_gt_10d":int((sub.Per>10).sum()),
      "n_alias_either":int((((sub.Per-0.5).abs()<0.01)|((sub.Per-1.0).abs()<0.01)).sum()),
    }
print(json.dumps(pstats,indent=1))
json.dump({"duplicate_population":stats,"period_mag":pstats,
           "method":"full population cKDTree unit-sphere, k=2 nearest neighbour, exact; sampled counts query_ball_point 10arcsec"},
          open(f"{BASE}/duplicates_stats.json","w"),indent=1)
# exact-duplicate-position pairs check
print("pairs nn<=1arcsec:",int((nn_sep<=1).sum()),"<=0.5:",int((nn_sep<=0.5).sum()))
close=pop[pop._nn_sep<=5].sort_values("_nn_sep")
print(close[["ID","Type","Per","rmag","_nn_sep"]].head(15).to_string())
