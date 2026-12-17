"""Recompute each period from the eclipse times and compare with the catalogue and with Gaia DR4.

Run from the repository root: python3 findings/code/gaia-dr4-tess-long-period-eclipsing-binaries/check.py
Needs only the Python standard library.
"""
import csv, math, os, statistics
from collections import defaultdict

here = os.path.dirname(os.path.abspath(__file__))
cat = list(csv.DictReader(open(os.path.join(here, 'catalog.csv'))))
times = defaultdict(list)
for r in csv.DictReader(open(os.path.join(here, 'eclipse_times.csv'))):
    times[(r['tic'], r['eclipse'])].append((float(r['time_btjd']), float(r['time_error_d'])))

def fit(pts, p0):
    """Weighted straight line t = T0 + n P, with n counted from the first eclipse."""
    t0 = min(t for t, _ in pts)
    n = [round((t - t0) / p0) for t, _ in pts]
    w = [1 / e ** 2 for _, e in pts]
    sw = sum(w); sx = sum(wi * ni for wi, ni in zip(w, n)); sy = sum(wi * t for wi, (t, _) in zip(w, pts))
    sxx = sum(wi * ni * ni for wi, ni in zip(w, n)); sxy = sum(wi * ni * t for wi, ni, (t, _) in zip(w, n, pts))
    d = sw * sxx - sx * sx
    return (sw * sxy - sx * sy) / d, math.sqrt(sw / d)

worst_p, z, dphase = 0, [], []
for s in cat:
    p, e = fit(times[(s['tic'], 'main')], float(s['period_d']))
    worst_p = max(worst_p, abs(p - float(s['period_d'])) / float(s['period_error_d']))
    z.append(abs(float(s['period_diff_sigma'])))
    if s['other_phase']:
        dphase.append(abs(float(s['other_phase']) - float(s['gaia_other_phase'])))

print(f"stars: {len(cat)}, eclipse times: {sum(len(v) for v in times.values())}")
print(f"largest difference from catalogue period: {worst_p:.2f} sigma")
print(f"TESS vs Gaia period (period_diff_sigma column, as in the note): {sum(x < 1 for x in z)} under 1 sigma, {sum(x < 2 for x in z)} under 2 sigma, largest {max(z):.1f} sigma")
print(f"second eclipse seen: {len(dphase)} stars; phase difference from Gaia median {statistics.median(dphase):.3f}, "
      f"{sum(x < 0.05 for x in dphase)} under 0.05, largest {max(dphase):.2f}")
