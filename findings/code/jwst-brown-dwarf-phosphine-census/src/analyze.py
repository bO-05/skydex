"""Summarise census (FROZEN.md 4, 7): per-object table, false-alarm rates, depletion trends."""
import os, sys, numpy as np, pandas as pd
from scipy import stats, optimize
sys.path.insert(0, os.path.dirname(__file__)); import ph3lib as L
R = os.path.join(L.ROOT, 'results')
c = pd.read_csv(os.path.join(R, 'census_raw.csv')); c['verdict'] = c.verdict.fillna('None')
T = pd.read_csv(os.path.join(L.ROOT, 'targets.csv'))
PRI = {'G395H': 0, 'G395M': 1, 'PRISM': 2}
c['pri'] = c.grating.map(PRI)
best = c.sort_values('pri').groupby('object').head(1).set_index('object')
VMR_EQ0 = 4.4e-7


def binom_ci(k, n):
    lo = stats.beta.ppf(0.025, k, n - k + 1) if k > 0 else 0.0
    hi = stats.beta.ppf(0.975, k + 1, n - k) if k < n else 1.0
    return lo, hi


out = []
# ---------------- per-object table
best['mh_used'] = T.set_index('object').loc[best.index, 'mh_nominal']
best['vmr_eq'] = VMR_EQ0 * 10 ** best.mh_used
best['logD_lim'] = np.log10(best.vmr95 / best.vmr_eq)
best['logD_est'] = np.where(best.a_ph3 > 0, np.log10(np.clip(best.vmr, 1e-15, None) / best.vmr_eq), np.nan)
tab = best[['role', 'grating', 'teff', 'mh_used', 'logg', 'a_ph3', 'sig_formal', 'sig_shift', 'z_formal', 'z_shift', 'p_co2', 'chi2nu', 'verdict', 'vmr', 'vmr95', 'logD_lim']]
tab.sort_values(['role', 'teff']).to_csv(os.path.join(R, 'census_table.csv'))

# all-grating verdict summary
for role in ['census', 'earlyT', 'Lneg']:
    for g in ['G395H', 'G395M', 'PRISM']:
        s = c[(c.role == role) & (c.grating == g)]
        if len(s) == 0: continue
        nd, nt = (s.verdict == 'Detection').sum(), (s.verdict == 'Tentative').sum()
        out.append(f'{role:7s} {g:6s} N={len(s):3d}  Detection={nd}  Tentative={nt}  ' +
                   ', '.join(f'{o}({v[0]})' for o, v in zip(s.object, s.verdict) if v != 'None'))

# ---------------- false-alarm rates
L_ = c[c.role == 'Lneg']
k = ((L_.verdict == 'Detection') | (L_.verdict == 'Tentative')).sum(); n = len(L_)
out.append(f'\nL-dwarf negatives (all gratings): {k}/{n} flagged (Det or Tent); 95% CI {binom_ci(k, n)}')
kd = (L_.verdict == 'Detection').sum()
out.append(f'L-dwarf negatives Detection-only: {kd}/{n}; 95% CI {binom_ci(kd, n)}')
for g in ['G395H', 'PRISM']:
    s = L_[L_.grating == g]
    kk = (s.verdict != 'None').sum()
    out.append(f'  Lneg {g}: {kk}/{len(s)} flagged; CI {binom_ci(kk, len(s))}')
cp = os.path.join(R, 'controls.csv')
if os.path.exists(cp):
    ct = pd.read_csv(cp); ct['verdict'] = ct.verdict.fillna('None')
    rv = ct[ct.control == 'reversed']
    kk = (rv.verdict != 'None').sum(); kd = (rv.verdict == 'Detection').sum()
    out.append(f'Reversed-spectrum scramble (census+earlyT): {kk}/{len(rv)} flagged (Det {kd}); CI {binom_ci(kk, len(rv))}')
    for g in ['G395H', 'G395M', 'PRISM']:
        s = rv[rv.grating == g]
        if len(s): out.append(f'  reversed {g}: {(s.verdict != "None").sum()}/{len(s)}')
    co = ct[ct.control == 'co2_x3_10']
    out.append(f'CO2 x3-10 stress: median frac(a_PH3 >= 3 sigma_formal) = {co.frac_gt3sig.median():.3f}, '
               f'max = {co.frac_gt3sig.max():.3f} ({co.loc[co.frac_gt3sig.idxmax(), "object"]} {co.loc[co.frac_gt3sig.idxmax(), "grating"]}); '
               f'spectra with >5% leakage: {(co.frac_gt3sig > 0.05).sum()}/{len(co)}')
    for g in ['G395H', 'G395M', 'PRISM']:
        s = co[co.grating == g]
        if len(s): out.append(f'  CO2 stress {g}: median leak frac {s.frac_gt3sig.median():.3f}; N>5%: {(s.frac_gt3sig > 0.05).sum()}/{len(s)}')

