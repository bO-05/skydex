#!/usr/bin/env python3
"""DR4 epoch-astrometry fitting library (stdlib only).

Follows the methodology of the verified Skydex entries
(hd-22781-b-and-six-gaia-dr4-true-masses/verify.py):
  - per-transit AL table: (t, psi, pf_al, pos_al, err_al)
  - linear basis  X5 = [sin psi, cos psi, pf, t sin psi, t cos psi]
  - X7 adds 0.5 t^2 (sin, cos); X9 adds (1/6) t^3 (sin, cos)
  - scan harmonics cos/sin 2psi, 3psi
  - Thiele-Innes orbit columns X*cos psi, X*sin psi, Y*cos psi, Y*sin psi
  - profiled common jitter (golden section on log jitter), linear MLE amplitudes
"""
import csv, ast, math, json

T0_JD = 2455197.5  # TCB t0 per Gaia epoch-file convention
G_AU3_MSUN_DAY2 = 2.959122082855911e-4
MJUP_MSUN = 0.0009547919384243268


# ---------------------------------------------------------------- parsing
def parse_arr(v):
    if not v:
        return []
    s = v.replace('false', 'False').replace('true', 'True')
    try:
        a = ast.literal_eval(s)
    except Exception:
        return [v]
    return list(a) if isinstance(a, (list, tuple)) else [a]


def parse_epoch_csv(path):
    """Reduce Gaia DR4 DataLink EPOCH_ASTROMETRY csv -> per-transit table."""
    rows = list(csv.DictReader(open(path)))
    out = []
    for r in rows:
        ot = parse_arr(r['obs_time_tcb']); psi = parse_arr(r['scan_pos_angle'])
        cal = parse_arr(r['centroid_pos_al']); err = parse_arr(r['centroid_pos_error_al'])
        used = parse_arr(r['used_by_agis_al']); gates = parse_arr(r['gates'])
        ccd = parse_arr(r['ccd_proc_flags'])
        if not ot:
            continue
        pf_al = float(r['parallax_factor_al']) if r.get('parallax_factor_al') else None
        n_max = min(len(ot), len(psi), len(cal), len(err))
        ts, ps, cs, es, gs = [], [], [], [], []
        for i in range(n_max):
            u = used[i] if i < len(used) else True
            c = ccd[i] if i < len(ccd) else 0
            if not u or c != 0:
                continue
            ts.append(ot[i]); ps.append(psi[i]); cs.append(cal[i]); es.append(err[i])
            gs.append(gates[i] if i < len(gates) else 0)
        if len(ts) < 3:
            continue
        n = len(ts)
        t_jd = [T0_JD + t / 1e9 / 86400.0 for t in ts]
        w = [1.0 / (e * e) for e in es]; sw = sum(w)
        out.append(dict(
            transit_id=r['transit_id'],
            t_jd=sum(t_jd) / n,
            n_ccd=n,
            pos_al_mas=sum(c * wi for c, wi in zip(cs, w)) / sw,
            err_al_mas=math.sqrt(1.0 / sw),
            psi_rad=math.radians(sum(ps) / n),
            pf_al=pf_al,
            gates=min(gs),
            g_mag=float(r['g_mag']),
            multipeak=str(r['multipeak']).lower() == 'true',
            blended=str(r['blended']).lower() == 'true'))
    out.sort(key=lambda x: x['t_jd'])
    return out


# ---------------------------------------------------------------- linear algebra (stdlib)
def solve_linear(a_in, b_in):
    n = len(b_in)
    a = [row[:] + [b_in[i]] for i, row in enumerate(a_in)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(a[r][col]))
        a[col], a[piv] = a[piv], a[col]
        diag = a[col][col]
        if abs(diag) < 1e-18:
            raise ValueError('Singular normal matrix')
        inv_d = 1.0 / diag
        for j in range(col, n + 1):
            a[col][j] *= inv_d
        for r in range(n):
            if r == col:
                continue
            f = a[r][col]
            if f != 0.0:
                for j in range(col, n + 1):
                    a[r][j] -= f * a[col][j]
    return [a[i][n] for i in range(n)]


def profile_logl(cols, y, e, sig):
    m = len(cols); n = len(y)
    s2 = sig * sig
    w = [1.0 / (ek * ek + s2) for ek in e]
    xtx = [[0.0] * m for _ in range(m)]
    xty = [0.0] * m
    for i in range(m):
        ci = cols[i]
        xty[i] = sum(ci[k] * w[k] * y[k] for k in range(n))
        for j in range(i, m):
            cj = cols[j]
            val = sum(ci[k] * w[k] * cj[k] for k in range(n))
            xtx[i][j] = val; xtx[j][i] = val
    beta = solve_linear(xtx, xty)
    chi2 = 0.0; logdet = 0.0
    two_pi = 2.0 * math.pi
    res = []
    for k in range(n):
        pred = sum(beta[i] * cols[i][k] for i in range(m))
        rk = y[k] - pred
        res.append(rk)
        vk = e[k] * e[k] + s2
        chi2 += (rk * rk) / vk
        logdet += math.log(two_pi * vk)
    return -0.5 * (logdet + chi2), beta, res


