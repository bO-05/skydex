from giants import *
import json, sys


def initial(name, n=32):
    o = json.load(open("sb/" + name + ".json"))["orbit"]
    c = o["covariance"]
    t = float(c["epoch"])
    assert c["labels"][:6] == ["e", "q", "tp", "node", "peri", "i"]
    V = np.array(c["data"], float)[:6, :6]
    mean = np.array([float(x["value"]) for x in c["elements"][:6]])
    L = np.linalg.cholesky(V)
    rng = np.random.default_rng(1729)
    e, q, tp, N, w, i = (
        mean + np.vstack([np.zeros(6), rng.normal(size=(n, 6))]) @ L.T
    ).T
    a = q / (1 - e)
    M = np.degrees(np.sqrt(G / a**3) * (t - tp)) % 360
    s = base(t)
    add(s, pd.DataFrame(dict(a=a, e=e, M=M, N=N, w=w, i=i)))
    return s, t
