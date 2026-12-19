import sys, json, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bary, nbfit
from scipy.optimize import least_squares
import datetime as dt
def jd_tdb(s):
    t=dt.datetime.fromisoformat(s.rstrip('Z'))
    return 2440587.5+(t-dt.datetime(1970,1,1)).total_seconds()/86400+69.184/86400
def readpsv(f):
    rows=[];hdr=None
    for l in open(f):
        if l.startswith(('#','!')) or '|' not in l: continue
        p=[x.strip() for x in l.split('|')]
        if 'obsTime' in p: hdr=p; continue
        d=dict(zip(hdr,p)); rows.append(d)
    return rows
dtn=readpsv(sys.argv[1]); sdss=readpsv(sys.argv[2]); ps1=[r for r in readpsv(sys.argv[3]) if r.get('stn')=='F51']; ours=readpsv(sys.argv[4])
# 1. same-exposure comparison
dmap={r['obsTime'][:19]:r for r in dtn}
print('same exposures (ours - DTN0002), arcsec E, N:')
same=[]
for r in ours:
    k=r['obsTime'][:19]
    if k in dmap:
        d=dmap[k]; dE=(float(r['ra'])-float(d['ra']))*np.cos(np.radians(float(d['dec'])))*3600; dN=(float(r['dec'])-float(d['dec']))*3600
        same.append((k,dE,dN)); print(' ',k,'%+.3f %+.3f'%(dE,dN))
# 2. fit DTN0002 DECam alone
T=np.array([jd_tdb(r['obsTime']) for r in dtn]); ra=np.radians([float(r['ra']) for r in dtn]); de=np.radians([float(r['dec']) for r in dtn])
sig=np.array([max(float(r.get('rmsRA') or 0.1),0.05) for r in dtn])
Tq=np.array([jd_tdb(r['obsTime']) for r in sdss+ps1]); labq=['SDSS']*len(sdss)+['PS1']*len(ps1)
nb=nbfit.NB(min(Tq.min(),T.min())-50, T.max()+50)
obs=nbfit.observers(T,['DECam']*len(T)); obsq=nbfit.observers(Tq,labq)
ep=2458503.849482; x0=np.array([-15.552426131,23.768902085,-7.454894710,-0.002543675760,-0.002569366431,-0.001089570091])
def res(x):
    r_,d_=np.radians(nb.radec(x,ep,T,obs))
    return np.r_[((r_-ra+np.pi)%(2*np.pi)-np.pi)*np.cos(de),d_-de]*206264.806/np.r_[sig,sig]
f=least_squares(res,x0,x_scale=np.r_[[1e-3]*3,[1e-6]*3])
J=f.jac; cov=np.linalg.inv(J.T@J)
r=res(f.x)*np.r_[sig,sig]; n=len(T)
print('DTN0002 DECam-only fit: rms E %.3f N %.3f arcsec, chi2 %.1f for %d'%(np.sqrt(np.mean(r[:n]**2)),np.sqrt(np.mean(r[n:]**2)),np.sum(res(f.x)**2),2*n))
# 3. predict SDSS/PS1 with covariance
def pred(x): return np.radians(nb.radec(x,ep,Tq,obsq))
r0,d0=pred(f.x)
rng=np.random.default_rng(1); S=rng.multivariate_normal(f.x,cov,200)
P=np.array([np.concatenate(pred(s)) for s in S])
rq=np.radians([float(r['ra']) for r in sdss+ps1]); dq=np.radians([float(r['dec']) for r in sdss+ps1])
out=[]
print('held-out: our positions minus DTN0002-DECam-only prediction (arcsec), prediction 1-sigma E,N')
m=len(Tq)
for k in range(m):
    oE=((rq[k]-r0[k]+np.pi)%(2*np.pi)-np.pi)*np.cos(dq[k])*206264.806; oN=(dq[k]-d0[k])*206264.806
    sE=np.std((P[:,k]-r0[k])*np.cos(dq[k]))*206264.806; sN=np.std(P[:,m+k]-d0[k])*206264.806
    t=(sdss+ps1)[k]['obsTime']; print(' %s %-4s %s O-C %+7.2f %+7.2f  sig %.2f %.2f'%(labq[k],(sdss+ps1)[k]['band'],t,oE,oN,sE,sN))
    out.append(dict(source=labq[k],obsTime=t,band=(sdss+ps1)[k]['band'],oc_E=round(oE,3),oc_N=round(oN,3),pred_sig_E=round(sE,3),pred_sig_N=round(sN,3)))
json.dump(dict(same=same,heldout=out),open(sys.argv[5],'w'),indent=1)
