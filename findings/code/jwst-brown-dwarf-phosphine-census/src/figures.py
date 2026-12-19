import sys, os, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, 'src'); import ph3lib as L
BLUE, ORANGE, AQUA, TXT, TXT2 = '#257de0', '#f47230', '#00b894', '#191919', '#666666'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': TXT2, 'axes.labelcolor': TXT, 'xtick.color': TXT2, 'ytick.color': TXT2,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': '#e6e6e6', 'grid.linewidth': 0.6})
T = pd.read_csv('targets.csv').set_index('object')
# 1. residual spectra
fig, ax = plt.subplots(2, 1, figsize=(7.5, 5.5), sharex=True)
for a, o in zip(ax, ['Wolf 1130C', 'ULAS J1316+0755']):
    t = T.loc[o]; lam, fl, er = L.read_spec(t.g395h_file)
    F = L.Fitter(lam, fl, er, t.teff, t.logg, 'G395H')
    r = F.fit(); A = r['A']; cf = r['coef'].copy()
    k = F.K + 1 + r['mols'].index('PH3'); ph3 = -cf[k] * F.tmpl['PH3']; cf[k] = 0
    res = np.log(fl) - A @ cf
    b = 6; n = len(lam) // b * b
    a.plot(lam[:n].reshape(-1, b).mean(1), res[:n].reshape(-1, b).mean(1), color=TXT2, lw=1, label='data − (continuum + CO2, CO, CH4, H2O, NH3), binned ×6')
    a.plot(lam, ph3, color=ORANGE, lw=2, label=f'fitted PH3 template (a = {r["amps"]["PH3"]:.2f})')
    a.set_title(f'{o}  (G395H)', loc='left', color=TXT, fontsize=10); a.set_ylabel('Δ ln F')
ax[0].legend(frameon=False, fontsize=8, loc='lower left'); ax[1].set_xlabel('wavelength (µm)')
fig.tight_layout(); fig.savefig('figures/residuals_wolf1130c_ulas1316.png', dpi=150)
# 2. limits vs Teff
c = pd.read_csv('results/census_table.csv'); c['verdict'] = c.verdict.fillna('None')
c = c[c.role.isin(['census', 'earlyT'])]
fig, a = plt.subplots(figsize=(7.5, 4.5))
groups = [('[M/H] ≤ −0.5', c.mh_used <= -0.5, ORANGE), ('−0.5 < [M/H] ≤ −0.1', (c.mh_used > -0.5) & (c.mh_used <= -0.1), AQUA), ('[M/H] > −0.1', c.mh_used > -0.1, BLUE)]
for lab, m, col in groups:
    for g, mk, fill in [('G395H', 'o', True), ('G395M', 's', True), ('PRISM', 'o', False)]:
        s = c[m & (c.grating == g) & (c.verdict == 'None')]
        a.scatter(s.teff, s.vmr95 / 2.56, s=36, marker=mk, facecolors=col if fill else 'white', edgecolors=col, linewidths=1.5,
                  label=f'{lab}' if g == 'G395H' else None, zorder=3)
        a.scatter(s.teff, s.vmr95 / 2.56 * 0.8, marker='v', s=10, color=col, zorder=2)
w = c[c.verdict == 'Detection']
a.scatter(w.teff, w.vmr / 2.56, marker='*', s=220, color=ORANGE, edgecolors='white', linewidths=1, zorder=4)
a.annotate('Wolf 1130C (detection)', (w.teff.iloc[0], w.vmr.iloc[0] / 2.56), xytext=(12, 6), textcoords='offset points', color=TXT, fontsize=9)
for mh, ls in [(0, '-'), (-0.7, '--')]:
    a.axhline(4.4e-7 * 10 ** mh, color=TXT2, lw=1, ls=ls)
a.text(1290, 4.4e-7 * 1.1, 'all P as PH3, solar', fontsize=8, color=TXT2, ha='right')
a.text(290, 4.4e-7 * 10 ** -0.7 * 1.1, 'all P as PH3, [M/H] = −0.7', fontsize=8, color=TXT2, ha='left')
a.set_yscale('log'); a.set_xlabel('Teff (K)'); a.set_ylabel('PH3 VMR, 95% upper limit (Wolf-1130C-calibrated)')
a.set_title('Filled: G395H/M (line-resolved)   Open: PRISM', loc='left', fontsize=9, color=TXT2)
a.legend(frameon=False, fontsize=8, loc='lower right'); fig.tight_layout(); fig.savefig('figures/ph3_limits_vs_teff.png', dpi=150)
# 3. injection
inj = pd.read_csv('results/injection.csv'); inj['verdict'] = inj.verdict.fillna('None')
fig, a = plt.subplots(figsize=(6, 4))
for g, col in [('G395H', BLUE), ('PRISM', ORANGE)]:
    s = inj[inj.grating == g].groupby('vmr_inj').verdict.apply(lambda v: (v == 'Detection').mean())
    a.plot(s.index / 2.56, s.values, marker='o', ms=8, lw=2, color=col)
    a.annotate(f'{g} (N={inj[inj.grating == g].object.nunique()})', (s.index[-1] / 2.56, s.values[-1]), xytext=(6, -4), textcoords='offset points', color=TXT, fontsize=9)
a.set_xscale('log'); a.set_xlabel('injected PH3 VMR (Wolf-1130C-calibrated)'); a.set_ylabel('fraction recovered as Detection')
a.set_ylim(-0.03, 1.05); fig.tight_layout(); fig.savefig('figures/injection_recovery.png', dpi=150)
print('ok')
