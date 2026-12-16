from clones import *
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline, CubicSpline
from astropy.time import Time
from astropy.utils import iers
from pathlib import Path
from datetime import datetime, timedelta

iers.conf.auto_download = False
au = 149597870.7
cf = 86400**2 / au**3
light = 173.144632674
sec = 206264.806247
mu = (
    np.array(
        [
            132712440041.94,
            22031.87,
            324858.59,
            398600.4355,
            42828.3758,
            126712764.1,
            37940584.84,
            5794556.4,
            6836527.1,
            4902.8001,
            975.5,
        ]
    )
    * cf
)
gm = np.array([126686531.9, 5959.91547, 3202.7121, 9887.83275, 7179.2834]) * cf
al, de = np.radians([268.057, 64.495])
pole = erfa.s2c(al, de)
J2 = 0.01469657
J4 = -0.00058661
R = 71492 / au


def read(f):
    rows = open(f).read().split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
    return np.array(
        [[float(k) for k in [r.split(",")[0]] + r.split(",")[2:-1]] for r in rows]
    )


z = np.array(
    [read("jov/" + x + ".txt") for x in ["599", "501", "502", "503", "504"]]
).transpose(1, 0, 2)
tm = z[:, 0, 0]
b = CubicHermiteSpline(tm, z[:, :, 1:4] @ rot, z[:, :, 4:7] @ rot)
s, epoch = initial("2004TZ387", 0)


def state(p):
    return np.r_[p.xyz, p.vxyz]


init = (state(s.particles[9]) - state(s.particles[0])).reshape(2, 3) @ rot + np.array(
    eph[0, 10].compute_and_differentiate(epoch)
) / au
init = init.flatten()


def planets(t):
    earth = eph[0, 3].compute(t)
    return np.stack(
        [
            (eph[0, i].compute(t) if i != 3 else earth + eph[3, 399].compute(t)).T / au
            for i in [10, 1, 2, 3, 4, 5, 6, 7, 8]
        ]
        + [(earth + eph[3, 301].compute(t)).T / au, eph[0, 9].compute(t).T / au],
        axis=1,
    )


tt = np.arange(2453100.0, 2463701.0, 0.5)
P = CubicSpline(tt, planets(tt))
steps = np.array([1e-7] * 3 + [1e-10] * 3)


def integrate(x, t, model="full", jac=True, tol=3e-12, half=34):
    t = np.array(t)
    d = t - epoch
    Z = (
        np.vstack([x, x + np.diag(steps), x - np.diag(steps)])
        if jac
        else np.atleast_2d(x)
    )
    result = np.empty((len(t), len(Z), 6))

    def rhs(dt, y):
        X = y.reshape(-1, 6)
        r = X[:, :3]
        v = X[:, 3:]
        jd = epoch + dt
        pl = P(jd)
        delta = pl[None, :, :] - r[:, None, :]
        g = mu
        if active and model != "point":
            centers = pl[5] + b(jd)
            delta = np.concatenate(
                (delta[:, :5, :], centers[None, :, :] - r[:, None, :], delta[:, 6:, :]),
                axis=1,
            )
            g = mogm
        a = np.einsum(
            "ijk,ij->ik", delta, g / np.einsum("ijk,ijk->ij", delta, delta) ** 1.5
        )
        if active and model == "full":
            D = -delta[:, 5, :]
            rho = np.linalg.norm(D, axis=1)[:, None]
            u = D / rho
            h = (u @ pole)[:, None]
            a += (
                gm[0]
                / rho**2
                * (
                    1.5 * J2 * (R / rho) ** 2 * ((5 * h * h - 1) * u - 2 * h * pole)
                    + 0.625
                    * J4
                    * (R / rho) ** 4
                    * ((63 * h**4 - 42 * h * h + 3) * u - (28 * h**3 - 12 * h) * pole)
                )
            )
        u = -delta[:, 0, :]
        V = v - P(jd, 1)[0]
        rho = np.linalg.norm(u, axis=1)[:, None]
        a += (
            mu[0]
            / (light**2 * rho**3)
            * (
                (4 * mu[0] / rho - (V * V).sum(1)[:, None]) * u
                + 4 * (u * V).sum(1)[:, None] * V
            )
        )
        return np.column_stack([v, a]).ravel()

    mogm = np.r_[mu[:5], gm, mu[6:]]
    center = tm[0] + 35 - epoch
    for direction in [1, -1]:
        if not np.any(d * direction >= 0):
            continue
        end = direction * np.max(direction * d) + direction
        bd = [0] + [i for i in [center - half, center + half] if 0 < i < end] + [end]
        start = Z.ravel()
        for lo, hi in zip(bd, bd[1:]):
            active = abs((lo + hi) / 2 - center) < half
            ss = solve_ivp(
                rhs,
                [lo, hi],
                start,
                method="DOP853",
                rtol=tol,
                atol=tol * 1.0e-3,
                max_step=0.15 if active else 16,
                dense_output=True,
            )
            assert ss.success
            start = ss.y[:, -1]
            mask = (d * direction >= lo * direction) & (d * direction <= hi * direction)
            if mask.any():
                result[mask] = ss.sol(d[mask]).T.reshape(-1, len(Z), 6)
        # done
    return result


