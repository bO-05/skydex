"""PH3 census pipeline library. Implements FROZEN.md sections 2-4 exactly."""
import os, functools, numpy as np
from astropy.io import fits
from numpy.polynomial import legendre

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HDIR = os.path.join(ROOT, 'data', 'hitran')
CACHE = os.path.join(ROOT, 'data', 'xsec_cache')
os.makedirs(CACHE, exist_ok=True)

WIN = (4.10, 4.40)
NU_RANGE = (2030.0, 2710.0)          # cm-1  -> 3.69-4.93 um
DNU = 0.02
P_EFF_BAR = 3.0
MU, MH = 2.3, 1.6726e-24
REFVMR = {'PH3': 1e-7, 'CO2': 1e-8, 'CO': 1e-6, 'CH4': 1e-3, 'H2O': 1e-3, 'NH3': 1e-5}
MOLS = ['PH3', 'CO2', 'CO', 'CH4', 'H2O', 'NH3']
SHIFTS = np.concatenate([-np.arange(0.06, 0.301, 0.02), np.arange(0.06, 0.301, 0.02)])


def t_line(teff):
    if not np.isfinite(teff):
        teff = 800.0
    return float(np.clip(1.2 * teff, 300, 1500))


@functools.lru_cache(maxsize=None)
def xsec(mol, T):
    """Cross-section [cm2/molecule] on the nu grid at temperature T (rounded to 50 K), P_eff."""
    T = int(round(T / 50.0) * 50)
    f = os.path.join(CACHE, f'{mol}_{T}.npy')
    nu = np.arange(NU_RANGE[0], NU_RANGE[1], DNU)
    if os.path.exists(f):
        return nu, np.load(f)
    import hapi
    import contextlib, io
    cwd = os.getcwd(); os.chdir(HDIR)
    try:
      with contextlib.redirect_stdout(io.StringIO()):
        hapi.db_begin('.')
        _, k = hapi.absorptionCoefficient_Lorentz(SourceTables=mol, HITRAN_units=True, OmegaGrid=nu,
                                                  Environment={'T': float(T), 'p': P_EFF_BAR / 1.01325},
                                                  OmegaWingHW=50.0)
    finally:
        os.chdir(cwd)
    np.save(f, k)
    return nu, k


def ncol(logg):
    g = 10 ** (logg if np.isfinite(logg) else 5.0)
    return P_EFF_BAR * 1e6 / (MU * MH * g)


def tau_fine(mol, teff, logg):
    """Reference optical depth (VMR=REFVMR) vs wavelength (um, increasing)."""
    nu, k = xsec(mol, t_line(teff))
    lam = 1e4 / nu[::-1]
    return lam, REFVMR[mol] * ncol(logg) * k[::-1]


def convolve_to(lam_f, y_f, lam_out, shift=0.0):
    """Gaussian convolution with FWHM = 2.2 x local pixel spacing of lam_out, sampled at lam_out.
    shift: template moved by +shift um (i.e. evaluate at lam_out - shift)."""
    dl = np.gradient(lam_out)
    sig = 2.2 * np.abs(dl) / 2.3548
    out = np.empty_like(lam_out)
    step = lam_f[1] - lam_f[0]  # not uniform, but locally fine; use searchsorted windows
    for i, (l0, s) in enumerate(zip(lam_out - shift, sig)):
        a, b = np.searchsorted(lam_f, [l0 - 4 * s, l0 + 4 * s])
        if b - a < 2:
            out[i] = np.interp(l0, lam_f, y_f); continue
        x = lam_f[a:b]; w = np.exp(-0.5 * ((x - l0) / s) ** 2) * np.gradient(x)
        out[i] = np.sum(w * y_f[a:b]) / np.sum(w)
    return out


def read_spec(path):
    p = path if os.path.isabs(path) else os.path.join(ROOT, 'data', 'x1d', path)
    h = fits.open(p)
    best = None
    for e in h[1:]:
        if e.name != 'EXTRACT1D':
            continue
        d = e.data
        w, f, s = [np.asarray(d[c], float) for c in ('WAVELENGTH', 'FLUX', 'FLUX_ERROR')]
        m = (w > WIN[0]) & (w < WIN[1])
        snr = np.nanmedian(f[m] / s[m]) if m.sum() else -1
        if best is None or snr > best[3]:
            best = (w, f, s, snr)
    w, f, s, _ = best
    m = (w >= WIN[0]) & (w <= WIN[1]) & np.isfinite(f) & np.isfinite(s) & (s > 0) & (f > 0)
    o = np.argsort(w[m])
    return w[m][o], f[m][o], s[m][o]


def design(lam, templates, K):
    x = 2 * (lam - WIN[0]) / (WIN[1] - WIN[0]) - 1
    P = np.stack([legendre.legval(x, np.eye(K + 1)[k]) for k in range(K + 1)], 1)
    T = np.stack([-t for t in templates], 1) if templates else np.zeros((len(lam), 0))
    return np.hstack([P, T])