# ---------------- injection
ip = os.path.join(R, 'injection.csv')
if os.path.exists(ip):
    inj = pd.read_csv(ip); inj['verdict'] = inj.verdict.fillna('None')
    inj['det'] = inj.verdict == 'Detection'
    inj['ratio'] = (inj.a_rec - inj.a_base) / inj.a_exp
    out.append('\nInjection-recovery (Detection fraction; median recovered/injected amplitude):')
    for g in ['G395H', 'G395M', 'PRISM']:
        s = inj[inj.grating == g]
        if len(s) == 0: continue
        line = f'  {g}: ' + '  '.join(f'{v:.0e}:{s[s.vmr_inj == v].det.mean():.2f}/{s[s.vmr_inj == v].ratio.median():.2f}' for v in sorted(s.vmr_inj.unique()))
        out.append(line)
    # per-object 50% completeness (interpolated in log VMR on the Detection indicator)
    comp = {}
    for (o, g), s in inj.groupby(['object', 'grating']):
        s = s.sort_values('vmr_inj'); d = s.det.values
        idx = np.where(d)[0]
        comp[(o, g)] = s.vmr_inj.values[idx[0]] if len(idx) else np.nan  # first detected injected VMR
    cm = pd.Series(comp, name='vmr_first_detected').reset_index().rename(columns={'level_0': 'object', 'level_1': 'grating'})
    cm.to_csv(os.path.join(R, 'injection_completeness.csv'), index=False)
    for g in ['G395H', 'G395M', 'PRISM']:
        s = cm[cm.grating == g]
        if len(s): out.append(f'  {g}: lowest injected VMR detected, median over objects = {np.nanmedian(s.vmr_first_detected):.1e}; never detected (<=1e-6): {s.vmr_first_detected.isna().sum()}/{len(s)}')

# ---------------- trends (Tobit) on census, Teff<=1100, best grating
d = best[(best.role == 'census') & (best.teff <= 1100)].copy()
d['det'] = d.verdict == 'Detection'
d['y'] = np.where(d.det, np.log10(d.vmr / d.vmr_eq), d.logD_lim)
d['logg_f'] = d.logg


def tobit_nll(p, X, y, det):
    beta, ls = p[:-1], p[-1]; s = np.exp(ls); mu = X @ beta
    ll = np.where(det, stats.norm.logpdf(y, mu, s), stats.norm.logcdf((y - mu) / s))
    return -ll.sum()


def tobit(X, y, det):
    p0 = np.r_[np.linalg.lstsq(X, y, rcond=None)[0], np.log(np.std(y) + 0.1)]
    r = optimize.minimize(tobit_nll, p0, args=(X, y, det), method='Nelder-Mead', options=dict(maxiter=20000, xatol=1e-6, fatol=1e-8))
    return r.x, r.fun


def lr_test(cols, dd, nperm=1000, rng=np.random.default_rng(1)):
    dd = dd.dropna(subset=cols)
    y, det = dd.y.values, dd.det.values
    X0 = np.ones((len(dd), 1))
    X1 = np.column_stack([X0] + [dd[c].values for c in cols])
    _, f0 = tobit(X0, y, det); b, f1 = tobit(X1, y, det)
    lr = 2 * (f0 - f1); p_chi = stats.chi2.sf(lr, len(cols))
    perm = []
    for _ in range(nperm):
        idx = rng.permutation(len(dd))
        Xp = np.column_stack([X0] + [dd[c].values[idx] for c in cols])
        perm.append(2 * (f0 - tobit(Xp, y, det)[1]))
    p_perm = (np.sum(np.array(perm) >= lr) + 1) / (nperm + 1)
    return len(dd), int(det.sum()), b, lr, p_chi, p_perm


d['teff_k'] = d.teff / 1000.0
out.append(f'\nTrend test sample: census, Teff<=1100 K, N={len(d)}, detections={d.det.sum()}')
for cols in [['teff_k'], ['mh_used'], ['logg_f'], ['teff_k', 'mh_used']]:
    n, nd, b, lr, pc, pp = lr_test(cols, d, nperm=300)
    out.append(f'  logD ~ {"+".join(cols):16s} N={n} det={nd}  slopes={np.round(b[1:-1], 3)}  LR={lr:.2f} p_chi2={pc:.3f} p_perm={pp:.3f}')
# simple descriptive: limits by metallicity class
d['mhcls'] = pd.cut(d.mh_used, [-3, -0.5, -0.1, 1], labels=['MP([M/H]<=-0.5)', 'mild', 'solar+'])
for k_, s in d.groupby('mhcls'):
    if len(s):
        out.append(f'  {k_}: N={len(s)} det={s.det.sum()} median VMR95={s.vmr95.median():.1e} median logD_lim={s.logD_lim.median():.2f}')
d.to_csv(os.path.join(R, 'trend_sample.csv'))
txt = '\n'.join(out)
open(os.path.join(R, 'summary.txt'), 'w').write(txt)
print(txt)
