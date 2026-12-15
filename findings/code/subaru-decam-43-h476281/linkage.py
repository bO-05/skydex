"""Conditional linkage diagnostic. For each block of nights integrate the astrometric likelihood against an illustrative sky/velocity prior via Laplace approximation."""
from projection import *
from itertools import combinations
from scipy.special import logsumexp
lines=Path("F.mpc").read_text().splitlines()
idx=np.unique([l[15:25] for l in lines],return_inverse=True)[1]+1
ts,O,U,E,N=measurements(lines)
epoch=ts[0]
grid=np.arange(-5,430,.5)
B=CubicSpline(grid,np.stack([eph[0,b].compute(epoch+grid).T/au for b in [10,1,2,3,4,5,6,7,8]],axis=1))
def rhs(dt,z):
    dr=B(dt)-z[:3]
    return np.r_[z[3:],mu*((masses/norm(dr,axis=1)**3)@dr)]
def parts(ns):
    if not ns:yield [];return
    for p in parts(ns[1:]):
        yield [ns[:1]]+p
        for i in range(len(p)):yield p[:i]+[ns[:1]+p[i]]+p[i+1:]
def fit(group,white,shared,speed,d0,scale):
    k=np.flatnonzero(np.isin(idx,group))
    t,o,u,e,n=[v[k] for v in [ts-epoch,O,U,E,N]]
    W=np.linalg.inv(cholesky(cov([lines[i] for i in k],white,shared),lower=True))
    pole=np.array([0.,-np.sin(np.radians(23.43929)),np.cos(np.radians(23.43929))])
    tangent=np.cross(pole,u[0]);tangent/=norm(tangent)
    mean=2.7*tangent
    def fun(x):
        a,b,d=x[:3];vel=x[3:]/1000
        t0=t[0]-d/173.144632675
        pos=o[0]+d*(u[0]+(e[0]*a+n[0]*b)/rad)
        sol=solve_ivp(rhs,(t0,t[-1]+.2),np.r_[pos,vel],dense_output=True,method='DOP853',rtol=2e-12,atol=1.e-14).sol
        dt=t
        for j in range(4):
            v=sol(dt)[:3].T-o
            dt=t-norm(v,axis=1)/173.144632675
        v/=norm(v,axis=1)[:,None]
        res=np.c_[(v*e).sum(1),(v*n).sum(1)].ravel()*rad
        return np.r_[W@res,(d-d0)/scale,(x[3:]-mean)/speed]
    def J(x):return approx_derivative(fun,x,abs_step=[.001,.001,1e-5,1e-6,1e-6,1e-6])
    x0=np.r_[0.,0.,29.,mean]
    result=least_squares(fun,x0,jac=J,x_scale='jac',bounds=([-100,-100,12,-12,-12,-12],[100,100,85,12,12,12]),max_nfev=250,ftol=1e-8)
    assert result.success
    x=result.x
    # Common data normalizing factor cancels. Per object the angular measure is in deg^2.
    q=result.fun@result.fun
    logZ=-q/2+np.log(2*np.pi)-np.log(scale*speed**3)-2*np.log(3600)-np.linalg.slogdet(result.jac.T@result.jac)[1]/2
    return logZ,x,q
def run(white,shared,speed,d0,scale):
    print('model',white,shared,speed,d0,scale,flush=True)
    P=list(parts((1,2,3,4)))
    assert len(P)==15
    Z={}
    for k in sorted(set(g for p in P for g in p)):
        z,x,q=fit(k,white,shared,speed,d0,scale)
        Z[k]=z
        print(k,round(z,2),x.round(3),round(q,2),flush=True)
    table=[]
    for rho in [5,50,500]:
        m=np.array([sum(Z[k] for k in p)+len(p)*np.log(rho) for p in P])
        pp=np.exp(m-logsumexp(m))
        print('per deg2',rho,[(str(p),round(pp[i],9)) for i,p in enumerate(P) if pp[i]>1e-9],flush=True)
        for i,p in enumerate(P):table.append([white,shared,speed,d0,scale,rho,str(p),m[i],pp[i]])
    return table
if __name__=='__main__':
    table=[]
    for args in [(.16,.1,1.25,40,12),(.25,.2,1.25,40,12),(.32,.25,.60,42,6),(.2,.10,2.,35,12)]:
        table+=run(*args)
        pd.DataFrame(table,columns=['white','night','v_sigma','d_mean','d_sigma','rho','groups','log_weight','conditional_weight']).to_csv('alternatives.csv',index=False)
