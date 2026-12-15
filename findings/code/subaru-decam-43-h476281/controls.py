"""Translated-box and motion reversal diagnostics. Adjacent windows are correlated."""
from forced import *
from scipy.ndimage import binary_dilation
def windows():
    q=pd.read_csv('pred.csv').set_index('expnum',drop=False)
    a,b=q.loc[250174],q.loc[250206]
    # aligned in moving frame
    first,one=maps(a);last,two=maps(b)
    R=len(one)//2
    y,x=np.mgrid[-R:R+1,-R:R+1]
    dx=(b.ra-a.ra)*3600*np.cos(np.radians(a.dec))/.262;dy=(b.dec-a.dec)*3600/.262
    k=region(one,a)
    box=k[R-15:R+16,R-36:R+37]
    assert k.sum()==box.sum()
    j,i=np.unravel_index(np.where(k,first[1]+last[1],-np.inf).argmax(),k.shape)
    print('measured', (i-R)*.262,(j-R)*.262,'signal',first[:,j,i],last[:,j,i])
    rows=[]
    for sign in [1,-1]:
        # The pair midpoint is invariant under reversal.
        def sample(z,f):return map_coordinates(z,[y+R+dy*f,x+R+dx*f],order=1,cval=np.nan)
        h=(1-sign)/2
        f1,f2=sample(first[1],h),sample(last[1],-h)
        r1,r2=sample(first[2],h),sample(last[2],-h)
        ok1,ok2=sample(one.astype(float),h),sample(two.astype(float),-h)
        valid=(ok1>.99)&(ok2>.99)
        # same spatial bounds and full window footprint for both directions
        common=(abs(x)<=144)&(y>=-180)&(y<=8)
        centers=common&(~binary_dilation(~valid,structure=box))
        joint=f1+f2
        for threshold in [3.,3.5,3.9]:
            for exclude in [False,True]:
                eligible=valid&(f1>=threshold)&(f2>=threshold)
                if exclude:eligible &= (abs(r1)<3)&(abs(r2)<3)
                event=binary_dilation(eligible,structure=box)&centers
                result=[int(sign),threshold,exclude,int(centers.sum()),int(event.sum()),int((event&(x*x+y*y>50**2)).sum()),bool(event[R,R])]
                rows.append(result)
    tab=pd.DataFrame(rows,columns=['sign','threshold','quiet_reference','centers','hits','hits_outside_50px','at_prediction'])
    print(tab.to_string(index=False));tab.to_csv('controls.csv',index=False)
if __name__=='__main__':windows()
