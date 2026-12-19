"""Geometry helpers: TESS ephemeris from Horizons, parallax curvature, trial grids."""
import io, os, json, urllib.request, urllib.parse
import numpy as np

GM = 2.9591220828559115e-4  # au^3/day^2
RAD2ARCSEC = 206264.806
PIX = 21.0  # arcsec per TESS pixel (approx; real Jacobian used where it matters)

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eph_cache')


def horizons_vectors(cmd, jd0, jd1, step='1h', center='500@10'):
    """Heliocentric (ICRF equatorial) positions, au, of body cmd. Returns jd(TDB), xyz."""
    os.makedirs(CACHE, exist_ok=True)
    fn = os.path.join(CACHE, f"{cmd}_{jd0:.2f}_{jd1:.2f}_{step}_{center}.npy".replace('@', 'a'))
    if os.path.exists(fn):
        a = np.load(fn)
        return a[:, 0], a[:, 1:4]
    q = dict(format='text', COMMAND=f"'{cmd}'", EPHEM_TYPE='VECTORS', CENTER=f"'{center}'",
             START_TIME=f"'JD{jd0}'", STOP_TIME=f"'JD{jd1}'", STEP_SIZE=f"'{step}'",
             REF_PLANE='FRAME', VEC_TABLE='1', OUT_UNITS='AU-D', CSV_FORMAT='YES', TIME_TYPE='TDB')
    url = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q)
    import time as _time
    txt = ''
    for _k in range(8):
        try:
            txt = urllib.request.urlopen(url, timeout=120).read().decode()
            if '$$SOE' in txt:
                break
        except Exception:
            pass
        _time.sleep(5 + 10 * _k)
    s = txt.index('$$SOE') + 5
    e = txt.index('$$EOE')
    rows = []
    for line in txt[s:e].strip().splitlines():
        p = [x.strip() for x in line.split(',')]
        rows.append([float(p[0]), float(p[2]), float(p[3]), float(p[4])])
    a = np.array(rows)
    np.save(fn, a)
    return a[:, 0], a[:, 1:4]


def radec_to_vec(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.array([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)])


def tangent_basis(ra, dec):
    """Unit vectors: n (LOS), e (east, +RA), u (north)."""
    n = radec_to_vec(ra, dec)
    e = np.array([-np.sin(np.radians(ra)), np.cos(np.radians(ra)), 0.0])
    u = np.cross(n, e)
    return n, e, u


def parallax_tp(obs_xyz, ra, dec):
    """Observer positions projected on the tangent plane at (ra,dec): (xi_east, eta_north) in au.
    Apparent offset of object at distance r is -(that)/r radians (relative)."""
    n, e, u = tangent_basis(ra, dec)
    return np.stack([obs_xyz @ e, obs_xyz @ u], axis=1)


def jacobian_pix(wcs, x, y, d=5.0):
    """d(pixel)/d(tangent plane radians, east,north) at pixel (x,y)."""
    from astropy.coordinates import SkyCoord
    import astropy.units as un
    pts = np.array([[x, y], [x + d, y], [x, y + d]])
    sky = wcs.pixel_to_world_values(pts[:, 0], pts[:, 1])
    ra0, de0 = sky[0][0], sky[1][0]
    M = []
    for k in (1, 2):
        dra = (sky[0][k] - ra0 + 180) % 360 - 180
        dxi = np.radians(dra) * np.cos(np.radians(de0))
        deta = np.radians(sky[1][k] - de0)
        M.append([dxi, deta])
    # columns: response of (xi,eta) to dx, dy
    A = np.array(M).T / d  # 2x2: [xi;eta] = A [dx;dy]
    return np.linalg.inv(A), (ra0, de0)


