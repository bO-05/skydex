"""Empirical null distributions for the band indices (FROZEN.md 'Empirical null controls').

Visit-difference null: for a k-visit mean spectrum, the noise-equivalent signal-free spectrum is a
balanced difference of visits with weights +-1/k (e.g. (a-b)/2 for k=2; (a+b-c-d)/4 for k=4), after
the same per-visit offset alignment. Each molecule's band+continuum template is slid across every
position (0.02 um steps) that keeps all its windows on one detector, giving many null indices.
z_emp = observed index / std(null indices of that geometry and k).

Off-band null on the real spectrum is also computed (windows not overlapping CH4/CO2/CO bands or
the detector gap); it is contaminated by real H2O/CH4 structure and reported for completeness.

Usage: python src/nulls.py <tool> <k: 2|4> <visit tags...>  (uses spectra/<tag>_<det>_<tool>.csv)
Prints the null std per molecule and writes nulls/<tool>_k<k>.json
"""
import itertools, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from band_index import BANDS, index

DET = {1: (2.87, 3.71), 2: (3.82, 5.17)}
PROTECT = [(3.10, 3.55), (4.15, 4.45), (4.55, 4.85)]   # CH4, CO2, CO bands (off-band test only)


def load(tag, det, tool):
    s = np.genfromtxt(f"spectra/{tag}_{det}_{tool}.csv", delimiter=",", names=True)
    d = s["depth_ppm"] - np.median(s["depth_ppm"])
    return 0.5 * (s["wave_lo"] + s["wave_hi"]), d, s["err_ppm"]


def det_of(lo, hi):
    for k, (a, b) in DET.items():
        if lo >= a - 1e-6 and hi <= b + 1e-6:
            return k
    return None


def slid(band, conts):
    lo0 = min([band[0]] + [c[0] for c in conts]); hi0 = max([band[1]] + [c[1] for c in conts])
    for s in np.round(np.arange(-2.4, 2.4, 0.02), 2):
        dk = det_of(lo0 + s, hi0 + s)
        if dk is None:
            continue
        yield s, dk, (band[0] + s, band[1] + s), [(a + s, b + s) for a, b in conts]


def partitions(tags, k):
    if k == 2:
        for a, b in itertools.combinations(tags, 2):
            yield {a: 0.5, b: -0.5}
    elif k == 4:
        a = tags[0]
        for p in itertools.combinations(tags[1:], 1):
            plus = {a, *p}
            yield {t: (0.25 if t in plus else -0.25) for t in tags}
    else:
        raise ValueError(k)


def main():
    tool, k, tags = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
    out = {}
    for mol, (band, conts) in BANDS.items():
        vals = []
        for wts in partitions(tags, k):
            for s, dk, b, c in slid(band, conts):
                det = "nrs1" if dk == 1 else "nrs2"
                spec = None; var = None
                for t, w in wts.items():
                    wc, d, e = load(t, det, tool)
                    spec = w * d if spec is None else spec + w * d
                    var = (w * e) ** 2 if var is None else var + (w * e) ** 2
                v, _ = index(wc, spec, np.sqrt(var), b, c)
                if np.isfinite(v):
                    vals.append(v)
        vals = np.array(vals)
        out[mol] = dict(n=int(len(vals)), std=float(np.std(vals)), mad_std=float(1.4826 * np.median(np.abs(vals - np.median(vals)))),
                        p99=float(np.percentile(np.abs(vals), 99)), max=float(np.max(np.abs(vals))))
        print(f"{tool} k={k} {mol}: n={len(vals)} null std {out[mol]['std']:.1f} ppm (MAD-std {out[mol]['mad_std']:.1f}), |99%| {out[mol]['p99']:.1f}, max {out[mol]['max']:.1f}")
    os.makedirs("nulls", exist_ok=True)
    json.dump(out, open(f"nulls/{tool}_k{k}_{'-'.join(tags)}.json", "w"), indent=1)


if __name__ == "__main__":
    main()
