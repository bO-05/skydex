"""Pair the nominal and omitted-night checks with an integration of the extended orbit."""
from verify import *
import rebound
def trace(t,Z,yrs=10000000,dt=.5,nstep=500):
    def state(i):
        r,v=eph[0,i].compute_and_differentiate(t)
        return np.r_[r,v]/au
    sim=rebound.Simulation()
    sim.G=mu
    sim.integrator="whfast"
    sim.dt=dt*365.25
    inner=np.average([state(b) for b in [10,1,2,3,4]],axis=0,weights=masses[:5])
    rot=erfa.rx(np.radians(23.439291111),np.eye(3))
    def add(m,z):
        (x,y,w),(vx,vy,vz)=np.asarray(z).reshape(2,3)@rot.T
        sim.add(m=m,x=x,y=y,z=w,vx=vx,vy=vy,vz=vz)
    add(sum(masses[:5]),inner)
    for i in range(5,9):add(masses[i],state(i))
    for z in Z:add(0,np.array(z))
    sim.N_active=5
    sim.move_to_com()
    p=sim.particles
    data=[]
    for y in range(0,yrs+1,nstep):
        sim.integrate(y*365.25,exact_finish_time=0)
        nept=p[4].orbit(primary=p[0])
        row=[y]
        for j in range(5,len(Z)+5):
            orb=p[j].orbit(primary=p[0])
            phi=4*orb.l-3*nept.l-orb.pomega
            row.append(np.degrees(phi)%360)
        data.append(row)
    return np.array(data)
if __name__=='__main__':
    base=json.load(open('F.json')); new=json.load(open('combined.json'))['0']
    states=[new['state']]
    rng=np.random.default_rng(1729)
    states.extend(rng.multivariate_normal(new['state'],np.array(new['cov']),size=32,method='cholesky'))
    x=trace(base['epoch_jd_tdb'],base['states'])
    y=trace(new['el']['epoch'],states)
    names=['Subaru']+['omit '+r['date'] for r in base['holdouts']]+['extended']+['extended '+str(i) for i in range(32)]
    a=np.c_[x,y[:,1:]]
    np.savez_compressed('trace.npz',values=a)
    clone=np.load('clones.npz')['angles']
    for group,arr in [('Subaru draws',clone),('extended draws',y[:,2:])]:
        print(group,'bounded under 180 deg',sum(np.ptp(arr,axis=0)<180),'of',arr.shape[1])
    with open('angles.csv','w') as f:
        w=csv.writer(f);w.writerow(['orbit','min_deg','max_deg','range_deg','net_turns'])
        for name,z in zip(names+['Subaru '+str(i) for i in range(64)],np.c_[a[:,1:],clone].T):
            u=np.unwrap(z,period=360.)
            w.writerow([name,z.min(),z.max(),np.ptp(z),(u[-1]-u[0])/360])
