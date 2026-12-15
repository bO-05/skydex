"""Apply the frozen match rule (1-3) to a peaks table and run the shuffled-pair null.

Usage: uv run python -I scripts/08_match.py <peaks csv> <out prefix> [n_shuffles]
Writes <prefix>_screen.csv (one row per passing source, best pair), <prefix>_tierB.csv,
and prints the shuffled-pair pass rate.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import pnlib  # noqa: E402

src, prefix = sys.argv[1], sys.argv[2]
nshuf = int(sys.argv[3]) if len(sys.argv) > 3 else 10
pk = pd.read_csv(src, dtype={"source_id": "int64"})


def peaks_of(row):
    out = []
    for i in (1, 2, 3):
        f = row.get(f"f{i}")
        if f is not None and np.isfinite(f):
            out.append((float(f), float(row[f"p{i}"]), float(row[f"fap{i}"])))
    return out


series = {}
for r in pk.to_dict("records"):
    series.setdefault(r["source_id"], {})[r["series"]] = peaks_of(r)

both = [s for s, d in series.items() if d.get("gaia_g") and (d.get("ztf_g") or d.get("ztf_r"))]
gaia_only = [s for s, d in series.items() if d.get("gaia_g") and not (d.get("ztf_g") or d.get("ztf_r"))]
print("sources with usable Gaia G:", sum(1 for d in series.values() if d.get("gaia_g")))
print("sources with usable Gaia G and ZTF:", len(both), "| Gaia only:", len(gaia_only))


def hits_for(gp, zdict):
    hits = []
    for band in ("ztf_g", "ztf_r"):
        for h in pnlib.match_peaks(gp, zdict.get(band) or []):
            h["band"] = band
            hits.append(h)
    return hits


rows = []
for s in both:
    hits = hits_for(series[s]["gaia_g"], series[s])
    if hits:
        best = min(hits, key=lambda h: h["fap_gaia"] * h["fap_ztf"])
        best.update(source_id=s, n_hits=len(hits), bands=",".join(sorted({h["band"] for h in hits})))
        rows.append(best)
scr = pd.DataFrame(rows)
scr.to_csv(prefix + "_screen.csv", index=False)
print("Tier A screen (rules 1-3) passes:", len(scr), "of", len(both))

rng = np.random.default_rng(20261214)
null_counts = []
for k in range(nshuf):
    perm = rng.permutation(len(both))
    while np.any(perm == np.arange(len(both))):
        perm = rng.permutation(len(both))
    n = 0
    for i, s in enumerate(both):
        if hits_for(series[s]["gaia_g"], series[both[perm[i]]]):
            n += 1
    null_counts.append(n)
print("shuffled-pair null passes per shuffle:", null_counts, "mean", np.mean(null_counts))

tb = []
for s in gaia_only:
    f, p, a = series[s]["gaia_g"][0]
    if a < 1e-6:
        tb.append(dict(source_id=s, f_gaia=f, pow_gaia=p, fap_gaia=a))
pd.DataFrame(tb).to_csv(prefix + "_tierB.csv", index=False)
print("Tier B (Gaia only, FAP<1e-6):", len(tb), "of", len(gaia_only))
