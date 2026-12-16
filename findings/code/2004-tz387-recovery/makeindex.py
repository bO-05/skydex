import numpy as np, pandas as pd, os
from scipy.spatial import cKDTree


def catalog():
    if not os.path.exists("all.npz"):
        with open("mpcorb.dat", "rb") as f:
            rows = [
                l[:202].ljust(202)
                for l in f
                if len(l) > 190
                and l[20:21] in (b"I", b"J", b"K")
                and l[21:23].isdigit()
            ]
        buf = np.array(rows, dtype="S202").view("S1").reshape(-1, 202)

        def col(a, b):
            return buf[:, a:b].copy().view("S" + str(b - a)).reshape(-1)

        def num(a, b):
            c = col(a, b)
            try:
                return c.astype(float)
            except:
                return np.asarray(pd.to_numeric(pd.Series(c), errors="coerce"))

        np.savez(
            "all.npz",
            key=col(0, 7),
            ep=col(20, 25),
            H=num(8, 13),
            M=num(26, 35),
            w=num(37, 46),
            N=num(48, 57),
            i=num(59, 68),
            e=num(70, 79),
            a=num(92, 103),
            U=num(105, 106),
            n=num(117, 122),
            op=num(123, 126),
            arc=col(127, 136),
            name=col(166, 194),
        )
    with np.load("all.npz") as a:
        return pd.DataFrame(dict(a))


catalog()
