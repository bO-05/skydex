from history import *
def path(file,mjd):
 log=json.load(open(file))
 epoch=log['epoch_jd_tdb']
 tt=mjd+2400000.5008
 grid=np.arange(min(tt.min(),epoch)-8,max(tt.max(),epoch)+8,.5)
 B=CubicSpline(grid,np.stack([spk[0,b].compute(grid).T/au for b in [10,1,2,3,4,5,6,7,8]],axis=1))
 def rhs(t,z):
    dr=B(t)-z[:3]
    return np.r_[z[3:],mu*((M/norm(dr,axis=1)**3)@dr)]
 z=log['barycentric_icrf_au_au_per_day']
 o=(spk[0,3].compute(tt)+spk[3,399].compute(tt)).T/au
 v=np.zeros_like(o)
 for sign in [-1,1]:
    ix=(tt-epoch)*sign>=0
    if not ix.any():continue
    t=tt[ix]
    f=solve_ivp(rhs,(epoch,(grid[0] if sign==-1 else grid[-1])),z,dense_output=True,method='DOP853',rtol=1e-12,atol=1e-14).sol
    dt=t
    for _ in range(4):
        v[ix]=f(dt)[:3].T-o[ix]
        dt=t-norm(v[ix],axis=1)/173.14463
 ra,dec=np.degrees(erfa.c2s(v))
 return ra%360,dec
