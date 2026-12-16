from force import *
from scipy.linalg import solve_triangular


def noise(white=0.22, common=0.17, kind="survey"):
    tag = obs.tag.to_numpy()
    sites = obs.site.to_numpy()
    pre = tag == "pre"
    same = (obs.dt.dt.date.to_numpy()[:, None] == obs.dt.dt.date.to_numpy()) & (
        sites[:, None] == sites
    )
    # include a night-specific common term
    sig = np.where(
        pre, np.where(sites == "691", 0.45, np.where(sites == "F51", 0.23, 0.45)), white
    )
    if kind == "equal":
        sig[:] = 0.4
    shared = np.where(pre, 0.2, common)
    C = np.diag(sig**2) + same * shared[:, None] * shared[None, :]
    return np.kron(C, np.eye(2))


def fit(Y, A, train, C):
    mask = np.repeat(np.isin(obs.tag, train), 2)
    L = np.linalg.cholesky(C[np.ix_(mask, mask)])
    W = solve_triangular(L, np.eye(len(L)), lower=True)
    B = W @ A[mask]
    v = W @ Y[mask]
    p = -np.linalg.pinv(B) @ v
    D = np.linalg.pinv(B)
    E = Y + A @ p
    return p, E, D @ D.T, np.sum((W @ E[mask]) ** 2)


def report(e):
    return [np.round(e.reshape(-1, 2)[obs.tag == k].mean(0), 3) for k in ["feb", "jun"]]