def fit_linear_mle(cols, y, e):
    gr = 0.5 * (math.sqrt(5.0) - 1.0)
    lo, hi = -9.0, 3.0
    c = hi - gr * (hi - lo)
    d = lo + gr * (hi - lo)
    fc = profile_logl(cols, y, e, math.exp(c))[0]
    fd = profile_logl(cols, y, e, math.exp(d))[0]
    for _ in range(45):
        if fc > fd:
            hi, d, fd = d, c, fc
            c = hi - gr * (hi - lo)
            fc = profile_logl(cols, y, e, math.exp(c))[0]
        else:
            lo, c, fc = c, d, fd
            d = lo + gr * (hi - lo)
            fd = profile_logl(cols, y, e, math.exp(d))[0]
    sig_opt = math.exp(0.5 * (lo + hi))
    ll1, b1, r1 = profile_logl(cols, y, e, sig_opt)
    ll0, b0, r0 = profile_logl(cols, y, e, 1e-6)
    if ll0 >= ll1:
        return ll0, 0.0, b0, r0
    return ll1, sig_opt, b1, r1


# ---------------------------------------------------------------- orbit machinery
def solve_kepler(m_rad, ecc):
    m_wrap = (m_rad + math.pi) % (2.0 * math.pi) - math.pi
    if ecc < 1e-12:
        return m_wrap
    e_an = m_wrap + ecc * math.sin(m_wrap) + 0.5 * ecc * ecc * math.sin(2.0 * m_wrap)
    for _ in range(25):
        de = (e_an - ecc * math.sin(e_an) - m_wrap) / (1.0 - ecc * math.cos(e_an))
        e_an -= de
        if abs(de) < 1e-13:
            break
    return e_an


def campbell_to_ti(a0, inc_rad, w_rad, om_rad):
    ci = math.cos(inc_rad)
    cw, sw = math.cos(w_rad), math.sin(w_rad)
    co, so = math.cos(om_rad), math.sin(om_rad)
    return (a0 * (cw * co - sw * so * ci),
            a0 * (cw * so + sw * co * ci),
            a0 * (-sw * co - cw * so * ci),
            a0 * (-sw * so + cw * co * ci))


def ti_to_campbell(A, B, F, G):
    u = 0.5 * (A * A + B * B + F * F + G * G)
    v = A * G - B * F
    disc = max(0.0, u * u - v * v)
    a0 = math.sqrt(max(0.0, u + math.sqrt(disc)))
    if a0 < 1e-15:
        return 0.0, 90.0, 0.0, 0.0
    cos_i = max(-1.0, min(1.0, v / (a0 * a0)))
    inc_deg = math.degrees(math.acos(cos_i))
    wp = math.atan2(B - F, A + G)
    wm = math.atan2(-B - F, A - G)
    w_deg = math.degrees(0.5 * (wp + wm)) % 360.0
    om_deg = math.degrees(0.5 * (wp - wm)) % 360.0
    return a0, inc_deg, w_deg, om_deg


def solve_true_mass_mjup(a0_mas, P_d, plx_mas, m1):
    a0_au = a0_mas / plx_mas
    rhs = a0_au * ((4.0 * math.pi * math.pi) / (G_AU3_MSUN_DAY2 * P_d * P_d)) ** (1.0 / 3.0)
    m2 = rhs * (m1 ** (2.0 / 3.0))
    for _ in range(25):
        m2 = rhs * ((m1 + m2) ** (2.0 / 3.0))
    return m2 / MJUP_MSUN


def orbit_xy(bjd, P_d, Tp_d, e):
    Xo, Yo = [], []
    rt = math.sqrt(max(1e-12, 1.0 - e * e))
    for t in bjd:
        E = solve_kepler(2.0 * math.pi * (t - Tp_d) / P_d, e)
        Xo.append(math.cos(E) - e)
        Yo.append(rt * math.sin(E))
    return Xo, Yo


# ---------------------------------------------------------------- design matrices
def make_basis(tr, t_ref=None):
    bjd = [t['t_jd'] for t in tr]
    if t_ref is None:
        t_ref = sum(bjd) / len(bjd)
    dt = [(t - t_ref) / 365.25 for t in bjd]
    psi = [t['psi_rad'] for t in tr]
    sp = [math.sin(p) for p in psi]
    cp = [math.cos(p) for p in psi]
    pf = [t['pf_al'] for t in tr]
    y = [t['pos_al_mas'] for t in tr]
    err = [t['err_al_mas'] for t in tr]
    X5 = [sp, cp, pf, [d * s for d, s in zip(dt, sp)], [d * c for d, c in zip(dt, cp)]]
    X7 = X5 + [[0.5 * d * d * s for d, s in zip(dt, sp)], [0.5 * d * d * c for d, c in zip(dt, cp)]]
    X9 = X7 + [[(d ** 3 / 6.0) * s for d, s in zip(dt, sp)], [(d ** 3 / 6.0) * c for d, c in zip(dt, cp)]]
    Xscan = X5 + [[math.cos(2 * p) for p in psi], [math.sin(2 * p) for p in psi],
                  [math.cos(3 * p) for p in psi], [math.sin(3 * p) for p in psi]]
    return dict(bjd=bjd, dt=dt, psi=psi, sp=sp, cp=cp, pf=pf, y=y, err=err,
                X5=X5, X7=X7, X9=X9, Xscan=Xscan, t_ref=t_ref)


def fit_ti(tr, basis, P_d, Tp_d, e):
    """5p + 4 free Thiele-Innes amplitudes at fixed (P, Tp, e). Returns (ll, beta, res)."""
    Xo, Yo = orbit_xy(basis['bjd'], P_d, Tp_d, e)
    sp, cp = basis['sp'], basis['cp']
    Xti = basis['X5'] + [[x * c for x, c in zip(Xo, cp)], [x * s for x, s in zip(Xo, sp)],
                         [yk * c for yk, c in zip(Yo, cp)], [yk * s for yk, s in zip(Yo, sp)]]
    ll, sig, beta, res = fit_linear_mle(Xti, basis['y'], basis['err'])
    return ll, beta, res, Xo, Yo


def bic(ll, n, k):
    return k * math.log(n) - 2.0 * ll
