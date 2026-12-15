from history import *
cat=pd.read_csv('epochs.csv')
ids=[5207,5361,8365,8461]
t=cat.t.values
o=observer(t,cat.obs)
p=basis(cat.a.values,cat.d.values)[0]
from skyfield.api import load
from skyfield.data import mpc
from skyfield.constants import GM_SUN_Pitjeva_2005_km3_s2 as GM
ts=load.timescale()
db=mpc.load_comets_dataframe(open('CometEls.txt','rb'))
res=[]
for _,row in db.iterrows():
 body=mpc.comet_orbit(row,ts,GM)
 dt=t+2450000.0008
 for k in range(3):
    loc=body.at(ts.tt_jd(dt)).position.au.T-o
    r=np.linalg.norm(loc,axis=1)
    dt=t+2450000.0008-r/173.14463
 sep=np.arccos(np.clip(dot(p,loc)/r,-1,1))*asec
 res.append([row.designation,*sep])
out=pd.DataFrame(res,columns=['comet',*ids])
out.to_csv('fcomet.csv',index=False)
print(len(out),out.iloc[:,1:].min().round(1),out.isna().sum().sum())
