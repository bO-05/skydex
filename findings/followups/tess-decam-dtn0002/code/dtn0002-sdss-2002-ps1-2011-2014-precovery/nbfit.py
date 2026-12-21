"""nbfit.py OUT.json SEED.json ASTROM.json... [--sig 8] [--minpeak 4] [--drop JD,JD] [--kepler]
N-body orbit fit (Sun + inner planets lumped into the Sun, Jupiter, Saturn, Uranus, Neptune as perturbers on JPL Horizons
positions) to positions from several sources.  Needed when the arc is long enough (>~10 yr) that the barycentric two-body
model used by bary.py is wrong at the 0.2-1" level.  ASTROM entries: jd (TDB), ra, dec (deg), sig (arcsec), lab
(TESS: seen from the spacecraft; PS1/ZTF/DECam: topocentric; other: geocentric).
Module use: nb = NB(jd_min, jd_max); ra, dec = nb.radec(state, epoch, times, obs).
"""
import sys, os, json, argparse
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bary, geom

GM = {'10': 2.9591220828559115e-4 + 4.9125e-11 + 7.2435e-10 + 8.9970e-10 + 9.5495e-11, '5': 2.825345909524226e-7, '6': 8.459715185680659e-8,
      '7': 1.292024916781969e-8, '8': 1.524358900784276e-8}
C_AUD = 173.14463267424034


class NB:
    def __init__(self, jd0, jd1, step='4d'):
        j0 = np.floor(jd0 / 1000) * 1000 - 200; j1 = np.ceil(jd1 / 1000) * 1000 + 200
        self.spl = {}
        for b in GM:
            jd, xyz = geom.horizons_vectors(b, j0, j1, step, center='500@0')
            self.spl[b] = CubicSpline(jd, xyz, axis=0)
        self.gm = np.array([GM[b] for b in GM]); self.keys = list(GM)

    def acc(self, t, y):
        r = y[:3]; a = np.zeros(3)
        for b, gm in zip(self.keys, self.gm):
            d = r - self.spl[b](t); a -= gm * d / np.dot(d, d) ** 1.5
        return np.r_[y[3:], a]

    def propagate(self, state, epoch, t0, t1):
        """dense solutions backward to t0 and forward to t1"""
        sol = []
        for te in (t0, t1):
            if te == epoch:
                sol.append(None); continue
            sol.append(solve_ivp(self.acc, (epoch, te), state, method='DOP853', rtol=1e-11, atol=1e-13, dense_output=True, max_step=40.).sol)
        return sol

    def positions(self, state, epoch, times):
        times = np.atleast_1d(times); lo = min(times.min(), epoch) - 2; hi = max(times.max(), epoch) + 2
        sb, sf = self.propagate(np.asarray(state, float), epoch, lo, hi)
        return lambda t: (sb(t) if t < epoch else sf(t))[:3]

    def direction(self, state, epoch, times, obs):
        times = np.atleast_1d(np.asarray(times, float)); f = self.positions(state, epoch, times); out = np.zeros((len(times), 3))
        for k, t in enumerate(times):
            lt = 0.0
            for _ in range(3):
                rho = f(t - lt) - obs[k]; d = np.linalg.norm(rho); lt = d / C_AUD
            out[k] = rho / d
        return out

    def radec(self, state, epoch, times, obs):
        u = self.direction(state, epoch, times, obs)
        return np.degrees(np.arctan2(u[:, 1], u[:, 0])) % 360, np.degrees(np.arcsin(u[:, 2]))


def observers(T, lab):
    T = np.asarray(T, float); obs = np.zeros((len(T), 3))
    for k, (t, l) in enumerate(zip(T, lab)):
        obs[k] = bary.observer('-95', [t])[0] if l == 'TESS' else bary.observer('399', [t])[0] + bary.site(l, t)[0]
    return obs


