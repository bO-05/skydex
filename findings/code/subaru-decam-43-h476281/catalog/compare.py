from history import *
import sys
from collections import defaultdict
byep=defaultdict(list)
for s in open('mpcorb.dat',encoding='latin1'):
 if len(s)<180 or s[20] not in 'IJKL':continue
 a,e=float(s[92:103]),float(s[70:79])
 if a<=15 or a*(1-e)<10:continue
 byep[s[20:25]].append(s)
print('objects',sum(len(rows) for rows in byep.values()),len(byep),flush=True)
cat=pd.read_csv('epochs.csv')
cat=cat[cat.key.isin(['F'])].copy()
target=basis(cat.a,cat.d)[0]
ts=cat.t.values+2450000.0008
tgrid=np.arange(2430000,2462000,2.)
B=CubicSpline(tgrid,np.stack([spk[0,b].compute(tgrid).T/au for b in [10,1,2,3,4,5,6,7,8]],axis=1))
ob=observer(cat.t.values,cat.obs)+B(ts)[:,0]
ecl=erfa.rx(np.radians(23.439291111),np.eye(3))
res=[]
for ep,rows in sorted(byep.items(),key=lambda e:-len(e[1])):
 t0=Time(f'{int(ep[0],36)*100+int(ep[1:3]):04}-{int(ep[3],36):02}-{int(ep[4],36):02}',scale='tt').tdb.jd
 assert min(tgrid)<t0<max(tgrid)
 m,w,O,i,e,n,a=np.array([s[26:103].split() for s in rows],float).T
 m,w,O,i=np.radians([m,w,O,i])
 E=m+np.sign(np.sin(m))*.85*e
 for _ in range(15):E+=(m-E+e*np.sin(E))/(1.-e*np.cos(E))
 C,S=np.cos,np.sin
 P=np.stack((C(w)*C(O)-S(w)*S(O)*C(i),C(w)*S(O)+S(w)*C(O)*C(i),S(w)*S(i)),1)@ecl
 Q=np.stack((-S(w)*C(O)-C(w)*S(O)*C(i),-S(w)*S(O)+C(w)*C(O)*C(i),C(w)*S(i)),1)@ecl
 X=(a*(C(E)-e))[:,None]*P+(a*np.sqrt(1-e*e)*S(E))[:,None]*Q+B(t0)[0]
 V=(-S(E)[:,None]*P+(np.sqrt(1-e*e)*C(E))[:,None]*Q)*(np.sqrt(mu/a)/(1-e*C(E)))[:,None]+B(t0,1)[0]
 # RK4 propagation of barycentric positions. Evaluate retarded directions by short local expansion.
 def acc(x,t):
    b=B(t);v=np.zeros_like(x)
    for j,u in enumerate(b):
        z=u-x
        v+=mu*M[j]*z/np.einsum('ij,ij->i',z,z)[:,None]**1.5
    return v
 for sign in [-1,1]:
    t=t0;x=X.copy();v=V.copy()
    for k in np.argsort(sign*(ts-t0)):
        if (ts[k]-t0)*sign<0:continue
        while abs(ts[k]-t)>1e-7:
            h=sign*min(35.,abs(ts[k]-t))
            a1=acc(x,t);v2=v+h/2*a1
            a2=acc(x+h/2*v,t+h/2);v3=v+h/2*a2
            a3=acc(x+h/2*v2,t+h/2);v4=v+h*a3
            a4=acc(x+h*v3,t+h)
            x+=h/6*(v+2*v2+2*v3+v4)
            v+=h/6*(a1+2*a2+2*a3+a4);t+=h
        d=x-ob[k]
        for _ in range(4):
            lt=norm(d,axis=1)[:,None]/173.14463
            d=x-ob[k]-v*lt+.5*acc(x,t)*lt**2
        sep=norm(d/norm(d,axis=1)[:,None]-target[k],axis=1)*asec
        j=sep.argmin()
        res.append([cat.iloc[k].key,cat.iloc[k].id,rows[j][:7].strip(),rows[j][166:194].strip(),round(sep[j],3)])
out=pd.DataFrame(res,columns=['key','track','packed','name','arcsec'])
out=out.sort_values('arcsec').drop_duplicates(['key','track']).sort_values(['key','arcsec'])
out.to_csv('distant.csv',index=False)
print(out.to_string(index=False))