def path_basis(times, obs_xyz_at_times, wcs, x, y, t0):
    """For tile centre (x,y): returns
       Q (ntime,2) px per unit gamma(1/au): curvature part of parallax (linear part removed, about t0)
       Pdot (2,) px/day per unit gamma: linear parallax rate (to centre the bound-velocity disk)
    Path model: p(t) = p0 + v*(t-t0) + gamma*Q(t), with v = alpha_dot_px + gamma*Pdot."""
    Jinv, (ra, dec) = jacobian_pix(wcs, x, y)
    E = parallax_tp(obs_xyz_at_times, ra, dec)  # au
    P = -(E @ Jinv.T)  # px per unit gamma  (rad*... since offset rad = -E/r) -> Jinv maps rad->px
    dt = times - t0
    # least squares line fit of P vs t
    Afit = np.vstack([np.ones_like(dt), dt]).T
    coef, *_ = np.linalg.lstsq(Afit, P, rcond=None)
    Q = P - Afit @ coef
    Pdot = coef[1]
    return Q, Pdot, Jinv


def trial_grid(Q, Pdot, Jinv, rmin=25., rmax=90., dv=0.04, maxQerr=0.4, vbound_frac=1.0, east=None):
    """List of trials (gamma, vx, vy) in px/day; v = total linear apparent motion.
    Gamma nodes are spaced so the curvature error is <= maxQerr px. Each node gets every lattice velocity
    that a bound orbit can have for ANY gamma in the node's interval (union of bound-velocity disks swept
    along gamma*Pdot), so the velocity coverage has no holes between nodes."""
    qmax = np.max(np.linalg.norm(Q, axis=1))
    gmin, gmax = 1.0 / rmax, 1.0 / rmin
    step = 2 * maxQerr / qmax
    n = max(1, int(np.ceil((gmax - gmin) / step)))
    edges = np.linspace(gmin, gmax, n + 1)
    gam = 0.5 * (edges[:-1] + edges[1:])
    pxscale = np.sqrt(abs(np.linalg.det(Jinv)))  # px per rad

    def vb(g):
        return np.sqrt(2 * GM * g) * g * pxscale * vbound_frac  # px/day (escape speed at r=1/g)

    trials = []
    pn = np.linalg.norm(Pdot)
    for k, g in enumerate(gam):
        g0, g1 = edges[k], edges[k + 1]
        nsub = int(np.ceil((g1 - g0) * pn / (0.25 * vb(g0)))) + 2
        gs = np.linspace(g0, g1, nsub)
        cs = gs[:, None] * Pdot[None, :]
        rs = vb(gs)
        lo = (cs - rs[:, None]).min(0); hi = (cs + rs[:, None]).max(0)
        ix = np.arange(np.floor(lo[0] / dv), np.ceil(hi[0] / dv) + 1) * dv
        iy = np.arange(np.floor(lo[1] / dv), np.ceil(hi[1] / dv) + 1) * dv
        vx, vy = np.meshgrid(ix, iy)
        m = np.zeros(vx.shape, bool)
        for c, r in zip(cs, rs):
            mm = (vx - c[0]) ** 2 + (vy - c[1]) ** 2 <= r * r
            if east is not None:  # prograde only: own motion has a positive ecliptic-east component
                mm &= ((vx - c[0]) * east[0] + (vy - c[1]) * east[1]) >= -0.15 * r
            m |= mm
        for a_, b_ in zip(vx[m], vy[m]):
            trials.append((g, a_, b_))
    return np.array(trials), gam


def ecl_east_pix(wcs, x, y):
    """Unit vector in pixel coords pointing toward increasing ecliptic longitude at pixel (x,y)."""
    from astropy.coordinates import SkyCoord, BarycentricMeanEcliptic
    import astropy.units as u
    ra, dec = wcs.pixel_to_world_values(x, y)
    e = SkyCoord(float(ra) * u.deg, float(dec) * u.deg).transform_to(BarycentricMeanEcliptic())
    e2 = SkyCoord((e.lon.deg + 0.02) * u.deg, e.lat, frame=BarycentricMeanEcliptic()).icrs
    x2, y2 = wcs.world_to_pixel_values(e2.ra.deg, e2.dec.deg)
    v = np.array([float(x2) - x, float(y2) - y])
    return v / np.linalg.norm(v)
