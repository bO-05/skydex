from pathlib import Path
import json
from geometry import *
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
import pandas as pd
M=np.array([1,1/6023600,1/408524,1/328901,1/3098708,1/1047.349,1/3497.9,1/22902.98,1/19412.24])
norm=np.linalg.norm
def archive(log,since=2453000):
 epoch=log['epoch_jd_tdb']
 grid=np.arange(since-8,epoch+505,1)
 B=CubicSpline(grid,np.stack([spk[0,b].compute(grid).T/au for b in [10,1,2,3,4,5,6,7,8]],axis=1))
 def rhs(t,z):
    dr=B(t)-z[:3]
    return np.r_[z[3:],mu*((M/norm(dr,axis=1)**3)@dr)]
 z=log['barycentric_icrf_au_au_per_day']
 f=solve_ivp(rhs,(epoch,since-5),z,dense_output=True,method='DOP853',rtol=1e-12,atol=1e-14).sol
 def predict(jd):
    t=jd+.0008
    obs=(spk[0,3].compute(t)+spk[3,399].compute(t)).T/au
    dt=t
    for _ in range(3):
        v=f(dt)[:3].T-obs
        dt=t-norm(v,axis=1)/173.14463
    return v/norm(v,axis=1)[:,None]
 return predict
if __name__=='__main__':
 log=json.load(open('../rubin-subaru.json'))
 predict=archive(log,2449750)
 jd=np.arange(2449750.,2460790.6,.25)
 ra,dec=np.degrees(erfa.c2s(predict(jd)))
 out=pd.DataFrame(dict(t=jd,ra=ra%360,dec=dec))
 out.to_csv('history.csv',index=False)
 for year in range(2005,2026):
    j=Time(str(year)+'-04-01').jd
    print(year,out.iloc[(out.t-j).abs().argmin()].round(5).to_list())
