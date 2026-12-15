import pandas as pd, numpy as np, urllib.parse, urllib.request, io, json
BASE="."  # run in a working directory holding the Chen inputs
df=pd.read_csv(f"{BASE}/chen_eb_all.csv")
for c in ["RAJ2000","DEJ2000","Per","T0","gmag","rmag","Ng","Nr","gAmp","rAmp"]:
    df[c]=pd.to_numeric(df[c],errors='coerce')
df=df.dropna(subset=["RAJ2000","DEJ2000","Per","rmag"]).copy()
def magbin(m):
    return "<=14" if m<=14 else "14-16" if m<=16 else "16-18" if m<=18 else ">18"
df["stratum"]=df.Type+"|"+df.rmag.map(magbin)
pop=df.stratum.value_counts().to_dict()
rng=np.random.default_rng(20261214)
rows=[]
for stratum,g in sorted(df.groupby("stratum")):
    idx=rng.choice(g.index.values,size=20,replace=False)
    s=g.loc[idx].copy(); s["role"]="sample"; rows.append(s)
    print(stratum,"pop",len(g),"sampled",len(s))
sample=pd.concat(rows,ignore_index=True)
# SR negative controls
cols="ID,RAJ2000,DEJ2000,Per,T0,gmag,rmag,Ng,Nr,gAmp,rAmp,Type"
params={"-source":"J/ApJS/249/18/table2","-out":cols,"-out.max":"1000000","Type":"SR","rmag":"14..17"}
url="https://vizier.idia.ac.za/viz-bin/asu-tsv?"+urllib.parse.urlencode(params)
req=urllib.request.Request(url,headers={"User-Agent":"vultur-chen-purity/1.0"})
data=urllib.request.urlopen(req,timeout=300).read().decode(errors='replace')
lines=[l for l in data.splitlines() if l and not l.startswith('#')]
sr=pd.read_csv(io.StringIO("\n".join([lines[0]]+lines[3:])),sep='\t')
for c in ["RAJ2000","DEJ2000","Per","T0","gmag","rmag","Ng","Nr","gAmp","rAmp"]:
    sr[c]=pd.to_numeric(sr[c],errors='coerce')
sr=sr.dropna(subset=["RAJ2000","DEJ2000","Per","rmag"])
print("SR pool rmag14-17",len(sr))
rng2=np.random.default_rng(20261215)
ctrl=sr.iloc[rng2.choice(len(sr),size=20,replace=False)].copy()
ctrl["stratum"]="SR_control"; ctrl["role"]="sr_control"
out=pd.concat([sample,ctrl],ignore_index=True)
out.to_csv(f"{BASE}/sample.csv",index=False)
json.dump({"population":pop,"total":int(len(df))},open(f"{BASE}/population.json","w"),indent=1)
print(out.role.value_counts()); print(pop)
