from force import *


def report():
    x = np.load("rob_pre_feb_jun.npz")["x"]
    d = pd.read_csv("fields.csv")
    t = Time(
        pd.to_datetime(d.dateobs_center, format="mixed", utc=True)
        .dt.tz_convert(None)
        .to_list(),
        scale="utc",
    )
    jd = t.tdb.jd
    o = station(t, ["W84"] * len(t))
    u = integrate(x, jd, jac=False)[:, 0]
    a = u[:, :3] - o
    r = a.copy()
    for _ in range(3):
        dt = np.linalg.norm(r, axis=1)[:, None] / light
        delta = P(jd) - u[:, None, :3]
        acc = np.einsum("ijk,ij->ik", delta, mu / np.linalg.norm(delta, axis=2) ** 3)
        r = a - dt * u[:, 3:] + 0.5 * dt**2 * acc
    ra, dec = np.degrees(erfa.c2s(r))
    ra %= 360
    dif = 3600 * np.hypot((ra - d.xra) * np.cos(np.radians(dec)), dec - d.xde)
    print("Predictions against frozen coordinates (arcsec)", dif.to_list())
    assert max(dif) < 0.01
    idx = d.expnum.to_list().index(636035)
    s = rebound.Simulation()
    s.G = mu[0]
    s.add(m=1.0)
    R, V = (
        u[idx].reshape(2, 3)
        - np.array(eph[0, 10].compute_and_differentiate(jd[idx])) / au
    ) @ rot.T
    s.add(x=R[0], y=R[1], z=R[2], vx=V[0], vy=V[1], vz=V[2])
    b = s.particles[1].orbit(primary=s.particles[0])
    out = dict(
        a=b.a,
        e=b.e,
        i=np.degrees(b.inc),
        node=np.degrees(b.Omega) % 360,
        peri=np.degrees(b.omega) % 360,
        M0=np.degrees(b.M) % 360,
        n=np.degrees(b.n),
        epoch=jd[idx],
    )
    import json

    print(out)
    t2 = np.array([Time("2027-09-21T00:00:00", scale="utc").tdb.jd])
    earth = (eph[0, 3].compute(t2) + eph[3, 399].compute(t2)).T / au
    grid = t2[0] + np.arange(-2, 3, dtype=float)
    path = CubicSpline(grid, integrate(x, grid, jac=False)[:, 0, :3])
    vec = path(t2) - earth
    for _ in range(4):
        vec = path(t2 - np.linalg.norm(vec, axis=1) / light) - earth
    aa, dd = np.degrees(erfa.c2s(vec))
    print(
        "2027 Sep 21 geocentric",
        aa % 360,
        dd,
        "arcsec from saved Horizons",
        3600 * np.hypot((aa % 360 - 2.41320) * np.cos(np.radians(dd)), dd + 4.82839),
    )
    Path("viewer.json").write_text(
        json.dumps(dict(el=out, obs_jd=T.tdb.jd[51:].tolist() + [jd[idx]]), indent=2)
        + "\n"
    )


if __name__ == "__main__":
    report()
