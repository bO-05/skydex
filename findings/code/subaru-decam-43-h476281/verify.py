"""Independent refit of the candidate links from the included MPC 80-column lines.
Run from this directory. DE421 from skyfield-data is local. No network calls.
"""
from pathlib import Path
from importlib.util import find_spec
import csv, json
import numpy as np
import erfa
from astropy.time import Time
from astropy.utils import iers
from jplephem.spk import SPK
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

iers.conf.auto_download=False
eph=SPK.open(str(Path(find_spec('skyfield_data').origin).parent/'data/de421.bsp'))
au=149597870.7
mu=.000295912208286
masses=np.array([1,1/6023600,1/408524,1/328901,1/3098708,1/1047.349,1/3497.9,1/22902.98,1/19412.24])
rad=206264.806247
norm=np.linalg.norm
sites={l[:3]:[float(l[4:13]),float(l[13:21]),float(l[21:30])] for l in Path('sites.txt').read_text().splitlines()}
def parse(l):
    assert len(l)==80
    t=Time(l[15:25].replace(' ','-'),scale='utc').jd+float(l[23:32])%1
    ra=15*(float(l[32:34])+float(l[35:37])/60+float(l[38:44])/3600)
    dec=(float(l[45:47])+float(l[48:50])/60+float(l[51:56])/3600)*(-1 if l[44]=='-' else 1)
    return t,ra,dec
def check(file,r0):
    lines=Path(file+'.mpc').read_text().splitlines()
    jd,a,d=np.array([parse(l) for l in lines]).T
    assert len(set(jd))==len(lines)
    night=np.array([l[15:25].replace(' ','-') for l in lines])
    time=Time(jd,format='jd',scale='utc')
    t=time.tdb.jd
    epoch=np.floor(t.min())-1.5
    days=t-epoch
    lon,c,s=np.array([sites[l[77:80]] for l in lines]).T
    theta=np.radians(lon)
    fixed=np.c_[c*np.cos(theta),c*np.sin(theta),s]*6378.137/au
    mat=erfa.c2t06a(time.tt.jd1,time.tt.jd2,time.ut1.jd1,time.ut1.jd2,0.,0.)
    obs=(eph[0,3].compute(t)+eph[3,399].compute(t)).T/au+np.einsum('nji,nj->ni',mat,fixed)
    u=erfa.s2c(np.radians(a),np.radians(d))
    east=erfa.s2c(np.radians(a+90),np.zeros(len(a)))
    north=np.cross(u,east)
    grid=np.arange(-3,days.max()+4 if file!='rubin-subaru' else 818,.5)
    bodies=CubicSpline(grid,np.stack([eph[0,b].compute(epoch+grid).T/au for b in [10,1,2,3,4,5,6,7,8]],axis=1))
    def rhs(dt,z):
        dist=bodies(dt)-z[:3]
        force=mu*((masses/norm(dist,axis=1)**3)@dist)
        return np.r_[z[3:],force]
    def residual(z):
        sol=solve_ivp(rhs,(0.,days.max()+1),z,dense_output=True,method='DOP853',rtol=1e-12,atol=1e-14)
        dt=days
        for _ in range(4):
            v=sol.sol(dt)[:3].T-obs
            dt=days-norm(v,axis=1)/173.144632675
        assert dt.min()>=0
        v/=norm(v,axis=1)[:,None]
        return np.c_[(east*v).sum(1),(north*v).sum(1)]*rad
    # Initialize from the fitted first-night distance and endpoint line of sight.
    a0=obs[0]+r0*u[0]
    end=obs[-1]+u[-1]*(r0+(obs[0]-obs[-1])@u[0])
    v0=(end-a0)/np.ptp(days)
    start=np.r_[a0-v0*(days[0]-r0/173.145),v0]
    def fit(sel,x):
        ans=least_squares(lambda z:residual(z)[sel].ravel(),x,x_scale='jac',max_nfev=60,ftol=1e-10)
        assert ans.success
        return ans.x
    def rms(arr):return np.sqrt(np.mean(np.sum(arr**2,axis=1)))
    def elements(z):
        ecl=erfa.rx(np.radians(23.439291111),np.eye(3))
        R=ecl@(z[:3]-bodies(0)[0]);V=ecl@(z[3:]-bodies(0,1)[0])
        h=np.cross(R,V);ecc=norm(np.cross(V,h)/mu-R/norm(R))
        axis=1/(2/norm(R)-V@V/mu)
        return dict(r_au=norm(R),a_au=axis,e=ecc,i_deg=np.degrees(np.arccos(h[2]/norm(h))),q_au=axis*(1-ecc))
    z=fit(np.ones(len(lines),bool),start)
    err=residual(z)
    log=dict(epoch_jd_tdb=epoch,barycentric_icrf_au_au_per_day=z.tolist(),elements=elements(z),n=len(lines),days=np.ptp(t),rms_arcsec=rms(err),holdouts=[])
    fitted=[z]
    for date in sorted(set(night)):
        test=night==date
        # Full fit seeds convergence only. Fit objective excludes the entire night.
        zz=fit(~test,z)
        fitted.append(zz)
        miss=residual(zz)[test]
        log['holdouts'].append(dict(date=date,n=int(test.sum()),rms_arcsec=rms(miss),mean_offset_arcsec=norm(miss.mean(0)),**elements(zz)))
    log["states"]=[v.tolist() for v in fitted]
    if file=='F':
        # Local linear response to illustrative position errors (arcsec).
        from scipy.optimize._numdiff import approx_derivative
        J=approx_derivative(lambda x:residual(x).ravel(),z,abs_step=np.array([1e-6]*3+[1e-9]*3))
        rng=np.random.default_rng(410)
        independent=rng.normal(0,.15,(len(t),2,64))
        nightly=rng.normal(0,.10,(len(set(night)),2,64))
        noise=independent+nightly[np.unique(night,return_inverse=True)[1]]
        states=z+np.linalg.lstsq(J,noise.reshape(2*len(t),-1),rcond=None)[0].T
        log['sampled_states']=states.tolist()
        log['sampled_rms_arcsec']=[float(rms(residual(u))) for u in states]
    shifted=err.copy()
    shifted[night==night[-1],0]+=20
    trial=least_squares(lambda x:(residual(x)+shifted-err).ravel(),z,x_scale='jac')
    log['shift_last_night_20arcsec_rms']=float(np.sqrt(np.mean(trial.fun**2)*2))
    Path(file+'.json').write_text(json.dumps(log,indent=2))
    with open(file+'-residuals.csv','w') as out:
        w=csv.writer(out)
        w.writerow(['track','station','utc','jd_utc','ra_deg','dec_deg','mag','band','model_minus_obs_east_arcsec','model_minus_obs_north_arcsec'])
        for j,l in enumerate(lines):w.writerow([l[5:12].strip(),l[77:80],time[j].isot,jd[j],a[j],d[j],l[65:70].strip(),l[70],*err[j]])
    print(file,log['elements'],log['rms_arcsec'],log['shift_last_night_20arcsec_rms'])
    for r in log['holdouts']:print(r['date'],round(r['rms_arcsec'],4),round(r['r_au'],3))
if __name__=='__main__':check('F',29.14)