def wlsq(A, y, w):
    Aw = A * w[:, None]; yw = y * w
    coef, *_ = np.linalg.lstsq(Aw, yw, rcond=None)
    cov = np.linalg.pinv(Aw.T @ Aw)
    r = (y - A @ coef) * w
    return coef, cov, r


class Fitter:
    """Holds a spectrum and its convolved templates; performs the frozen fit."""

    def __init__(self, lam, flux, err, teff, logg, grating):
        self.lam, self.flux, self.err = lam, flux, err
        self.K = 2 if grating == 'PRISM' else 4
        self.teff, self.logg = teff, logg
        self.fine = {m: tau_fine(m, teff, logg) for m in MOLS}
        self.tmpl = {m: convolve_to(*self.fine[m], lam) for m in MOLS}
        self.mask = np.ones(len(lam), bool)

    def _fit(self, y, w, tm, mask):
        A = design(self.lam, tm, self.K)
        coef, cov, r = wlsq(A[mask], y[mask], w[mask])
        return coef, cov, r, A

    def fit(self, flux=None, ph3_template=None, with_ph3=True, clip=True, err=None):
        flux = self.flux if flux is None else flux
        err = self.err if err is None else err
        good = flux > 0
        y = np.where(good, np.log(np.where(good, flux, 1)), 0)
        w = np.where(good, flux / err, 0)
        mols = MOLS if with_ph3 else MOLS[1:]
        tm = [(ph3_template if (m == 'PH3' and ph3_template is not None) else self.tmpl[m]) for m in mols]
        mask = good.copy()
        for it in range(3 if clip else 1):
            coef, cov, r, A = self._fit(y, w, tm, mask)
            if not clip or it == 2:
                break
            full = (y - A @ coef) * w
            new = good & (np.abs(full) < 5 * np.std(r))
            if new.sum() == mask.sum():
                break
            mask = new
        dof = max(mask.sum() - A.shape[1], 1)
        chi2nu = np.sum(r ** 2) / dof
        K1 = self.K + 1
        amps = dict(zip(mols, coef[K1:]))
        errs = dict(zip(mols, np.sqrt(np.diag(cov))[K1:] * np.sqrt(max(1.0, chi2nu))))
        return dict(amps=amps, errs=errs, chi2nu=chi2nu, coef=coef, A=A, mask=mask, mols=mols)

    def shifted_null(self, flux=None):
        if not hasattr(self, '_shifted'):
            self._shifted = [convolve_to(*self.fine['PH3'], self.lam, shift=s) for s in SHIFTS]
        return np.array([self.fit(flux=flux, ph3_template=t)['amps']['PH3'] for t in self._shifted])

    def co2_null(self, nsim=300, rng=None, flux=None, co2_range=(0.5, 2.0)):
        rng = np.random.default_rng(0) if rng is None else rng
        f0 = self.fit(flux=flux, with_ph3=False)
        coef = f0['coef'].copy(); A = f0['A']
        ico2 = self.K + 1 + f0['mols'].index('CO2')
        sc = np.sqrt(max(1.0, f0['chi2nu']))
        out = np.empty(nsim)
        for i in range(nsim):
            c = coef.copy(); c[ico2] *= rng.uniform(*co2_range)
            model = np.exp(A @ c)
            fs = model + rng.normal(0, self.err * sc)
            out[i] = self.fit(flux=fs, clip=False)['amps']['PH3']
        return out


def evaluate(F, nsim=300, rng=None, flux=None):
    r = F.fit(flux=flux)
    a, sa = r['amps']['PH3'], r['errs']['PH3']
    ash = F.shifted_null(flux=flux)
    med = np.median(ash); sh = 1.4826 * np.median(np.abs(ash - med))
    zs = (a - med) / sh if sh > 0 else np.nan
    aco = F.co2_null(nsim=nsim, rng=rng, flux=flux)
    p = np.mean(aco >= a)
    from scipy.stats import norm
    zc = norm.isf(p) if p > 0 else 3.4
    zf = a / sa
    det = (a > 0) and zf >= 3 and zs >= 3 and p <= 0.0033
    tent = (a > 0) and zf >= 2 and zs >= 2 and p <= 0.023
    a95 = max(a, 0) + 1.645 * max(sa, sh)
    return dict(a_ph3=a, sig_formal=sa, z_formal=zf, shift_med=med, sig_shift=sh, z_shift=zs,
                p_co2=p, z_co2=zc, chi2nu=r['chi2nu'], a_co2=r['amps']['CO2'], z_co2amp=r['amps']['CO2'] / r['errs']['CO2'],
                verdict='Detection' if det else ('Tentative' if tent else 'None'),
                a95=a95, vmr=a * REFVMR['PH3'], vmr95=a95 * REFVMR['PH3'], npix=int(r['mask'].sum()))
