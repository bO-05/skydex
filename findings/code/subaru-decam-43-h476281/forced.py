from pixels import *
from scipy.ndimage import shift
def robust(z,valid):
    return (z-np.median(z[valid]))/mad(z[valid],scale='normal')
def maps(r):
    raw,diff,ref,img,model,delta=grid(r)
    sig=r.fwhm/2.355/.262
    R=len(img)//2
    y,x=np.mgrid[-R:R+1,-R:R+1]
    ok=(abs(y)<R-30)&(abs(x)<R-30)
    if int(r.mjd)==56599:ok &= y<47
    if r.expnum==354983:ok &= abs(y)<143
    sky=ok&(np.hypot(x,y)>43)
    def f(a):
        # Clip at 5x robust sky standard deviation in individual pixels for background estimation only
        b=mad(a[sky],scale='normal')
        h=gaussian_filter(a,sig)-gaussian_filter(np.clip(a,-5*b,5*b),10.)
        return robust(h,sky)
    return np.stack([f(img),f(delta),f(model)]),ok
def evaluate():
    rows=[]
    for r in pd.read_csv('pred.csv').itertuples():
        if not Path(str(r.expnum)+'.fz').exists():continue
        d=(2.62,.65) if int(r.mjd)==56599 else (2.29,.42) if int(r.mjd)==56569 else (0,0)
        m,ok=maps(r);R=m.shape[-1]//2
        z=[float(map_coordinates(b,[[d[1]/.262+R],[d[0]/.262+R]])[0]) for b in m]
        print(r.expnum, np.round(z,2),round(float(np.mean(m[1][ok]>=z[1])),5))
        rows.append([r.expnum,*d,*z,float(np.mean(m[1][ok]>=z[1]))])
    pd.DataFrame(rows,columns=['expnum','east','north','raw','subtracted','reference','fraction']).to_csv('forced.csv',index=False)
if __name__=='__main__':evaluate()
