from force import *
import ctypes
from numpy.ctypeslib import ndpointer

ff = ctypes.CDLL("./libpropagate.so").move_all
arr = ndpointer(dtype="float64", flags="C_CONTIGUOUS")
ff.restype = None
ff.argtypes = [
    arr,
    ctypes.c_int,
    arr,
    arr,
    ctypes.c_int,
    arr,
    ndpointer(dtype="int32"),
    ctypes.c_int,
    arr,
]
Q = np.load("all.npz")
ep = 2461200.5
ix = np.where((Q["ep"] == b"K2669") & (Q["a"] > 0) & (Q["e"] < 1))[0]
r = pd.read_csv("fields.csv").set_index("expnum").loc[636035]
targets = [(r.jd, r.xra, r.xde, "W84")]
for k in ["jun", "feb"]:
    g = obs[obs.tag == k]
    targets.append(
        (T.tdb.jd[g.index].mean(), g.ra.mean(), g.dec.mean(), g.site.iloc[0])
    )
ts, a, b, sites_u = zip(*targets)
fields = np.ascontiguousarray(
    np.c_[
        station(Time(ts, format="jd", scale="tdb"), sites_u),
        erfa.s2c(np.radians(a), np.radians(b)),
    ]
)


def start(ii):
    m, w, O, i = [np.radians(Q[k][ii]) for k in ["M", "w", "N", "i"]]
    e, a = [Q[k][ii] for k in ["e", "a"]]
    C = np.cos
    S = np.sin
    E = m + np.sign(S(m)) * 0.85 * e
    for _ in range(12):
        E += (m - E + e * S(E)) / (1 - e * C(E))
    p = (
        np.stack(
            (
                C(w) * C(O) - S(w) * S(O) * C(i),
                C(w) * S(O) + S(w) * C(O) * C(i),
                S(w) * S(i),
            ),
            1,
        )
        @ rot
    )
    u = (
        np.stack(
            (
                -S(w) * C(O) - C(w) * S(O) * C(i),
                -S(w) * S(O) + C(w) * C(O) * C(i),
                C(w) * S(i),
            ),
            1,
        )
        @ rot
    )
    X = (
        (a * (C(E) - e))[:, None] * p
        + (a * np.sqrt(1 - e * e) * S(E))[:, None] * u
        + P(ep)[0]
    )
    V = (-S(E)[:, None] * p + (np.sqrt(1 - e * e) * C(E))[:, None] * u) * (
        np.sqrt(mu[0] / a) / (1 - e * C(E))
    )[:, None] + P(ep, 1)[0]
    return np.ascontiguousarray(np.c_[X, V])


def seek(ii, h):
    t = ep
    ends = []
    parts = []
    for jd in ts:
        g = np.linspace(t, jd, int(np.ceil(abs(t - jd) / h)) + 1)
        tm = np.stack([g[:-1], (g[1:] + g[:-1]) / 2, g[1:]], 1)
        b = P(tm)[:, :, :9, :].copy()
        b[:, :, 3, :] = (b[:, :, 3, :] * mu[3] + P(tm)[:, :, 9, :] * mu[9]) / (
            mu[3] + mu[9]
        )
        parts.append(np.c_[np.diff(g), b.reshape(len(tm), -1)])
        ends.append(sum(len(x) for x in parts))
        t = jd
    path = np.vstack(parts)
    m = mu[:9].copy()
    m[3] += mu[9]
    result = []
    for part in np.array_split(ii, max(1, len(ii) // 100000)):
        q = start(part)
        sep = np.zeros((len(q), len(ts)))
        ff(
            q,
            len(q),
            m,
            path,
            len(path),
            fields,
            np.array(ends, np.int32),
            len(ts),
            sep,
        )
        result.append(sep)
        print(len(part), h, sep.min(0).round(1), flush=True)
    return np.vstack(result)


def screen(coarse=9):
    print(len(ix), flush=True)

    s = seek(ix, coarse)
    ok = (np.min(s, axis=1) < 3600) | ((Q["a"][ix] * (1 - Q["e"][ix])) < 1.35)
    j = ix[ok]
    t = seek(j, 3.0)
    hit = t.min(1) < 180
    j = j[hit]
    t = seek(j, 0.75)
    d = pd.DataFrame(t, columns=["apr", "jun", "feb"])
    d["name"] = np.char.strip(Q["name"][j].astype("U"))
    d["arc"] = np.char.strip(Q["arc"][j].astype("U"))
    d["a"] = Q["a"][j]
    d.to_csv("catalog-fine.csv" if coarse == 9 else "catalog.csv", index=False)
    for k in ["apr", "jun", "feb"]:
        print(k, d.nsmallest(3, k)[[k, "name", "arc", "a"]].round(3), flush=True)


if __name__ == "__main__":
    screen(18)
    screen(9)
