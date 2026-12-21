"""Run frozen pipeline over targets.csv (parallel). Usage: run_census.py OUT.csv [object names...]"""
import sys, os, zlib, numpy as np, pandas as pd, warnings
from multiprocessing import Pool
warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.dirname(__file__)); import ph3lib as L

def seed(*a): return zlib.crc32('|'.join(map(str, a)).encode())

def job(a):
    obj, role, g, f, teff, logg, mh = a
    lam, fl, er = L.read_spec(f)
    if len(lam) < 10: return None
    F = L.Fitter(lam, fl, er, teff, logg, g)
    r = L.evaluate(F, nsim=300, rng=np.random.default_rng(seed(obj, g)))
    r.update(object=obj, role=role, grating=g, file=f, teff=teff, mh=mh, logg=logg)
    print(f"{obj:28s} {g:6s} a={r['a_ph3']:+.3f}±{r['sig_formal']:.3f} zf={r['z_formal']:+.1f} zs={r['z_shift']:+.1f} pCO2={r['p_co2']:.3f} chi2={r['chi2nu']:.1f} -> {r['verdict']}  VMR95={r['vmr95']:.1e}", flush=True)
    return r

if __name__ == '__main__':
    out = sys.argv[1]; only = sys.argv[2:]
    T = pd.read_csv(os.path.join(L.ROOT, 'targets.csv'))
    if only: T = T[T.object.isin(only)]
    jobs = [(t.object, t.role, g, t[c], t.teff, t.logg, t.mh_nominal) for _, t in T.iterrows()
            for g, c in [('PRISM', 'prism_file'), ('G395H', 'g395h_file'), ('G395M', 'g395m_file')] if isinstance(t[c], str) and t[c]]
    for j in jobs:
        for m in L.MOLS: L.xsec(m, L.t_line(j[4]))
    with Pool(8) as p: res = p.map(job, jobs, chunksize=1)
    pd.DataFrame([r for r in res if r]).to_csv(out, index=False)
