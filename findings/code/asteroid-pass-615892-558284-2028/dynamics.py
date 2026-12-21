# Copyright (c) 2026 Mars Projects LLC.
"""Heliocentric dynamics in equatorial J2000, au, TDB days from JD 2461200.5."""
import os
for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"):
    os.environ[key] = "1"
import json, re
from datetime import datetime, timedelta
from pathlib import Path
from functools import lru_cache
import numpy as np
import erfa
from scipy.interpolate import CubicSpline
from numpy.linalg import norm

COPY = "Copyright (c) 2026 Mars Projects LLC."
ROOT = Path("in")
IDS = ("615892", "558284")
AU, DAY, JD = 149597870.7, 86400., 2461200.5
C = 299792.458 * DAY/AU
MU = {int(k):float(s.replace('D','E')) * DAY**2/AU**3
      for k,s in re.findall(r'BODY(\d+)_GM\s*=\s*\(\s*([-\d.+ED]+)',(ROOT/'gm_de440.tpc').read_text())}
SUN = MU[10]
eps = np.deg2rad(84381.448/3600)
# Multiply a row vector on the right to transform ecliptic -> equatorial.
EQ = np.array([[1,0,0],[0,np.cos(eps),np.sin(eps)],[0,-np.sin(eps),np.cos(eps)]])
# Middle sample of the short geometric state files. Only the time is used
# by independent integrations. The local minimization is free to move.
T0 = 649.12709
def tdb_tt(t):
    g = np.deg2rad(357.53+0.9856003*(JD-2451545+t))
    return 0.001658*np.sin(g)+0.000014*np.sin(2*g)
def utc(t):
    dt = datetime(2000,1,1,12)+timedelta(days=JD-2451545+t,seconds=-69.184-tdb_tt(t))
    return dt.isoformat(timespec='milliseconds')+'Z'
def save(name,d):
    Path(name).write_text(json.dumps(dict(d,copyright=COPY),indent=2,allow_nan=False,
        default=lambda a:a.tolist())+'\n', encoding='utf8',newline='\n')

def conic(a,e,i,node,peri,M):
    """Elliptic elements to Cartesian. Angles radians, shapes broadcast."""
    E = M
    for _ in range(7):
        E = E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    c,s,u,v,f,g = np.cos(node),np.sin(node),np.cos(peri),np.sin(peri),np.cos(i),np.sin(i)
    P = np.stack([c*u-s*v*f,s*u+c*v*f,v*g],axis=-1)
    Q = np.stack([-c*v-s*u*f,-s*v+c*u*f,u*g],axis=-1)
    X,Y = np.cos(E),np.sin(E)
    def project(x,y):
        return (x[...,None]*P+(y*np.sqrt(1-e*e))[...,None]*Q) @ EQ
    k = np.sqrt(SUN/a)/(1-e*X)
    return np.concatenate([project(a*(X-e),a*Y),project(-k*Y,k*X)],axis=-1)

def elements(src,body):
    """Return days from common reference, vector, covariance, and Cartesian map."""
    if src.startswith('J'):
        o = json.loads((ROOT/f'sbdb/{body}.json').read_text())['orbit']
        d = o['covariance'] if src=='JPL' else o
        if src=='JPL':
            assert d['labels']==['e','q','tp','node','peri','i']
        t = float(d['epoch'])-JD
        pars = {x['name']:float(x['value']) for x in d['elements']}
        p = np.array([pars[k] for k in ['e','q','tp','om','w','i']])
        p[2] -= JD
        cov = np.array(d['data'],float) if src=='JPL' else None
        def cart(x):
            e,q,tp,N,w,i = np.moveaxis(x,-1,0)
            a = q/(1-e)
            return conic(a,e,*np.deg2rad([i,N,w]),np.sqrt(SUN/a**3)*(t-tp))
    else:
        lines = (ROOT/f'astdys/{body}.{src}').read_text().splitlines()
        def field(tag):
            return np.array([float(x) for l in lines if l.split()[0]==tag for x in l.split()[1:]])
        t = float(next(l.split()[1] for l in lines if l.strip().startswith('MJD')))-61200
        t += tdb_tt(t)/DAY
        p = field('EQU')
        def unroll(tag):
            a = np.zeros((6,6))
            a[np.triu_indices(6)] = field(tag)
            return a+np.triu(a,1).T
        cov = unroll('COV')
        assert np.allclose(cov @ unroll('NOR'),np.eye(6),atol=1.e-9)
        def cart(x):
            a,h,k,p,q,L = np.moveaxis(x,-1,0)
            node = np.arctan2(p,q)
            lp = np.arctan2(h,k)
            return conic(a,np.hypot(h,k),2*np.arctan(np.hypot(p,q)),node,lp-node,np.deg2rad(L)-lp)
    return t,p,cov,cart

