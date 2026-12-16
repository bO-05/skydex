"""Reproduce the TIC 92016178 timing and localization checks without a network."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares, brentq

HERE = Path(__file__).resolve().parent
EVENTS = [1429, 1493, 1883, 2209, 2273]

def load(name):
    return np.loadtxt(HERE / name, delimiter=",", skiprows=1, ndmin=2)

def dip(q, time):
    center, period, depth, halfwidth = q
    phase = (time-center+period/2) % period-period/2
    return depth*np.maximum(0, 1-(phase/halfwidth)**2)**1.5

def fit(time, mag):
    return least_squares(lambda q: dip(q,time)-mag, [1493,390,.3,4],
                         bounds=([1491,384,.14,2],[1496,396,.5,7]),
                         loss="soft_l1",f_scale=.02).x

def timing():
    x, d = load("ztf_nights.csv").T
    assert len(x)==393 and np.all(np.diff(x)>0)
    early=fit(x[x<2000],d[x<2000])
    full=fit(x,d)
    check=(x>2270)&(x<2276)
    assert sum(check)==3
    print("Early then full [HJD-2457000, spacing d, depth mag, half-width d]")
    print(early,full)
    print("Later three-night test [day, observed, predicted]")
    print(np.c_[x[check],d[check],dip(early,x[check])])
    print("Largest error (mag)",max(abs(d[check]-dip(early,x[check]))))
    flat=[]
    for n in range(2,81):
        step=full[1]/n
        j=np.rint((x-full[0])/step).astype(int)
        good=(j%n!=0)&(abs(x-full[0]-j*step)<.75)&(abs(d)<.055)
        flat.append(len(set(j[good])))
    print("Subdivisions with at least one flat extra center",sum(np.array(flat)>0))
    return full

def tess():
    sector,t,f=load("tess.csv").T
    z=sector==33
    x=t[z];y=f[z]
    g=abs(x-2209.15)<3.6
    mid=np.average(x[g],weights=np.maximum(0,1-y[g]))
    central=abs(x-mid)<.5
    print("Sector 33 weighted center (BTJD)",mid,"central loss",1-np.median(y[central]))
    print("Sector 6 final eight clean QLP points, loss",1-np.median(f[sector==6][-8:]))
    return mid

def pixels():
    data=load("resolved.csv")
    print("Epoch, in, out, target loss, neighbor loss, baseline SDs")
    for e in EVENTS:
        a=data[data[:,1]==e];u=abs(a[:,0]-e)
        off=a[u>4,2:]; on=a[u<3,2:]
        base=np.median(off,0)
        print(e,len(on),len(off),1-np.median(on,0)/base,np.std(off/base,0))

if __name__=="__main__":
    c,p,_,_=timing()
    t=tess()
    # Approximate HJD and BTJD as sharing a time origin at day precision.
    gap=(c-t)%p
    emin=brentq(lambda e:(np.arccos(e)-e*np.sqrt(1-e*e))/np.pi-gap/p,0,.99999)
    print("Forward separation d, phase, edge-on minimum e",gap,gap/p,emin)
    pixels()
    import runpy
    runpy.run_path(str(HERE / 'orbit.py'))
