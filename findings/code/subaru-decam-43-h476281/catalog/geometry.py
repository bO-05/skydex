import numpy as np,erfa,glob
from jplephem.spk import SPK
from astropy.time import Time
from pathlib import Path
from importlib.util import find_spec
spk=SPK.open(str(Path(find_spec('skyfield_data').origin).parent/'data/de421.bsp'))
au=149597870.7
asec=206264.806247
mu=0.000295912208286
sites={}
for ln in open('ObsCodes.html'):
 try:sites[ln[:3]]=np.array([float(ln[4:13]),float(ln[13:21]),float(ln[21:30])])
 except:pass
def observer(t,codes):
    jd=2450000.+np.asarray(t)
    T=Time(jd,format='jd',scale='utc').tdb.jd
    earth=(spk[0,3].compute(T)+spk[3,399].compute(T)-spk[0,10].compute(T)).T/au
    s=np.array([sites[k] for k in codes])
    ph=erfa.era00(2450000.,t)+np.radians(s[:,0])
    vec=np.stack((s[:,1]*np.cos(ph),s[:,1]*np.sin(ph),s[:,2]),axis=1)
    return earth+vec*(6378.137/au)
def basis(ra,dec):
 a,d=np.radians(ra),np.radians(dec)
 c,s=np.cos,np.sin
 return np.stack([c(a)*c(d),s(a)*c(d),s(d)],-1),np.stack([-s(a),c(a),a*0],-1),np.stack([-c(a)*s(d),-s(a)*s(d),c(d)],-1)
def dot(a,b):return np.sum(a*b,axis=-1)