def hz(body,series='pair'):
    text = (ROOT/f'hz/{series}_{body}.txt').read_text()
    assert 'ICRF' in text and 'KM-S' in text and 'Barycenter' in text
    rows = [l.strip().rstrip(',').split(',') for l in text.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()]
    t = np.array([float(r[0])-JD for r in rows])
    table = np.array([r[2:] for r in rows],float)
    assert np.isfinite(table).all() and (np.diff(t)>0).all()
    return t,table

@lru_cache(None)
def reference(body):
    # Seven Hermite conditions beyond the value, 4 equally spaced grid points.
    t,y = hz(body)
    assert len(t)==1112 and np.all(np.diff(t)==10.)
    B = np.array([[(i**j) for j in range(8)] for i in (-1,0,1,2)]+
                 [[0]+[j*i**(j-1) for j in range(1,8)] for i in (-1,0,1,2)])
    coeff = np.linalg.inv(B) @ np.stack([y[i:len(t)-3+i,:3]/AU for i in range(4)]+
                        [y[i:len(t)-3+i,3:]*DAY*10/AU for i in range(4)],axis=1)
    def at(d):
        x = (np.asarray(d)-t[1])/10
        j = np.floor(x).astype(int)
        assert np.all((j>=0)&(j<len(coeff)))
        z = (x-j)[...,None]
        a = coeff[j]
        r = np.zeros_like(a[...,0,:])
        v = r.copy()
        for n in range(7,-1,-1):
            v = v*z+r
            r = r*z+a[...,n,:]
        return np.concatenate([r,v/10],axis=-1)
    return at

def sun(d):
    h,b = erfa.epv00(JD,d)
    return np.concatenate([b[k]-h[k] for k in ('p','v')],axis=-1)

# Rough Kepler perturbers only. a, e, i, Ω, ω, M referred to 2025 Jan 1 TDB.
# These are model inputs, not claimed ephemerides. Vary phases as a stress test.
ROCKS = np.array([[2.767, .079,10.59,80.25,73.5, 160.],
                  [2.77,.231,34.93,172.9,310.9,132.],
                  [2.362,.089,7.14,103.7,151.3,296.]])
PLANETS = list(range(1,9))
ALL = PLANETS + [2000001,2000002,2000004]
def perturbers(t,phase=0.):
    planets = np.stack([erfa.plan94(JD,t,i)['p'] for i in PLANETS],axis=-2)
    a,e,i,N,w,M = ROCKS.T
    rocks = conic(a,e,*np.deg2rad([i,N,w]),np.deg2rad(M+phase)+(np.asarray(t)[...,None]+516)*np.sqrt(SUN/a**3))
    return np.concatenate([planets,rocks[...,:3]],axis=-2)
def invcube(v):
    return v*np.sum(v*v,axis=-1,keepdims=True)**-1.5

def quadrature(n=8):
    # Integrate interpolation polynomials once (velocity), twice (position).
    from numpy.polynomial import Legendre
    z,w = np.polynomial.legendre.leggauss(n)
    c = (z+1)*.5
    V = np.stack([Legendre.basis(j)(z) for j in range(n)],axis=1)
    def op(m):
        H = np.stack([Legendre.basis(j).integ(m,lbnd=-1)(z) for j in range(n)],axis=1)
        return (H @ np.linalg.inv(V))/(2**m)
    return c,w/2,op(1),op(2)

