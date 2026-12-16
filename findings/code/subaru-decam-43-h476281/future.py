from projection import *
from astropy.coordinates import SkyCoord
def forecast():
    ef=json.load(open('combined.json'))
    ts=Time(['2026-12-15','2027-01-15','2027-02-15','2027-09-15','2027-10-15','2027-11-15','2027-12-15','2028-01-15'],scale='utc')
    jd=ts.tdb.jd
    grid=np.arange(2457496,max(jd)+4,.5)
    B=CubicSpline(grid,np.stack([eph[0,b].compute(grid).T/au for b in [10,1,2,3,4,5,6,7,8]],axis=1))
    obs=(eph[0,3].compute(jd)+eph[3,399].compute(jd)).T/au
    def rhs(t,z):
        dr=B(t)-z[:3]
        return np.r_[z[3:],mu*((masses/norm(dr,axis=1)**3)@dr)]
    def loc(z):
        f=solve_ivp(rhs,(2457500.5,jd.max()+2.),z,dense_output=True,method='DOP853',rtol=1e-12,atol=1e-14).sol
        dt=jd
        for _ in range(4):
            v=f(dt)[:3].T-obs
            dt=jd-norm(v,axis=1)/173.144632675
        return xyz(v)
    table=pd.DataFrame(dict(UTC=ts.isot))
    for k,title in [('2013','Subaru'),('0','extended')]:
        s=ef[k];z=np.array(s['state']);coords=loc(z)
        def diff(x):return ((loc(x)-coords)*np.c_[np.cos(np.radians(coords[:,1])),np.ones(len(jd))]*3600).ravel()
        J=jac(diff,z)
        C=J@np.array(s['cov'])@J.T
        tab=[]
        for i in range(len(jd)):
            w,V=np.linalg.eigh(C[2*i:2*i+2,2*i:2*i+2])
            tab.append([*coords[i],np.sqrt(w[1]),np.sqrt(w[0]),np.degrees(np.arctan2(V[0,1],V[1,1]))%180])
        table[[title+'_'+label for label in ['ra_deg','dec_deg','major_arcsec','minor_arcsec','pa_deg']]]=np.array(tab)
    table.to_csv('forecast.csv',index=False)
    print(table.round(5).head(1).to_string(index=False))
if __name__=='__main__':forecast()
