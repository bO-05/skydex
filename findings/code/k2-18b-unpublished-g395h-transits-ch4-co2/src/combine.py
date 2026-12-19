"""Combine per-visit spectra (one tool) into a weighted mean, per detector.

Each visit-detector spectrum is offset to the common median depth (offset only; visits differ in
white depth through activity/LD), then channels are inverse-variance averaged. The per-channel
chi2 of visit-to-visit consistency is reported.

Usage: python src/combine.py <name> <tool> <visit tags...>   e.g. combine.py new eureka o005 o006
Writes spectra/combined_<name>_<tool>.csv (det column: 1 = NRS1, 2 = NRS2).
"""
import sys
import numpy as np


def load(tag, det, tool):
    return np.genfromtxt(f"spectra/{tag}_{det}_{tool}.csv", delimiter=",", names=True)


def combine(tags, tool):
    rows = []
    for k, det in enumerate(["nrs1", "nrs2"], 1):
        S = [load(t, det, tool) for t in tags]
        wlo = S[0]["wave_lo"]
        D = np.array([s["depth_ppm"] for s in S]); E = np.array([s["err_ppm"] for s in S])
        ref = np.median([np.median(d) for d in D])
        D = D - (np.median(D, axis=1, keepdims=True) - ref)
        w = 1 / E ** 2
        m = np.sum(w * D, 0) / w.sum(0); e = 1 / np.sqrt(w.sum(0))
        chi2 = np.sum(((D - m) / E) ** 2, 0) / max(len(tags) - 1, 1)
        for i in range(len(wlo)):
            rows.append([wlo[i], S[0]["wave_hi"][i], m[i], e[i], 1.0, chi2[i], k])
    return np.array(rows)


if __name__ == "__main__":
    name, tool, tags = sys.argv[1], sys.argv[2], sys.argv[3:]
    r = combine(tags, tool)
    out = f"spectra/combined_{name}_{tool}.csv"
    np.savetxt(out, r, delimiter=",", fmt="%.6g", header="wave_lo,wave_hi,depth_ppm,err_ppm,beta,visit_chi2,det", comments="")
    print(out, "channels", len(r), "median err", round(float(np.median(r[:, 3])), 1),
          "median visit chi2/dof", round(float(np.median(r[:, 5])), 2))
