from verify import *
from scipy.optimize._numdiff import approx_derivative
from scipy.linalg import block_diag, cholesky,solve_triangular
import pandas as pd
def measurements(lines):
    jd,a,d=np.array([parse(l) for l in lines]).T
    time=Time(jd,format='jd',scale='utc')
    t=time.tdb.jd
    lon,c,s=np.array([sites[l[77:80]] for l in lines]).T
    theta=np.radians(lon)
    fixed=np.c_[c*np.cos(theta),c*np.sin(theta),s]*6378.137/au
    mat=erfa.c2t06a(time.tt.jd1,time.tt.jd2,time.ut1.jd1,time.ut1.jd2,0.,0.)
    obs=(eph[0,3].compute(t)+eph[3,399].compute(t)).T/au+np.einsum('nji,nj->ni',mat,fixed)
    u=erfa.s2c(np.radians(a),np.radians(d))
    east=erfa.s2c(np.radians(a+90),np.zeros(len(a)))
    return t,obs,u,east,np.cross(u,east)
def cov(lines,white,shared):
    n=np.array([l[15:25] for l in lines])
    return np.kron(np.eye(len(n))*white**2+shared**2*(n[:,None]==n),np.eye(2))
def read(k):return Path('cases/'+k+'.mpc').read_text().splitlines()
def xyz(v):
    ra,dec=np.degrees(erfa.c2s(v))
    return np.stack([ra%360,dec],axis=-1)
def make(lines):
    t,obs,u,e,n=measurements(lines)
    epoch=2457500.5
    grid=np.arange(-1400,4,.5)
    B=CubicSpline(grid,np.stack([eph[0,b].compute(epoch+grid).T/au for b in [10,1,2,3,4,5,6,7,8]],axis=1))
    def rhs(dt,z):
        dr=B(dt)-z[:3]
        return np.r_[z[3:],mu*((masses/norm(dr,axis=1)**3)@dr)]
    def pred(z,m):
        tm,ob,*_=m
        days=tm-epoch
        sol=solve_ivp(rhs,(0.,days.min()-2),z,dense_output=True,method='DOP853',rtol=2e-12,atol=1e-14).sol
        dt=days
        for _ in range(4):
            v=sol(dt)[:3].T-ob
            dt=days-norm(v,axis=1)/173.144632675
        return v/norm(v,axis=1)[:,None]
    def err(z,m=(t,obs,u,e,n)):
        v=pred(z,m)
        return np.c_[(m[3]*v).sum(1),(m[4]*v).sum(1)].ravel()*rad
    def initialize(r):
        pos=obs[-1]+r*u[-1]
        start=obs[0]+u[0]*(r+(obs[-1]-obs[0])@u[-1])
        vel=(pos-start)/np.ptp(t)
        return np.r_[pos+vel*(epoch-t[-1]+r/173.145),vel]
    def orbit(z):
        rot=erfa.rx(np.radians(23.439291111),np.eye(3))
        R=rot@(z[:3]-B(0)[0]);V=rot@(z[3:]-B(0,1)[0])
        h=np.cross(R,V); ecc=norm(np.cross(V,h)/mu-R/norm(R))
        return [norm(R),1/(2/norm(R)-V@V/mu),ecc,np.degrees(np.arccos(h[2]/norm(h))),norm(V)/np.sqrt(2*mu/norm(R))]
    return epoch,pred,err,initialize,orbit
def jac(f,z):
    return approx_derivative(f,z,abs_step=[1.e-6]*3+[1.e-9]*3)
def solve(f,C,init):
    W=solve_triangular(cholesky(C,lower=True),np.eye(len(C)),lower=True)
    def r(z):return W@f(z)
    ans=least_squares(r,init,x_scale='jac',max_nfev=250,ftol=1e-10)
    assert ans.success
    z=ans.x
    V=np.linalg.pinv(W@jac(f,z))
    return z,V@V.T,ans.fun@ans.fun
