from pixels import *
from scipy.optimize import least_squares
def center(z,i,j,s,lim=1.8):
    y,x=np.mgrid[-8:9,-8:9]
    b=z[i-8:i+9,j-8:j+9]
    def resid(t):
        dx,dy,f,h=t
        return (f*np.exp(-.5*((x-dx)**2+(y-dy)**2)/s**2)+h-b).ravel()
    fit=least_squares(resid,[0,0,max(0,z[i,j]),np.median(b)],bounds=([-lim,-lim,0,-np.inf],[lim,lim,np.inf,np.inf]))
    dx,dy,h,g=fit.x
    V=np.linalg.pinv(fit.jac.T@fit.jac)*np.mean(fit.fun**2)
    return j+dx,i+dy,2*np.pi*s*s*h,np.sqrt(V[0,0]),np.sqrt(V[1,1])
def calibrated(r,dt):
    raw,diff,ref,img,template,delta=grid(r)
    R=len(img)//2
    v,u=np.mgrid[-R:R+1,-R:R+1]
    sig=r.fwhm/2.355/.262
    valid=(abs(u)<R-25)&(abs(v)<R-25)
    if int(r.mjd)==56599:valid &= v<53
    stat=(raw>12)&(raw<110)&(raw==maximum_filter(raw,11))&valid
    pairs=[]
    for i,j in zip(*np.where(stat)):
        x,y,f,*_=center(img,i,j,sig)
        a,b,g,*_=center(template,i,j,sig)
        if g>f*.35 and g<1.75*f:pairs.append([x-a,y-b,f/g])
    print('stars',r.expnum,len(pairs),np.round(np.median(pairs,0),3),np.round(mad(pairs,axis=0,scale='normal'),3))
    j,i=np.round(np.array(dt)/.262+R).astype(int)
    x,y,f,ex,ey=center(delta,i,j,sig,2.5)
    h=fits.getheader(str(r.expnum)+'.fz')
    print('delta',np.round([(x-R)*.262,(y-R)*.262,ex*.262,ey*.262,h['MAGZERO']-2.5*np.log10(max(f,1.e-6))],3))
    print('fixed',np.round([map_coordinates(b,[[dt[1]/.262+R],[dt[0]/.262+R]])[0] for b in (raw,diff,ref)],3))
    return [r.expnum,(x-R)*.262,(y-R)*.262,ex*.262,ey*.262,h['MAGZERO']-2.5*np.log10(max(f,1.e-6))]
if __name__=='__main__':
    out=[]
    for r in pd.read_csv('pred.csv').itertuples():
        if not Path(str(r.expnum)+'.fz').exists():continue
        d=(2.62,.65) if int(r.mjd)==56599 else (2.29,.42) if int(r.mjd)==56569 else (0,0)
        out.append(calibrated(r,d))
    pd.DataFrame(out,columns=['expnum','east','north','se_x','se_y','inst_mag']).to_csv('photo.csv',index=False)
