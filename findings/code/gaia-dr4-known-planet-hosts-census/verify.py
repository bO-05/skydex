"""Offline check (stdlib only) of the headline numbers in gaia-dr4-known-planet-hosts-census.
Run from the repository root: python3 -I findings/code/gaia-dr4-known-planet-hosts-census/verify.py"""
import csv, json, os, collections
here=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(os.path.join(here,'toi1260_rv.json')))
t=[p[0] for p in d['data']]; y=[p[1] for p in d['data']]; e=[p[2] for p in d['data']]
jit=3.0  # m/s, added in quadrature (stellar jitter)
w=[1/(s*s+jit*jit) for s in e]; tm=sum(t)/len(t); x=[(ti-tm)/365.25 for ti in t]
S=sum(w); Sx=sum(wi*xi for wi,xi in zip(w,x)); Sy=sum(wi*yi for wi,yi in zip(w,y))
Sxx=sum(wi*xi*xi for wi,xi in zip(w,x)); Sxy=sum(wi*xi*yi for wi,xi,yi in zip(w,x,y))
den=S*Sxx-Sx*Sx; slope=(S*Sxy-Sx*Sy)/den; err=(S/den)**0.5
print(f'TOI-1260 HARPS-N residual RV slope: {slope:+.1f} +- {err:.1f} m/s/yr over {max(t)-min(t):.0f} d ({len(t)} RVs)')
rows=list(csv.DictReader(open(os.path.join(here,'census_hosts.csv'))))
print('census hosts:',len(rows),dict(collections.Counter(r['dr4_status'] for r in rows)))
cat=list(csv.DictReader(open(os.path.join(here,'catalog.csv'))))
print('catalogue rows:',len(cat),dict(collections.Counter(r['group'][0] for r in cat)))
