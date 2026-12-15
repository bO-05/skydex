#!/usr/bin/env python3
"""Recount the TIC 301323082 host correction from attached ledgers.

Asserts: every sector PSF centre is closer to neighbour TIC 301323090
(-1.5, -7.7 arcsec) than to the target, forced-neighbour SSE beats
forced-target in every sector, and the neighbour QLP aperture eclipse
is >5x deeper than the target aperture in every shared sector.
Run from this directory. Exit 0 = correction recounts.
"""
import csv, math, sys

rows = list(csv.DictReader(open("host_all_sectors_psf.csv")))
assert len(rows) == 8, len(rows)
for r in rows:
    x, y = float(r["x_arcsec"]), float(r["y_arcsec"])
    d_t = math.hypot(x, y)
    d_n = math.hypot(x + 1.5, y + 7.7)
    assert d_n < d_t, (r["sector"], d_n, d_t)
    assert float(r["sse_ratio_target_over_neighbour"]) > 1.0, r["sector"]
    print(f"S{r['sector']}: centre ({x:.2f},{y:.2f}) dist neighbour {d_n:.2f}\" "
          f"vs target {d_t:.2f}\", SSE ratio {float(r['sse_ratio_target_over_neighbour']):.1f}x")

q = list(csv.DictReader(open("host_qlp_depths.csv")))
depth = {(r["tic"], r["sector"]): float(r["depth_ppm"]) for r in q if r["depth_ppm"]}
shared = sorted({s for t, s in depth if t == "301323082"} &
                {s for t, s in depth if t == "301323090"}, key=int)
assert len(shared) == 7, shared
for s in shared:
    ratio = depth[("301323090", s)] / depth[("301323082", s)]
    assert ratio > 5.0, (s, ratio)
    print(f"S{s}: neighbour depth {depth[('301323090', s)]:,.0f} ppm vs "
          f"target {depth[('301323082', s)]:,.0f} ppm ({ratio:.1f}x)")

print("RECOUNT OK: host is TIC 301323090 in 8/8 sectors; batch 4 -> 3")
sys.exit(0)
