"""Free-chemistry nested-sampling retrieval (FROZEN.md test statistic 2).

Parameters: log VMR of the species in use (U[-12,-1]), T (U[150,600] K), log P_cloud (U[-6,2] bar),
radius scale f_R (U[0.8,1.2] x 2.61 R_E at 0.1 bar), NRS2-minus-NRS1 offset (U[-300,300] ppm).
The likelihood is Gaussian in the channel errors. ΔlnZ for species X = lnZ(full) - lnZ(full minus X).

Usage: python src/retrieve.py <combined.csv> <out.json> [--drop CO2] [--nlive 300] [--ncpu 8]
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))

import dynesty
from multiprocessing import Pool

ARGS = None; DATA = None; MODEL = None; SPECIES = None


def init_worker(species, spec_path):
    global MODEL, SPECIES, DATA
    import io, contextlib
    from forward import Model
    SPECIES = species
    DATA = np.genfromtxt(spec_path, delimiter=",", names=True)
    with contextlib.redirect_stdout(io.StringIO()):
        MODEL = Model(species=species, npress=60)


def ptform(u):
    x = np.empty_like(u)
    n = len(SPECIES)
    x[:n] = -12 + 11 * u[:n]
    x[n] = 150 + 450 * u[n]
    x[n + 1] = -6 + 8 * u[n + 1]
    x[n + 2] = 0.8 + 0.4 * u[n + 2]
    x[n + 3] = -300 + 600 * u[n + 3]
    return x


def model_depth(x):
    from forward import K218
    n = len(SPECIES)
    if np.sum(10 ** x[:n]) > 0.99:
        return None
    wl, d = MODEL.spectrum({s: x[i] for i, s in enumerate(SPECIES)}, T=x[n], logpc=x[n + 1],
                           rp_ref=x[n + 2] * K218["Rp"])
    b = MODEL.bin(wl, d, DATA["wave_lo"], DATA["wave_hi"])
    b = b + np.where(DATA["det"] == 2, x[n + 3], 0.0)
    return b


def loglike(x):
    b = model_depth(x)
    if b is None or not np.all(np.isfinite(b)):
        return -1e300
    r = (DATA["depth_ppm"] - b) / DATA["err_ppm"]
    return -0.5 * np.sum(r ** 2) - np.sum(np.log(np.sqrt(2 * np.pi) * DATA["err_ppm"]))


def main():
    global ARGS, DATA, SPECIES
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--drop", nargs="*", default=[])
    ap.add_argument("--nlive", type=int, default=300); ap.add_argument("--ncpu", type=int, default=8)
    ARGS = ap.parse_args()
    from forward import SPECIES as ALL
    SPECIES = [s for s in ALL if s not in ARGS.drop]
    DATA = np.genfromtxt(ARGS.spec, delimiter=",", names=True)
    ndim = len(SPECIES) + 4
    t = time.time()
    with Pool(ARGS.ncpu, initializer=init_worker, initargs=(SPECIES, ARGS.spec)) as pool:
        s = dynesty.NestedSampler(loglike, ptform, ndim, nlive=ARGS.nlive, pool=pool,
                                  queue_size=ARGS.ncpu, sample="rwalk", bound="multi")
        s.run_nested(dlogz=0.5, print_progress=False)
    r = s.results
    w = np.exp(r.logwt - r.logz[-1]); w /= w.sum()
    names = [f"log_{x}" for x in SPECIES] + ["T", "logPc", "fR", "offset2"]
    post = {}
    for i, nme in enumerate(names):
        o = np.argsort(r.samples[:, i]); c = np.cumsum(w[o])
        q = [float(r.samples[o, i][np.searchsorted(c, p)]) for p in (0.025, 0.16, 0.5, 0.84, 0.975)]
        post[nme] = q
    best = r.samples[np.argmax(r.logl)]
    res = dict(spec=ARGS.spec, dropped=ARGS.drop, species=SPECIES, logz=float(r.logz[-1]),
               logzerr=float(r.logzerr[-1]), maxlogl=float(np.max(r.logl)), ncall=int(np.sum(r.ncall)),
               minutes=round((time.time() - t) / 60, 1), posterior_q2_16_50_84_97=post,
               best=dict(zip(names, map(float, best))))
    json.dump(res, open(ARGS.out, "w"), indent=1)
    print(json.dumps({k: res[k] for k in ["dropped", "logz", "logzerr", "maxlogl", "minutes"]}))
    for nme in names:
        print(f"  {nme:10s} median {post[nme][2]:8.2f}  68% [{post[nme][1]:.2f}, {post[nme][3]:.2f}]  95% [{post[nme][0]:.2f}, {post[nme][4]:.2f}]")


if __name__ == "__main__":
    main()
