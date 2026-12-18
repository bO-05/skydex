# Copyright (c) 2026 Mars Projects LLC.
"""Independent differential fit to MPC directions, using Horizons as reference paths."""
from dynamics import (Field, AU, DAY, C, JD, IDS, ROOT, T0, elements, reference,
                      np, erfa, norm, json, datetime, save, meet, sun)
from forecast import describe, anchor, SEED, N, show, unit
from scipy.interpolate import CubicHermiteSpline
from scipy.linalg import cho_factor, cho_solve

# Approximate east longitude, geodetic latitude (degrees), height m and
# independent random error (arcsec) if not published. NOT MPC constants.
SITES = {'F51':(-156.257,20.708,3050,.15),'F52':(-156.257,20.708,3050,.15),
         'G96':(-110.789,32.442,2790,.35),'V00':(-111.60,31.96,2100,.20),
         '691':(-111.60,31.96,2100,.55),'D29':(118.46,32.73,180,.45),
         '309':(-70.404,-24.627,2640,.35),'O18':(93.90,38.61,4200,.20),
         'X05':(-70.7494,-30.2452,2660,.10)}
AS = 180*3600/np.pi
# Parameters are 3 position and 3 velocity offsets measured in these units.
SCALE = np.array([500.]*3+[1.]*3)/AU

def transition(body,F):
    """State increments about a nominal orbit at 2026 June 9, no prior."""
    _,p,_,cart = elements("J26",body)
    initial = cart(p)+np.vstack([np.diag(SCALE),-np.diag(SCALE)])
    def track(to):
        t,y = F.solve(initial,0.,to,grid=True)
        return t,(y[:,:6]-y[:,6:])/2
    a,x = track(-8100.)
    b,y = track(T0)
    values = np.concatenate([x[::-1],y[1:]])
    curve = CubicHermiteSpline(np.r_[a[::-1],b[1:]], values[:,:,:3],values[:,:,3:])
    return curve,values[-1]

def projection(body,t,observer,curve,axes=None):
    """Time of emission and angular partials, with light-time derivative."""
    obj = reference(body)
    e = t
    for _ in range(4):
        y = obj(e)
        r = y[:,:3]-observer
        d = norm(r,axis=1)
        e = t-d/C
    line = r/d[:,None]
    if axes is None:
        east = np.cross([0.,0.,1.],line)
        east /= norm(east,axis=1)[:,None]
        axes = np.stack([east,np.cross(line,east)],axis=1)
    off = curve(e)
    dot = np.einsum('ni,ni->n',line,y[:,3:])
    lt = (off @ line[:,:,None])/(C+dot[:,None,None])
    J = (axes @ (off-lt*y[:,None,3:]).transpose(0,2,1))*(AS/d[:,None,None])
    return -AS*np.einsum('nij,nj->ni',axes,line),J

def astrometry(body,curve):
    rows = json.loads((ROOT/f'mpc/{body}_obs.json').read_bytes())[0]['ADES_DF']
    assert all(r['mode']=='CCD' and not r['deprecated'] and r['permid']==body for r in rows)
    n = len(rows)
    ut = np.array([datetime.fromisoformat(r['obstime']).timestamp()/DAY for r in rows])
    tt = erfa.taitt(*erfa.utctai(2440587.5,ut))
    t = (tt[0]-JD)+tt[1]+erfa.dtdb(*tt,0.,0.,0.,0.)/DAY
    stn = np.array([r['stn'] for r in rows])
    lon,lat,h,sigma = np.array([SITES[k] for k in stn]).T
    site = erfa.gd2gc(1,np.radians(lon),np.radians(lat),h)
    rot = erfa.c2t06a(*tt,2440587.5,ut,0.,0.)
    obs = erfa.epv00(JD,t)[1]['p']+np.einsum("nji,nj->ni",rot,site)/1000/AU
    ra,dec = np.deg2rad([[float(r['ra']),float(r['dec'])] for r in rows]).T
    east = np.stack([-np.sin(ra),np.cos(ra),np.zeros(n)],axis=1)
    axes = np.stack([east,np.cross(erfa.s2c(ra,dec),east)],axis=1)
    y,J = projection(body,t,obs,curve,axes)
    gaia = np.array([r['astcat'].startswith('Gaia') for r in rows])
    delay = np.where(gaia,.045,.18)
    local = np.floor(ut+.5+lon/360)
    groups = (local[:,None]==local)&(stn[:,None]==stn)
    corr = np.kron(groups*np.outer(delay,delay),np.eye(2))
    R = np.zeros((n,2,2))
    for i,r in enumerate(rows):
        u,v = [float(r[k] or sigma[i]) for k in ('rmsra','rmsdec')]
        c = float(r['rmscorr'] or 0.)*u*v
        R[i] = [[u*u,c],[c,v*v]]
    return dict(y=y,J=J,R=R,corr=corr,gaia=gaia,obsid=np.array([r['obsid'] for r in rows]),
                train=np.array([r['obstime']<'2024' for r in rows]),stn=stn,local=local)

