from predict import *
lines=Path('F.mpc').read_text().splitlines()
epoch,pred,err,init,orbit=make(lines)
z=np.load('prior.npz')['z']
m=setup(np.array([57305.454158]))
# Recompute from the Subaru station.
tm=Time([57305.454158],format='mjd',scale='utc')
lon,c,s=sites['T09']
theta=np.radians(lon)
fixed=np.array([c*np.cos(theta),c*np.sin(theta),s])*6378.137/au
mat=erfa.c2t06a(tm.tt.jd1,tm.tt.jd2,tm.ut1.jd1,tm.ut1.jd2,0.,0.)
obs=(eph[0,3].compute(tm.tdb.jd)+eph[3,399].compute(tm.tdb.jd)).T/au+np.einsum('nji,j->ni',mat,fixed)
v=pred(z,(tm.tdb.jd,obs))[0]
p=erfa.s2c(*np.radians([35.898651,-4.080381]))
print('Our T09 position at the HSC-SXDS-26917 epoch',xyz(v),'separation in arcsec',rad*erfa.sepp(v,p))
