"""Summary of the frozen screens. Run inside catalog/."""
from geopath import *
import sys
cat=pd.read_csv('epochs.csv')
print('MPCORB approximate minimum in arcsec',min(float(l.split()[1]) for l in open('near.txt')))
print('comets',pd.read_csv('fcomet.csv').iloc[:,1:].min().min())
for name in ['distant.csv','jpl-distant.csv']:
    v=pd.read_csv(name);print(name,v.loc[v.key=='F','arcsec'].min())
a=pd.read_csv('gct.csv');z=json.load(open('../F.json'))
x,v=np.array(z["barycentric_icrf_au_au_per_day"]).reshape(2,3)@erfa.rx(np.radians(23.4392911),np.eye(3)).T
h=np.cross(x,v);h/=norm(h)
node=np.degrees(np.arctan2(h[0],-h[1]))%360
a['pole_deg']=np.degrees(np.arccos(np.sin(np.radians(a.i_deg))*np.cos(np.radians(a.node_deg-node))*np.hypot(*h[:2])+np.cos(np.radians(a.i_deg))*h[2]))
print('Cerati catalog',len(a),'numeric pole comparisons',a.pole_deg.count(),a.nsmallest(1,'pole_deg')[['id','pole_deg','a_au','i_deg','node_deg']])
if '--inputs' in sys.argv:
    t=cat.t.values
    o=observer(t,cat.obs);p=basis(cat.a.values,cat.d.values)[0]
    rot=erfa.rx(np.radians(23.439291111),np.eye(3))
    np.savetxt('F.dat',np.c_[t+.0008,o@rot.T,p@rot.T])
    jd=np.arange(2449750.,2461392.,.25)
    ra,dec=path('../F.json',jd-2400000.5)
    pd.DataFrame(dict(t=jd,ra=ra,dec=dec)).to_csv('Fpath.csv',index=False)
