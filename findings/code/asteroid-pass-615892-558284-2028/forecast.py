# Copyright (c) 2026 Mars Projects LLC.
"""Simulate paired orbits in their native covariance coordinates."""
from dynamics import (COPY, AU, DAY, C, EQ, MU, ROOT, IDS, T0, Field, elements, norm,
                      forward, utc, reference, sun, hz, meet, save, perturbers, np, json, Path)

N = 524288
SEED = 20280319
H = np.array([float(json.loads((ROOT/f'sbdb/{i}.json').read_text())['phys_par'][0]['value']) for i in IDS])
ALBEDO = np.array([.04,.14,.24,.36])
D = 1329*10**(-H/5)/np.sqrt(ALBEDO[:,None])
Q = [5,16,100/6,50,500/6,84,95]

def unit(v):
    return v/norm(v)

def plane(delta,sens):
    """Map state perturbations at T0 to coordinates perpendicular to velocity."""
    t,b,s = meet(delta)
    z = unit(delta[3:])
    x = unit(np.cross(z,[0.,0.,1.]))
    triad = np.array([x,np.cross(z,x)])
    # Sensitivities in rows, displacement in km. Time includes first-order direction changes.
    u = (sens[:,:3]+(t-T0)*sens[:,3:])*AU
    dt = -(u@z + (sens[:,3:]@b)*(AU/DAY)/s)/s
    A = u@triad.T
    return b@triad.T,A.T@A,norm(dt),triad

def disk(mean,cov,radii):
    """Quadrature in polar area, avoiding noise in small targets."""
    q,w = np.polynomial.legendre.leggauss(32)
    theta = np.arange(128)*(np.pi/64)
    dirs = np.stack([np.cos(theta),np.sin(theta)],axis=-1)
    x = (np.asarray(radii)[:,None,None,None]*(q[None,:,None,None]+1)/2)*dirs-mean
    dens = np.exp(-.5*np.sum((x @ np.linalg.inv(cov))*x,axis=-1))
    return np.asarray(radii)**2/np.sqrt(np.linalg.det(cov))*(dens.mean(-1)@((1+q)*w*.25))

def describe(delta,sens,Z):
    t,b,s = meet(delta)
    m,V,st,axes = plane(delta,sens)
    draws = delta + Z@sens
    tt,v,ss = meet(draws)
    r = norm(v,axis=1)
    low = np.array([100.,10.])
    probs = disk(m,V,np.r_[low,D.sum(axis=1)/2])
    return dict(miss=norm(b),utc=utc(t),tdb_days=t,speed=s,vector_km=b,plane=axes,mean=m,cov=V,
                sigmas=np.sqrt(np.linalg.eigvalsh(V))[::-1],sigma_seconds=st,
                quantiles=np.percentile(r,Q),speed_sigma=np.std(ss),time_sigma_mc=np.std(tt)*DAY,
                p100_mc=np.mean(r<100),p10_mc=np.mean(r<10),p100=probs[0],p10=probs[1],
                contact=probs[2:],one_in=1/probs[2:])

def native(F,src,Z,scale=4.,direct=64):
    """Transport the six Cholesky columns of each orbit with two-sided integration."""
    centers,dx,nonlinear = [],[],[]
    for j,body in enumerate(IDS):
        start,p,cov,cart = elements(src,body)
        L = np.linalg.cholesky(cov)
        a = np.vstack([np.zeros((1,6)),scale*np.eye(6),-scale*np.eye(6),Z[:direct,j*6:j*6+6]])
        y = F.solve(cart(p+a@L.T),start,T0)
        centers.append(y[0])
        dx.append((y[1:7]-y[7:13])/(2*scale))
        nonlinear.append(y[13:]-y[0])
    return np.array(centers),np.vstack([-dx[0],dx[1]]),nonlinear[1]-nonlinear[0]