def solve(data,use):
    # GLS retaining RA/Dec correlation and shared night terms. Iteratively
    # inflate only random variances above 3 marginal sigmas per exposure.
    J,y,S = data['J'][use],data['y'][use],data['R'][use]
    mask = np.repeat(use,2)
    B = data['corr'][mask][:,mask]
    n = len(y)
    k = 2*np.arange(n)
    marg = S+np.diag(B).reshape(-1,2)[:,:,None]*np.eye(2)
    w = np.ones(n)
    A = J.reshape(-1,6)
    for _ in range(25):
        V = B.copy()
        for i in range(2):
            for j in range(2):
                V[k+i,k+j] += S[:,i,j]/w
        q = cho_solve(cho_factor(V),A)
        cov = np.linalg.inv(A.T@q)
        x = cov@q.T@y.ravel()
        residual = y-J@x
        radial = np.sqrt(np.einsum("ni,nij,nj->n",residual,np.linalg.inv(marg),residual))
        w1 = 3/np.maximum(3.,radial)
        if np.max(abs(w-w1))<1.e-6:
            break
        w = w1
    assert np.max(abs(w-w1))<1.e-5
    return x,cov,dict(n=n,downweighted=data['obsid'][use][w<.99999],weight=w[w<.99999],
                           rms_arcsec=np.sqrt((residual**2).mean(0)),x=x,cov=cov)

def check_later(d,x,cov):
    """Compare station-night mean residuals and predicted marginal errors."""
    use = ~d['train']
    labels = list(zip(d['stn'],d['local']))
    nights = sorted(set(k for k,u in zip(labels,use) if u))
    rows = []
    for st,night in nights:
        a = use&(d['stn']==st)&(d['local']==night)
        n = sum(a)
        j = d['J'][a].mean(axis=0)
        residual = d['y'][a].mean(axis=0)-j@x
        sys = d['corr'][::2,::2][a][:,a].mean()
        variance = np.diag(j@cov@j.T)+np.diag(d['R'][a].mean(axis=0))/n+sys
        rows.append([*residual,*variance])
    v = np.array(rows)
    return dict(observations=int(use.sum()),nights=len(v),rms_mas=np.sqrt(np.mean(v[:,:2]**2,0))*1000,
                expected_mas=np.sqrt(np.mean(v[:,2:],0))*1000,
                rms_z=np.sqrt(np.mean(v[:,:2]**2/v[:,2:],0)))

def future(curves,delta,roots):
    """Independent precision per coordinate, one position per night per body."""
    _,b,_ = meet(delta)
    def sigma(n,err):
        t = np.linspace(299,380,n)
        obs = erfa.epv00(JD,t)[1]['p']
        variance = 0.
        for body,(curve,final),L in zip(IDS,curves,roots):
            prior = np.linalg.inv(L@L.T)
            if n:
                A = projection(body,t,obs,curve)[1].reshape(-1,6)
                prior += A.T@A/err**2
            grad = final[:,:3]@unit(b)*AU
            variance += grad@np.linalg.solve(prior,grad)
        return np.sqrt(variance)
    return [sigma(0,None), sigma(6,.030), sigma(30,.040)]

def fit_all(F,Z,results):
    curves = [transition(body,F) for body in IDS]
    obs = [astrometry(i,c[0]) for i,c in zip(IDS,curves)]
    _,delta = anchor()
    checks = {}
    for name in ['MPC','pre2024','Gaia_only','omit_PS']:
        stat,roots,shift,mat = {},[],[],[]
        for body,d,(_,end) in zip(IDS,obs,curves):
            use = {'MPC':np.ones(len(d['y']),bool),'pre2024':d['train'],'Gaia_only':d['gaia'],
                   'omit_PS':~np.isin(d['stn'],['F51','F52'])}[name]
            x,cov,stat[body] = solve(d,use)
            if name=='pre2024':
                stat[body]['later'] = check_later(d,x,cov)
                print(body,stat[body]['later'])
            L = np.linalg.cholesky(cov)
            roots.append(L)
            shift.append(x@end)
            mat.append(L.T@end)
        point = delta+shift[1]-shift[0]
        M = np.vstack([-mat[0],mat[1]])
        z = describe(point,M,Z)
        show(name,z)
        if name=='MPC':
            results[name] = z
            results['MPC_x1.5'] = describe(point,M*1.5,Z)
            show('MPC_x1.5',results['MPC_x1.5'])
            checks['MPC_future'] = future(curves,point,roots)
            # Obtain a square root of the JPL parameter covariance in the
            # same scaled units by inverting the transition to the pass.
            jpl = np.split(np.array(results['JPL']['transport']),2)
            maps = [np.linalg.solve(end.T,m.T) for (_,end),m in zip(curves,jpl)]
            checks['JPL_future'] = future(curves,delta,maps)
            print('JPL / MPC projected current, six and thirty nights:',checks['JPL_future'],checks['MPC_future'])
        checks[name] = dict(stats=stat,prediction=z)
        save('fit_checks.json',checks)
    return results

if __name__=='__main__':
    F = Field(-8200)
    result = json.loads(open('numerical.json').read())
    fit_all(F,np.random.default_rng(SEED).standard_normal((N,12)),result)
    save('numerical.json',result)