nodes,weights,I1,I2 = quadrature()
class Field:
    """Cache analytic perturber curves as Cartesian splines for quick reuse."""
    def __init__(self,start=-4020,stop=710,phase=0.,spacing=.5):
        x = np.arange(start-3,stop+4,spacing)
        self.field = CubicSpline(x,perturbers(x,phase),extrapolate=False)
    def solve(self,y,t,end,step=10.,mode=11,gr=True,grid=False,omit=None):
        """Gauss collocation of second derivative. y holds multiple test orbits."""
        n = int(np.ceil(abs(end-t)/step))
        if not n:
            return np.asarray(y)
        times = np.linspace(t,end,n+1)
        h = (end-t)/n
        u = h*nodes[:,None,None]
        r,v = np.split(np.atleast_2d(y).copy(),2,axis=1)
        J,K = I1*h,I2*h*h
        p = self.field(times[:-1,None]+nodes*h)[:,:,:mode]
        masses = np.array([MU[i] if i!=omit else 0. for i in ALL[:mode]])
        assert np.all(np.isfinite(p))
        indirect = np.einsum("k,ijkd->ijd",masses,invcube(p)) if mode else np.zeros((n,8,3))
        if grid:
            table = [np.c_[r,v]]
        def mix(mat,b):
            return (mat @ b.reshape(8,-1)).reshape(b.shape)
        for j in range(n):
            bare = r+u*v
            pos,vel = bare, v[None,:,:]
            f = np.zeros_like(pos)
            for count in range(12):
                d2 = np.sum(pos*pos,axis=-1,keepdims=True)
                g = SUN*d2**-1.5
                acc = -g*pos
                if mode:
                    D = p[j,:,None,:,:]-pos[:,:,None,:]
                    a = np.einsum("...i,...i->...",D,D)**-1.5*masses
                    acc += np.einsum("...i,...ij->...j",a,D) - indirect[j,:,None,:]
                if gr:
                    acc += (g/C**2)*((4*SUN/np.sqrt(d2)-np.sum(vel*vel,axis=-1,keepdims=True))*pos+
                                     4*np.sum(pos*vel,axis=-1,keepdims=True)*vel)
                if count>=2 and np.max(np.abs(acc-f))*h*h<2.e-15:
                    break
                f = acc
                pos = bare+mix(K,f)
                vel = v+mix(J,f)
            else:
                raise ArithmeticError("iteration did not converge")
            r += h*v + h*h*np.einsum('i,ijk->jk',weights*(1-nodes),acc)
            v += h*np.einsum('i,ijk->jk',weights,acc)
            if grid:
                table.append(np.c_[r,v])
        if grid:
            return times,np.array(table)
        return np.c_[r,v]

def meet(delta,t=T0):
    """Refine each clone's time of closest approach along its own relative velocity."""
    r,v = np.split(np.asarray(delta),2,axis=-1)
    dt = -np.sum(r*v,axis=-1)/np.sum(v*v,axis=-1)
    return t+dt, (r+dt[...,None]*v)*AU, norm(v,axis=-1)*AU/DAY

def forward(F,src="J26",step=10.,mode=11,gr=True):
    out = []
    for body in IDS:
        t,p,_,cart = elements(src,body)
        out.append(F.solve(cart(p),t,T0,step,mode,gr)[0])
    return np.array(out)

if __name__ == '__main__':
    F = Field()
    truth = np.array([reference(i)(T0) for i in IDS])-sun(T0)
    def show(name,y):
        t,b,s = meet(y[1]-y[0])
        print(name,utc(t),norm(b),s,'state offsets km',np.round((y-truth)[:,:3]*AU,2),flush=True)
    show('Horizons',truth)
    for name in ('J26','eq1','JPL','eq0'):
        show(name,forward(F,name))
