"""Short diagnostic of the eccentricity-type Neptune 4:3 argument. Units AU, days, solar masses."""
from verify import *
import rebound,sys
def run(dt=0.5):
    log=json.load(open('F.json'))
    t=log['epoch_jd_tdb']
    def state(i):
        r,v=eph[0,i].compute_and_differentiate(t)
        return np.r_[r,v]/au
    sim=rebound.Simulation()
    sim.G=mu
    sim.integrator="whfast"
    sim.dt=dt*365.25
    inner=np.average([state(b) for b in [10,1,2,3,4]],axis=0,weights=masses[:5])
    R=erfa.rx(np.radians(23.439291111),np.eye(3))
    def add(m,z):
        x,y,w=R@z[:3];vx,vy,vz=R@z[3:]
        sim.add(m=m,x=x,y=y,z=w,vx=vx,vy=vy,vz=vz)
    add(sum(masses[:5]),inner)
    for i in range(5,9):add(masses[i],state(i))
    for z in log['sampled_states']:add(0,np.array(z))
    sim.N_active=5
    sim.move_to_com()
    p=sim.particles
    data=[]
    for y in range(0,10000001,500):
        sim.integrate(y*365.25,exact_finish_time=0)
        nept=p[4].orbit(primary=p[0])
        row=[y]
        for j in range(5,69):
            orb=p[j].orbit(primary=p[0])
            phi=4*orb.l-3*nept.l-orb.pomega
            row.append(np.degrees(phi)%360)
        data.append(row)
    names=['draw'+str(i) for i in range(64)]
    data=np.array(data)
    np.savez_compressed('clones.npz',angles=data[:,1:].astype('float32'),years=data[:,0])
    for j,n in enumerate(names):
        a=data[:,j+1];u=np.unwrap(a,period=360.)
        print(dt,n,'initial',round(a[0],1),'turns',round((u[-1]-u[0])/360,2),'range in turns',round(np.ptp(u)/360,2),'largest sampled gap',round(np.diff(np.r_[np.sort(a),a.min()+360]).max(),1))
if __name__=='__main__':
    run(.5)
