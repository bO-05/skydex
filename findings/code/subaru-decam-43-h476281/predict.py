from projection import *
def setup(dates):
    tm=Time(dates,format='mjd',scale='utc'); t=tm.tdb.jd
    lon,c,s=sites['W84']
    theta=np.radians(lon)
    fixed=np.array([c*np.cos(theta),c*np.sin(theta),s])*6378.137/au
    mat=erfa.c2t06a(tm.tt.jd1,tm.tt.jd2,tm.ut1.jd1,tm.ut1.jd2,0.,0.)
    obs=(eph[0,3].compute(t)+eph[3,399].compute(t)).T/au+np.einsum('nji,j->ni',mat,fixed)
    return t,obs
if __name__=='__main__':
    a=pd.read_csv('avail.csv')
    a=a[a.expnum.isin([241162,241163,241164,250174,250186,250206,354983,354984,354985,359224,359225,359226,361618,361619,361620,489940,489941,489942,489436,489438,489440])].sort_values('mjd').reset_index(drop=True)
    lines=Path('F.mpc').read_text().splitlines()
    epoch,pred,err,init,orbit=make(lines)
    z,C,q=solve(err,cov(lines,.16,0),init(29))
    print('fit',q,orbit(z))
    m=setup(a.mjd.values+a.exptime.values/172800)
    a['ra'],a['dec']=xyz(pred(z,m)).T
    def sky(v):return ((xyz(pred(v,m))-np.c_[a.ra,a.dec])*3600*np.c_[np.cos(np.radians(a.dec)),np.ones(len(a))]).ravel()
    J=jac(err,z);G=jac(sky,z)@np.linalg.pinv(J)
    S=G@cov(lines,.16,.10)@G.T
    w,V=np.linalg.eigh(S)
    A=V[:,-6:]*np.sqrt(np.maximum(0,w[-6:]))
    np.savez('prior.npz',S=S,A=A,z=z,ids=a.expnum.values)
    for i,r in a.iterrows():
        d,U=np.linalg.eigh(S[2*i:2*i+2,2*i:2*i+2])
        a.loc[i,['major','minor','angle']]=[np.sqrt(d[1]),np.sqrt(d[0]),np.degrees(np.arctan2(U[1,1],U[0,1]))%180]
        a.loc[i,['pc1x','pc1y','pc2x','pc2y']]=A[2*i:2*i+2,[-1,-2]].T.ravel()
    print(a[['expnum','ra','dec','major','minor','angle','pc1x','pc1y','pc2x','pc2y']].round(4).to_string(index=False))
    a.to_csv('pred.csv',index=False)
