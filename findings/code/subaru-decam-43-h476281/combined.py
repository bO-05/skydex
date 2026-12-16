"""Keep the COIAS-only solution and the tentative DECam-extended fit separate."""
from predict import *
def el(z,t):
    rot=erfa.rx(np.radians(23.439291111),np.eye(3))
    R,V=(z-np.r_[eph[0,10].compute_and_differentiate(t)[0],eph[0,10].compute_and_differentiate(t)[1]]/au).reshape(2,3)@rot.T
    h=np.cross(R,V);k=np.cross([0,0,1],h);r=norm(R)
    a=1/(2/r-V@V/mu)
    ev=np.cross(V,h)/mu-R/r;e=norm(ev)
    i=np.arccos(h[2]/norm(h))
    node=np.arctan2(k[1],k[0])
    peri=np.arctan2(np.cross(k,ev)@h/norm(h),k@ev)
    E=np.arctan2((R@V)/np.sqrt(mu*a),1-r/a)
    return dict(a=a,e=e,i=np.degrees(i),node=np.degrees(node)%360,peri=np.degrees(peri)%360,M0=np.degrees(E-e*np.sin(E))%360,n=np.degrees(np.sqrt(mu/a**3)),epoch=t)
def run():
    lines=Path('F.mpc').read_text().splitlines()
    epoch,pred,err,init,orbit=make(lines)
    a=pd.read_csv('pred.csv').merge(pd.read_csv('photo.csv'),on='expnum')
    p=a[a.expnum.isin([250174,250206])].copy()
    assert len(p)==2
    p['mjd_mid']=p.mjd+p.exptime/172800
    p['ra_deg']=p.ra+p.east/(3600*np.cos(np.radians(p.dec)))
    p['dec_deg']=p.dec+p.north/3600
    t,o=setup(p.mjd_mid.to_numpy())
    u=erfa.s2c(np.radians(p.ra_deg),np.radians(p.dec_deg))
    e=erfa.s2c(np.radians(p.ra_deg+90),np.zeros(len(t)))
    m=(t,o,u,e,np.cross(u,e))
    p[['expnum','mjd_mid','ra_deg','dec_deg','east','north','inst_mag']].to_csv('precovery.csv',index=False)
    def rs(x):return np.r_[err(x),err(x,m)]
    C=block_diag(cov(lines,.16,.10),np.kron(np.eye(2)*.30**2+np.ones((2,2))*.10**2,np.eye(2)))
    g=np.repeat([int(l[15:19]) for l in lines]+[2013]*len(p),2)
    z0=np.load('prior.npz')['z']
    def rms(e):return np.sqrt(e@e*2/len(e))
    out={}
    for year in [0,2013,2014,2015]:
        keep=(g!=year)
        z,S,q=solve(lambda x:rs(x)[keep],C[np.ix_(keep,keep)],z0)
        y=rs(z)
        spec=el(z,epoch)
        D=jac(lambda x:np.array(list(el(x,epoch).values())),z)
        out[str(year)]=dict(el=spec,approx_error=dict(zip(spec,np.sqrt(np.diag(D@S@D.T)))),state=z.tolist(),cov=S.tolist(),chi2=q,fit_rms=rms(y[keep]),rms_by_year={str(i):rms(y[g==i]) for i in [2013,2014,2015]},residuals=y.reshape(-1,2).tolist())
        print('omit',year,'rms',round(rms(y[keep]),4),'annual',np.round(list(out[str(year)]['rms_by_year'].values()),4),'orbit',np.round(orbit(z),5))
    x=json.load(open('F.json'))
    out['primary']=el(np.array(x['barycentric_icrf_au_au_per_day']),x['epoch_jd_tdb'])
    Path('combined.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':run()
