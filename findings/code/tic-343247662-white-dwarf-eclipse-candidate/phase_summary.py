"""Aggregate a locally regenerated ATLAS fold into phase bins of 0.005.
Run with the _folded.csv path and destination CSV. No server rows exported.
"""
import sys
import numpy as np
import pandas as pd
d=pd.read_csv(sys.argv[1])
d["bin"]=np.floor(200*d.phase).astype(int)
d["weight"]=d.duJy.astype(float)**-2
d["wf"]=d.weight*d.uJy
g=d.groupby(["F","bin"]).agg(n=("phase","size"),w=("weight","sum"),wf=("wf","sum"))
g["phase_mid"]=(g.index.get_level_values("bin")+0.5)/200
g["mean_uJy"]=g.wf/g.w
g["formal_se_uJy"]=1/np.sqrt(g.w)
g.loc[g.n>=2,["n","phase_mid","mean_uJy","formal_se_uJy"]].to_csv(sys.argv[2],float_format="%.8g")
