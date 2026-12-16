"""Optional replay of the earlier NumPy random streams. Run in an empty directory."""
import csv
import os
from pathlib import Path
import runpy
from math import tau

for key in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np

refit = runpy.run_path(str(Path(__file__).with_name("verify.py")))
model = refit["Fit"](refit["ztf"]("target.csv"))
seed, = refit["read"]("seed.csv")
center = 1440/round(1440/float(seed["f1"]), 4)
# Sort the nights as in the original unique-MJD index. Collapse the two
# whitened projections by night once per frequency before applying signs.
nights, index = np.unique(model.blocks, return_inverse=True)
basis = []
for j in range(-400, 401):
    _, _, wc, ws, cc, cs, ss, _ = model.design(center + j*.000025)
    blocks = np.array([np.bincount(index, np.multiply(v, model.y)) for v in (wc, ws)])
    basis.extend(np.linalg.solve(np.linalg.cholesky([[cc, cs], [cs, ss]]), blocks))
basis = np.array(basis)
rng = np.random.default_rng(20261214)
with open("night_scores.csv", "x", newline="") as stream:
    out = csv.writer(stream, lineterminator="\n")
    out.writerow(["fixed", "maximum"])
    for _ in range(20):
        signs = rng.choice([-1., 1.], (len(nights), 250))
        p = basis @ signs
        scores = p[::2]**2 + p[1::2]**2
        for fixed, maximum in zip(scores[400], scores.max(axis=0)):
            out.writerow([f"{fixed:.7f}", f"{maximum:.7f}"])

# Both injection sets used the same phases.
with open("phases.csv", "x", newline="") as stream:
    stream.write("radians\n")
    for angle in np.random.default_rng(20261215).uniform(0, tau, 200):
        stream.write(f"{angle:.16g}\n")
