# Copyright (c) 2026 Mars Projects LLC.
"""Numerical tests, sensitivity and free versus reference-centred solutions."""
from dynamics import (ROOT,IDS,JD,T0,AU,DAY,ALL,Field,hz,np,norm,json,utc,forward,
                      elements,reference,sun,meet,save,conic,SUN,re)
from forecast import (anchor,simple,describe,native,SEED,N,show)

def initial(src):
    return np.array([cart(p) for i in IDS for t,p,C,cart in [elements(src,i)]])

def test_integrator(F):
    tt = {}
    for i in IDS:
        t,p,_,cart = elements('JPL',i)
        x = cart(p)
        head = (ROOT/f'hz/pair_{i}.txt').read_text().split('Equivalent ICRF')[1].split('Asteroid physical')[0]
        published = np.array([float(v) for v in re.findall(r'[XYZ]=\s*([-\d.E+]+)',head)])
        start_km = norm(x[:3]-published[:3])*AU
        start_kms = norm(x[3:]-published[3:])*AU/DAY
        assert start_km < .01 and start_kms < 1.e-9
        p[2] -= T0-t
        arc = F.solve(x,t,T0,mode=0,gr=False)[0]
        analytic = cart(p)
        drift = norm(arc[:3]-analytic[:3])*AU
        assert drift < .001
        tt[i] = dict(header_km=start_km,header_kms=start_kms,two_body_km=drift)
    x = initial("J26")
    actual = forward(F)
    half = forward(F,step=5.)
    finer = forward(Field(-5,700,spacing=.25),step=5.)
    tt['step_half_km'] = norm((actual-half)[:,:3],axis=1)*AU
    tt['half_spacing_km'] = norm((half-finer)[:,:3],axis=1)*AU
    tt['reverse_km'] = norm((x-F.solve(actual,T0,0.))[:,:3],axis=1)*AU
    # Test at exact published 10-day knots, without fitting the field to the tables.
    times,h = hz(IDS[0])
    tab = np.stack([hz(i)[1][:,:3] for i in IDS],axis=1)
    checkpoints = {}
    for index in np.where((times>=0)&(times<680))[0][::10]:
        t = times[index]
        predicted = F.solve(x,0.,t)
        err = (predicted[:,:3]+sun(t)[:3])*AU-tab[index]
        checkpoints[f'{t:g}'] = dict(barycentric_km=norm(err,axis=1),relative_km=norm(err[0]-err[1]))
    tt['checkpoints_since_2026_06_09'] = checkpoints
    assert max(tt['step_half_km'])<.01 and max(tt['reverse_km'])<.01
    return tt

def locate(F,src):
    """Scan a 30-hour window without using the central sample for timing."""
    start = 648.5
    x = F.solve(initial(src),0.,start,step=6.)
    t,y = F.solve(x,start,start+1.25,step=1/48,grid=True)
    dr = y[:,1,:3]-y[:,0,:3]
    dv = y[:,1,3:]-y[:,0,3:]
    d = np.sum(dr*dv,axis=1)
    assert np.all(np.diff(d)>0) and d[0]<0<d[-1]
    j = np.searchsorted(d,0)
    a,b = t[j-1],t[j]
    for _ in range(27):
        u = (a+b)/2
        p = F.solve(y[j-1],t[j-1],u)
        r,v = np.split(p[1]-p[0],2)
        if r@v<0:
            a = u
        else:
            b = u
    fast = simple(forward(F,src))
    assert abs(u-fast['tdb_days'])*DAY<.001 and abs(norm(r)*AU-fast['miss'])<.001
    return dict(utc=utc(u),miss=norm(r)*AU,speed=norm(v)*AU/DAY,
                bracket_utc=[utc(t[j-1]),utc(t[j])])

def force_table(F):
    y0 = initial("J26")
    def trial(f,**kw):
        t = T0
        y = f.solve(y0,0.,t,**kw)
        for _ in range(2):
            t2 = meet(y[1]-y[0],t)[0]
            if abs(t2-t)<1.e-10:
                break
            y = f.solve(y,t,t2,**kw)
            t = t2
        t,b,v = meet(y[1]-y[0],t)
        return dict(utc=utc(t),tdb_days=t,miss=norm(b),speed=v,vector_km=b)
    r = dict(Sun=trial(F,mode=0,gr=False),planets=trial(F,mode=8,gr=False),
             rocks=trial(F,gr=False),all=trial(F),no_rocks=trial(F,mode=8))
    for body in ALL:
        r['omit_'+str(body)] = trial(F,omit=body)
    for p in (-20,20):
        r['phase_'+str(p)] = trial(Field(-5,700,phase=p))
    for name,row in r.items():
        row['minus_full_km'] = row['miss']-r['all']['miss']
        row['minus_full_s'] = (row['tdb_days']-r['all']['tdb_days'])*DAY
        print(name,row['utc'],round(row['miss'],6),round(row['minus_full_km'],5),round(row['minus_full_s'],5))
    return r

def diagnostic(F,Z,result):
    tests = dict(integrator=test_integrator(F),forces=force_table(F))
    tests['scan'] = {src:locate(F,src) for src in ('J26','eq1')}
    print(tests['integrator'])
    save('tests.json',tests)
    ytrue,dtrue = anchor()
    j26 = forward(F)
    free = forward(F,'JPL')
    tests['long_arc'] = dict(planets=simple(forward(F,'JPL',mode=8,gr=False)),
                             rocks=simple(forward(F,'JPL',gr=False)),all=simple(free))
    a26 = forward(F,'eq1')
    err = (j26-ytrue)[:,:3]*AU
    tests['J26_abs_km'] = norm(err,axis=1)
    tests['J26_relative_km'] = norm(err[0]-err[1])
    tests['J26_miss_vector_error_km'] = norm(np.array(simple(j26)['vector_km'])-result['JPL']['vector_km'])
    # Alternative epochs and short differential transfer, with the identical random matrix.
    for name,y,src in [('JPL_free_2020',free,'JPL'),('JPL_free_2026',j26,'JPL'),
                      ('eq1_differential',ytrue+a26-j26,'eq1')]:
        z = describe(y[1]-y[0],np.array(result[src]['transport']),Z)
        tests[name] = z
        show(name,z)
    # Accuracy of a linear state response with different step sizes in parameter space.
    for src in ('eq0','eq1','JPL'):
        y,m,_ = native(F,src,Z,scale=2.,direct=0)
        a = m-np.array(result[src]['transport'])
        tests[src+'_change_km'] = norm(a[:,:3])*AU
    # Is the older AstDyS epoch interchangeable under this field?
    offsets = []
    for i,end in zip(IDS,initial('eq1')):
        t,p,_,cart = elements('eq0',i)
        diff = F.solve(cart(p),t,0.)[0]-end
        offsets.append(norm(diff[:3])*AU)
    tests['eq0_to_eq1_km'] = offsets
    for name in ['JPL','eq1','eq0','MPC']:
        r = result[name]
        assert abs(r['p100_mc']-r['p100'])<.003
        assert abs(r['p10_mc']-r['p10'])<.0005
    save('tests.json',tests)
    return tests

if __name__=='__main__':
    diagnostic(Field(),np.random.default_rng(SEED).standard_normal((N,12)),
               json.loads(open('numerical.json').read()))
