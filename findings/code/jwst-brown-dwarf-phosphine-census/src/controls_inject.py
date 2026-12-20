"""Controls (FROZEN.md 4) and injection-recovery (FROZEN.md 6) over census + earlyT spectra.
Outputs results/controls.csv and results/injection.csv."""
import sys, os, zlib, numpy as np, pandas as pd, warnings
from multiprocessing import Pool
warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.dirname(__file__)); import ph3lib as L

VMRS = [3e-9, 1e-8, 3e-8, 1e-7, 3e-7, 1e-6]


def job(args):
    obj, role, g, f, teff, logg = args
    rng = np.random.default_rng(zlib.crc32(f"{obj}|{g}|ctrl".encode()))
    lam, fl, er = L.read_spec(f)
    F = L.Fitter(lam, fl, er, teff, logg, g)
    base = F.fit()
    a0 = base['amps']['PH3']
    ctrl, inj = [], []
    # (a) reversed-wavelength scramble
    Fr = L.Fitter(lam, fl[::-1].copy(), er[::-1].copy(), teff, logg, g)
    r = L.evaluate(Fr, nsim=100, rng=rng)
    ctrl.append(dict(object=obj, role=role, grating=g, control='reversed', **{k: r[k] for k in ('a_ph3', 'z_formal', 'z_shift', 'p_co2', 'verdict')}))
    # (b) CO2 stress: CO2 amplitude x3-x10, no PH3; leakage into PH3 amplitude
    sims = F.co2_null(nsim=200, rng=rng, co2_range=(3.0, 10.0))
    ctrl.append(dict(object=obj, role=role, grating=g, control='co2_x3_10', a_ph3=np.median(sims),
                     z_formal=np.median(sims) / base['errs']['PH3'],
                     frac_gt3sig=np.mean(sims / base['errs']['PH3'] >= 3), frac_gt2sig=np.mean(sims / base['errs']['PH3'] >= 2)))
    # injection
    lf, tf = F.fine['PH3']
    for v in VMRS:
        trans = L.convolve_to(lf, np.exp(-(v / L.REFVMR['PH3']) * tf), lam)
        r = L.evaluate(F, nsim=100, rng=rng, flux=fl * trans)
        inj.append(dict(object=obj, role=role, grating=g, vmr_inj=v, a_rec=r['a_ph3'], a_base=a0,
                        a_exp=v / L.REFVMR['PH3'], z_formal=r['z_formal'], z_shift=r['z_shift'], p_co2=r['p_co2'], verdict=r['verdict']))
    print(obj, g, 'done', flush=True)
    return ctrl, inj


if __name__ == '__main__':
    T = pd.read_csv(os.path.join(L.ROOT, 'targets.csv'))
    T = T[T.role.isin(['census', 'earlyT'])]
    jobs = []
    for _, t in T.iterrows():
        for g, col in [('PRISM', 'prism_file'), ('G395H', 'g395h_file'), ('G395M', 'g395m_file')]:
            f = t[col]
            if isinstance(f, str) and f:
                jobs.append((t.object, t.role, g, f, t.teff, t.logg))
    # warm the cross-section cache serially
    for j in jobs:
        for m in L.MOLS: L.xsec(m, L.t_line(j[4]))
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 6) as p:
        res = p.map(job, jobs, chunksize=1)
    pd.DataFrame([c for r in res for c in r[0]]).to_csv(os.path.join(L.ROOT, 'results', 'controls.csv'), index=False)
    pd.DataFrame([c for r in res for c in r[1]]).to_csv(os.path.join(L.ROOT, 'results', 'injection.csv'), index=False)