def helio_elements(nb, state, epoch):
    """heliocentric J2000 ecliptic osculating elements at epoch"""
    h = 0.5; ps = np.array([nb.spl['10'](epoch + d) for d in (-h, 0, h)])
    r = state[:3] - ps[1]; v = state[3:] - (ps[2] - ps[0]) / (2 * h)
    el = bary.elements(np.r_[r, v], mu=0.01720209895 ** 2)
    return el


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('seed'); ap.add_argument('astrom', nargs='+')
    ap.add_argument('--sig', type=float, default=8.0); ap.add_argument('--minpeak', type=float, default=4.0); ap.add_argument('--drop', default='')
    ap.add_argument('--kepler', action='store_true', help='two-body barycentric model instead (for comparison)')
    a = ap.parse_args()
    O = []
    for f in a.astrom:
        O += [o for o in json.load(open(f)) if o.get('peak', 99) >= a.minpeak]
    drop = [float(x) for x in a.drop.split(',') if x]
    O = [o for o in O if not any(abs(o["jd"] - d) < 0.0005 for d in drop)]
    O.sort(key=lambda o: o['jd'])
    T = np.array([o['jd'] for o in O]); ra = np.array([o['ra'] for o in O]); de = np.array([o['dec'] for o in O])
    lab = [o.get('lab', 'TESS') for o in O]
    sig = np.array([max(o['sig'], a.sig) if l == 'TESS' else o['sig'] for o, l in zip(O, lab)])
    obs = observers(T, lab)
    S = json.load(open(a.seed)); ep = S['epoch']; x0 = np.array(S['state'])[:6]
    nb = NB(min(T.min(), ep), max(T.max(), ep))
    east, north = bary.tangent(ra, de); sr = np.radians(sig / 3600)
    SC = np.r_[np.full(3, 1.), np.full(3, 1e-3)]

    def res(p):
        x = p * SC
        u = bary.direction(x, ep, T, obs, bary.MU) if a.kepler else nb.direction(x, ep, T, obs)
        return np.r_[np.sum(u * east, 1) / sr, np.sum(u * north, 1) / sr]

    sol = least_squares(res, x0 / SC, x_scale=np.r_[np.full(3, 1e-3), np.full(3, 1e-3)], diff_step=1e-7, xtol=1e-14, ftol=1e-14)
    x = sol.x * SC; r = sol.fun; n = len(T); chi2 = float(np.sum(r ** 2))
    J = sol.jac / SC[None, :]; cov = np.linalg.inv(J.T @ J)
    print('%d positions, chi2 %.2f for %d residuals, 6 parameters (%s)' % (n, chi2, 2 * n, 'two-body' if a.kepler else 'N-body'))
    for l in sorted(set(lab)):
        m = np.array([x_ == l for x_ in lab]); rr = np.r_[r[:n][m] * sig[m], r[n:][m] * sig[m]]
        print('  %-5s %2d positions, rms %.2f" (chi2 %.1f)' % (l, m.sum(), np.sqrt(np.mean(rr ** 2)), np.sum(r[:n][m] ** 2 + r[n:][m] ** 2)))
    for k in range(n):
        if lab[k] != 'TESS':
            print('  %-5s JD %.4f resid E %+6.2f" N %+6.2f" (sigma %.2f)' % (lab[k], T[k], -r[k] * sig[k], -r[n + k] * sig[k], sig[k]))
    elb = bary.elements(x); elh = helio_elements(nb, x, ep)
    # element uncertainties by propagation
    def elv(xx):
        e_ = helio_elements(nb, xx, ep); return np.array([e_['a'], e_['e'], e_['q'], e_['i'], e_['Om'], e_['w'], e_['M']])
    e0 = elv(x); Je = np.zeros((7, 6))
    for k in range(6):
        h = 1e-7 * max(abs(x[k]), 1e-3); xp = x.copy(); xp[k] += h; Je[:, k] = (elv(xp) - e0) / h
    E = np.sqrt(np.diag(Je @ cov @ Je.T))
    print('heliocentric osculating elements at JD %.2f (TDB):' % ep)
    for nm, v_, e_ in zip(['a', 'e', 'q', 'i', 'node', 'argperi', 'M'], e0, E):
        print('  %-8s %.6f +- %.6f' % (nm, v_, e_))
    print('  Q %.2f au, P %.1f yr, r %.3f au' % (elh['Q'], elh['P'], np.linalg.norm(x[:3] - nb.spl['10'](ep))))
    json.dump(dict(bary=True, nbody=not a.kepler, chi2=chi2, el=elb, helio=elh, helio_sigma=dict(zip(['a', 'e', 'q', 'i', 'Om', 'w', 'M'], E.tolist())),
                   state=x.tolist(), epoch=ep, cov=cov.tolist(), tess=dict(T=T.tolist(), ra=ra.tolist(), dec=de.tolist(), sig=sig.tolist()), lab=lab), open(a.out, 'w'), indent=1)