def sites():
    return {
        l[:3]: [float(l[4:13]), float(l[13:21]), float(l[21:30])]
        for l in open("sites.txt")
    }


def read_obs():
    rows = []
    for tag, f in [
        ("pre", "pre2015.mpc"),
        ("feb", "tracksF51.txt"),
        ("jun", "tracks309.txt"),
    ]:
        for line in Path(f).read_text().splitlines():
            dt = datetime(int(line[15:19]), int(line[20:22]), 1) + timedelta(
                days=float(line[23:32]) - 1
            )
            ra = 15 * sum(float(k) / 60**i for i, k in enumerate(line[32:44].split()))
            dec = (-1 if line[44] == "-" else 1) * sum(
                float(k) / 60**i for i, k in enumerate(line[45:56].split())
            )
            rows.append((tag, line[-3:], dt, ra, dec))
    return pd.DataFrame(rows, columns="tag site dt ra dec".split())


def station(t, code):
    lon, c, h = np.array([sites()[k] for k in code]).T
    theta = np.radians(lon)
    fixed = np.stack([c * np.cos(theta), c * np.sin(theta), h], axis=1) * 6378.137 / au
    mat = erfa.c2t06a(t.tt.jd1, t.tt.jd2, t.ut1.jd1, t.ut1.jd2, 0.0, 0.0)
    return (
        eph[0, 3].compute(t.tdb.jd) + eph[3, 399].compute(t.tdb.jd)
    ).T / au + np.einsum("nji,nj->ni", mat, fixed)


obs = read_obs()
T = Time(obs.dt.to_list(), scale="utc")
O = station(T, obs.site)
uv = erfa.s2c(np.radians(obs.ra.values), np.radians(obs.dec.values))
east = erfa.s2c(np.radians(obs.ra.values + 90), np.zeros(len(obs)))
nort = np.cross(uv, east)


def resid(x, model="full", jac=True, **kwargs):
    t = T.tdb.jd
    # Taylor evaluate from reception time at retarded epoch with solar acceleration
    states = integrate(x, t, model, jac, **kwargs)
    r = states[:, :, :3]
    v = states[:, :, 3:]
    sun = P(t)[:, 0, None, :] - r
    acc = mu[0] * sun / np.linalg.norm(sun, axis=2)[:, :, None] ** 3
    D = r - O[:, None, :]
    for _ in range(4):
        tau = np.linalg.norm(D, axis=2)[:, :, None] / light
        D = r - O[:, None, :] - v * tau + 0.5 * acc * tau**2
    D /= np.linalg.norm(D, axis=2)[:, :, None]
    err = (
        np.einsum("ijk,ilk->ilj", D, np.stack([east, nort], axis=1)).reshape(
            -1, r.shape[1]
        )
        * sec
    )
    return err[:, 0], (err[:, 1:7] - err[:, 7:13]) * 0.5 if jac else None


if __name__ == "__main__":
    for model in ["full", "point", "moons"]:
        y, A = resid(init, model)
        np.savez(model, y=y, A=A)
        print(
            model,
            "RMS",
            np.sqrt(np.mean(y[:102] ** 2)),
            y[-22::2].mean(),
            y[-21::2].mean(),
            flush=True,
        )
        print(np.round(y[-22:].reshape(-1, 2)[[0, -1]], 3), flush=True)
