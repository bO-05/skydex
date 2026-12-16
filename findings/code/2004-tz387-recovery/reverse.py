import force as F
from fit import noise
from force import *
from scipy.linalg import block_diag
from scipy.optimize import least_squares


def change(x):
    vec0 = np.load("rob_pre_feb_jun.npz")["x"]
    return (x - vec0) / steps


def add_april():
    a = pd.read_csv("april.csv").set_index("expnum").loc[636035]
    b = pd.read_csv("fields.csv").set_index("expnum").loc[636035]
    obs.loc[len(obs)] = [
        "apr",
        "W84",
        pd.Timestamp(a.date).tz_localize(None),
        b.xra + a.east / (np.cos(np.radians(b.xde)) * 3600),
        b.xde + a.north / 3600,
    ]
    F.T = Time(obs.dt.to_list(), scale="utc")
    F.O = station(F.T, obs.site)
    F.uv = erfa.s2c(np.radians(obs.ra.values), np.radians(obs.dec.values))
    F.east = erfa.s2c(np.radians(obs.ra.values + 90), np.zeros(len(obs)))
    F.nort = np.cross(F.uv, F.east)


def go():
    add_april()
    x0 = np.load("rob_pre_feb_jun.npz")["x"]
    err, A = resid(x0)
    C = noise()
    C[92:94, 92:94] += np.eye(2) * 1.0e6
    # Treat the June observations, which cross UTC midnight, as one sequence
    ix = np.flatnonzero(obs.tag == "jun")
    C[
        np.ix_(np.ravel(np.c_[2 * ix, 2 * ix + 1]), np.ravel(np.c_[2 * ix, 2 * ix + 1]))
    ] = np.kron(np.eye(len(ix)) * 0.22**2 + 0.17**2, np.eye(2))
    rows = []
    for sigma in [0.16, 0.30, 0.50]:
        C[-2:, -2:] = np.eye(2) * sigma**2
        for tag in ["pre", "pre+apr", "pre+feb+jun", "pre+feb+jun+apr"]:
            keep = np.repeat(obs.tag.isin(tag.split("+")), 2)
            W = np.linalg.inv(np.linalg.cholesky(C[np.ix_(keep, keep)]))
            H = W @ A[keep]
            B = np.linalg.pinv(H)
            dx = -B @ W @ err[keep]
            x = x0 + steps * dx
            res = err + A @ dx
            if sigma == 0.30:
                actual, _ = resid(x, jac=False)
                print("max linear error", np.max(abs(actual - res)), flush=True)
                res = actual
            out = [tag, sigma]
            for group in ["feb", "jun", "apr"]:
                sel = obs.tag == group
                v = np.mean(res.reshape(-1, 2)[sel], axis=0)
                out.extend([*v, np.linalg.norm(v)])
            rows.append(out)
            if sigma == 0.30:
                print(tag, np.round(out[4::3], 3), flush=True)
    pd.DataFrame(
        rows,
        columns=["included", "april_sigma"]
        + [
            x + "_" + k
            for x in ["feb", "jun", "apr"]
            for k in ["east", "north", "norm"]
        ],
    ).to_csv("reverse.csv", index=False)


if __name__ == "__main__":
    go()