def anchor():
    states = []
    for i in IDS:
        t,y = hz(i,'enc_0')
        k = np.argmin(abs(t-T0))
        assert abs(t[k]-T0)<1e-9 and y.shape==(37,6)
        states.append(y[k,:6]/AU*np.array([1]*3+[DAY]*3))
    # For the relative vector subtract km BEFORE division, to avoid loss of precision.
    v = np.array([hz(i,'enc_0')[1][k,:6] for i in IDS])
    return np.array(states)-sun(T0),(v[1]-v[0])/AU*np.array([1]*3+[DAY]*3)

def show(name,d):
    print(name,d['utc'],d['miss'],d['speed'],'sigmas',d['sigmas'],d['sigma_seconds'],
          '\n  percentiles',d['quantiles'],'\n  probabilities',d['p100'],d['p10'],d['one_in'],flush=True)

def build_tracks(pref):
    t = pref['tdb_days']
    days = np.arange(-366,31.1,.5)
    x = days+t
    tracks,vel = {},{}
    for k,body in enumerate(('Mercury','Venus','Earth','Mars','Jupiter')):
        tracks[body] = perturbers(x)[:,k,:]@EQ.T
        vel[body] = np.diff(perturbers(t+np.array([-.001,.001]))[:,k,:],axis=0)[0]@EQ.T/.002
    center = sun(x)
    for i in IDS:
        y = reference(i)(x)-center
        tracks[i] = y[:,:3]@EQ.T
        vel[i] = y[days==0,3:][0]@EQ.T
    # Hermite interpolation of the 10-day ephemeris, anchored to the precise
    # enc_0 states at the common evaluation time.
    seconds = np.arange(-21600.,21601.,60.)
    def dr(d):
        return (reference(IDS[1])(d)[...,:3]-reference(IDS[0])(d)[...,:3])*AU
    rel = (dr(t+seconds/DAY)-dr(t)+pref['vector_km'])@EQ.T
    data = dict(copyright=COPY,utc=pref['utc'],miss=pref['miss'],lo=pref['quantiles'][2],
        hi=pref['quantiles'][4],speed=pref['speed'],source="JPL SBDB + Horizons",days=days,
        tracks=tracks,v=vel,rel=np.c_[seconds,rel])
    Path('viewer_data.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False,
                            default=lambda a:a.tolist())+'\n',encoding='utf8',newline='\n')

def catalogues(F,Z):
    truth,delta = anchor()
    result = dict(clones=N,seed=SEED,percentile_levels=Q,H=H,albedos=ALBEDO,diameters_km=D)
    save('numerical.json',result)
    for src in ('JPL','eq1','eq0'):
        cen,M,nonlin = native(F,src,Z)
        raw = cen[1]-cen[0]
        point = delta if src=='JPL' else raw
        d = describe(point,M,Z)
        d['integrated_center'] = simple(cen)
        d['direct_n'] = len(nonlin)
        a = meet(point+nonlin)
        b = meet(point+Z[:len(nonlin)]@M)
        d['nonlinear_max_km'] = np.max(norm(a[1]-b[1],axis=1))
        d['nonlinear_max_seconds'] = np.max(abs(a[0]-b[0]))*DAY
        d['offset_from_hz_km'] = (cen-truth)[:,:3]*AU
        d['transport'] = M
        if src=='JPL':
            d['cartesian_sigma_km'] = [norm(m[:,:3],axis=0)*AU for m in np.split(M,2)]
            d['cartesian_sigma_hz_km'] = [np.array([np.interp(T0,t,s) for s in y[:,6:9].T])
                                           for i in IDS for t,y in [hz(i,'enc')]]
            assert np.max(abs(np.array(d['cartesian_sigma_km'])-d['cartesian_sigma_hz_km']))<.1
            build_tracks(d)
        result[src] = d
        show(src,d)
        save('numerical.json',result)
    return result

def simple(y):
    t,b,s = meet(y[1]-y[0])
    return dict(utc=utc(t),miss=norm(b),speed=s,vector_km=b,tdb_days=t)

if __name__ == '__main__':
    catalogues(Field(),np.random.default_rng(SEED).standard_normal((N,12)))
