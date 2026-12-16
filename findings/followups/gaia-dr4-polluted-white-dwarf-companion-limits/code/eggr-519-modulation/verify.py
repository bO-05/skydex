"""Offline refit of EGGR 519. Python 3.9+ standard library only."""
import csv
import hashlib
import random
from collections import defaultdict
from math import atan2, cos, floor, hypot, isfinite, radians, sin, sqrt, tau
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
SOURCE = "303637562009656704"


def read(name):
    with (ROOT / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def coordinates(row):
    return [float(row[k]) for k in ("ra", "dec", "pmra", "pmdec")]


def separation(ref, other, years=0):
    a, d, ma, md = ref
    x, y, mx, my = other
    return hypot(3600*(x-a)*cos(radians(d)) + (mx-ma)*years/1000,
                 3600*(y-d) + (my-md)*years/1000)


def tess():
    raw = read("tess.csv")
    good = [(float(r["btjd"]), float(r["pdcsap"])) for r in raw
            if r["btjd"] and int(r["quality"]) == 0]
    t, y = zip(*good)
    dt = median(b-a for a, b in zip(t, t[1:]))
    width = int(0.25/dt) | 1
    pad = width//2
    padded = (y[0],)*pad + y + (y[-1],)*pad
    diff = [100*(v/median(padded[j:j+width])-1) for j, v in enumerate(y)]
    clip = 6*1.4826*median(map(abs, diff))
    missing = sum(not r["btjd"] for r in raw)
    print("TESS input, missing, flagged finite, kept, clipped, window, cadence (min), BTJD limits, span",
          len(raw), missing, len(raw)-missing-len(t), len(t),
          sum(abs(x) > clip for x in diff), width, dt*1440, t[0], t[-1], t[-1]-t[0])
    return [(x, max(-clip, min(clip, v)), 1., 0, floor(4*x)) for x, v in zip(t, diff)]


def ztf(name, ref=None, radius=None, band=None, by_exposure=None):
    raw = read(name)
    rows, seen = [], set()
    for r in raw:
        m, e = float(r["mag"]), float(r["magerr"])
        if int(r["catflags"]) or not isfinite(m+e) or e <= 0:
            continue
        assert r["expid"] not in seen
        seen.add(r["expid"])
        mjd = float(r["mjd"])
        year = floor((mjd-58150)/365.25)
        if band is not None and r["filtercode"] != band:
            continue
        if radius is not None:
            pos = float(r["ra"]), float(r["dec"]), 0, 0
            if separation(ref, pos, (mjd-57388.5)/365.25) > radius:
                continue
        rows.append((float(r["hjd"])-2459000.5, 1000*m, (1000*e)**-2,
                     (r["oid"], year), floor(mjd)))
        if by_exposure is not None:
            by_exposure[r["expid"]] = (rows[-1], r["filtercode"])
    if radius is None and band is None:
        print(name, "total, rejected, retained, nights", len(raw), len(raw)-len(rows),
              len(rows), len({r[4] for r in rows}))
        if name == "target.csv":
            flagged = [float(r["hjd"]) for r in raw if int(r["catflags"])]
            assert len(flagged) == len(raw)-len(rows) == 213
            last = max(x[0] for x in rows)+2459000.5
            print("Flagged, later than last accepted, latest HJD",
                  len(flagged), sum(t > last for t in flagged), max(flagged))
            public = sum(r["programid"] == "1" for r in raw if r["expid"] in seen and not int(r["catflags"]))
            print("Program 1, other programs", public, len(rows)-public)
    return sorted(rows)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def norm(x):
    return sqrt(dot(x, x))


class Fit:
    """Weighted regression with offsets removed from response AND design."""
    def __init__(self, rows):
        self.t, raw, self.w, groups, self.blocks = zip(*rows)
        index = defaultdict(list)
        for i, g in enumerate(groups):
            index[g].append(i)
        self.groups = [(idx, sum(self.w[i] for i in idx)) for idx in index.values()]
        self.y = self.center(raw)

    def center(self, x):
        out = list(x)
        for idx, weight in self.groups:
            mean = sum(x[i]*self.w[i] for i in idx)/weight
            for i in idx:
                out[i] -= mean
        return out

    def design(self, f):
        omega = tau*f
        c = self.center([cos(omega*t) for t in self.t])
        s = self.center([sin(omega*t) for t in self.t])
        wc = [w*x for w, x in zip(self.w, c)]
        ws = [w*x for w, x in zip(self.w, s)]
        cc, cs, ss = dot(c, wc), dot(c, ws), dot(s, ws)
        det = cc*ss-cs*cs

        def solve(y):
            p, q = dot(y, wc), dot(y, ws)
            return (ss*p-cs*q)/det, (cc*q-cs*p)/det
        return c, s, wc, ws, cc, cs, ss, solve

    def score(self, f):
        _, _, _, _, cc, cs, ss, solve = self.design(f)
        a, b = solve(self.y)
        return cc*a*a + 2*cs*a*b + ss*b*b

    def added(self, f, ratio):
        """Project the additional pair off the fitted fundamental and offsets."""
        c, s, *_, solve = self.design(f)
        def residual(x):
            a, b = solve(x)
            return [v-a*u-b*w for v, u, w in zip(x, c, s)]
        x, y = map(residual, self.design(f*ratio)[:2])
        wx = [w*v for w, v in zip(self.w, x)]
        wy = [w*v for w, v in zip(self.w, y)]
        xx, xy, yy = dot(x, wx), dot(x, wy), dot(y, wy)
        a, b = dot(self.y, wx), dot(self.y, wy)
        return (yy*a*a-2*xy*a*b+xx*b*b)/(xx*yy-xy*xy)

    def peak(self, center, step, half):
        grid = [center + step*j for j in range(-half, half+1)]
        best = max(grid, key=self.score)
        assert grid[0] < best < grid[-1]
        # Parabolic interpolation with successively smaller spacing.
        for _ in range(4):
            l, m, r = [self.score(best+j*step) for j in (-1, 0, 1)]
            best += step*(l-r)/(2*(l-2*m+r))
            step /= 5
        return best

    def cluster(self, values):
        groups = defaultdict(float)
        for k, x in zip(self.blocks, values):
            groups[k] += x
        return list(groups.values())

    def describe(self, label, f, free=False):
        c, s, wc, ws, cc, cs, ss, solve = self.design(f)
        a, b = solve(self.y)
        amp = hypot(a, b)
        phase = atan2(b, a)/tau % 1
        err = [y-a*x-b*z for y, x, z in zip(self.y, c, s)]
        u, v = (ss*a-cs*b)/amp, (cc*b-cs*a)/amp
        influence = [(u*x+v*y)*e/(cc*ss-cs*cs) for x, y, e in zip(wc, ws, err)]
        se = norm(self.cluster(influence))
        print(f"{label:14} n={len(c)} f={f:.9f} P={1440/f:.9f} A={amp:.6f} +/- {se:.6f}"
              f" phase={phase:.6f} weighted improvement={self.score(f):.6f}")
        if free:
            # Linearize about the fitted peak. Remove the intercepts, cosine
            # and sine from the frequency derivative before projecting errors.
            h = self.center([tau*t*(b*cos(tau*f*t)-a*sin(tau*f*t)) for t in self.t])
            da, db = solve(h)
            h = [r-da*x-db*y for r, x, y in zip(h, c, s)]
            wh = [w*x for w, x in zip(self.w, h)]
            sf = norm(self.cluster([x*e for x, e in zip(wh, err)]))/dot(h, wh)
            print("  local SE(f), SE(P in min), A/SE", sf, 1440*sf/f**2, amp/se)
        return amp, se, phase

    def night_test(self, center):
        # Separate, coarser local grid. For each test frequency the score is
        # the squared length of two orthonormal projections. Collapse by
        # night once, then give every night one random sign for the whole grid.
        basis = []
        for j in range(-40, 41):
            f = center + j*0.00025
            _, _, wc, ws, cc, cs, ss, _ = self.design(f)
            p = self.cluster([x*y/sqrt(cc) for x, y in zip(wc, self.y)])
            q = self.cluster([(z-x*cs/cc)*y/sqrt(ss-cs*cs/cc)
                              for x, z, y in zip(wc, ws, self.y)])
            assert abs(sum(p)**2+sum(q)**2-self.score(f)) < 1e-6
            basis.append((p, q))
        observed = max(sum(p)**2+sum(q)**2 for p, q in basis)
        rng = random.Random(85294758)
        trials = 999
        exceed = 0
        for _ in range(trials):
            positive = [i for i in range(len(p)) if rng.getrandbits(1)]
            def signed(x):
                return 2*sum(x[i] for i in positive)-sum(x)
            if any(signed(p)**2+signed(q)**2 >= observed for p, q in basis):
                exceed += 1
        print("Night signs, grid size, observed, exceed, trials, plus-one",
              len(basis), observed, exceed, trials, (1+exceed)/(1+trials))
        return exceed

    def fold(self, f):
        # Magnitudes, displayed as brightness residuals. Bars are clustered
        # errors of bin means conditional on the fitted offsets.
        bins = defaultdict(list)
        for i, t in enumerate(self.t):
            bins[floor(12*((t*f) % 1))].append(i)
        for k in range(12):
            idx = bins[k]
            sw = sum(self.w[i] for i in idx)
            mean = sum(self.w[i]*self.y[i] for i in idx)/sw
            blocks = defaultdict(float)
            for i in idx:
                blocks[self.blocks[i]] += self.w[i]*(self.y[i]-mean)/sw
            print(f"          - [{(k+0.5)/12:.5f}, {-mean:.3f}, {norm(list(blocks.values())):.3f}]")


def earlier_controls(z, center, exposures):
    # Compare archived random trials with thresholds refitted on this grid.
    scores = read("night_scores.csv")
    grid = [center + j*.000025 for j in range(-400, 401)]
    for key, threshold in [("fixed", z.score(center)), ("maximum", max(map(z.score, grid)))]:
        hits = sum(float(row[key]) >= threshold for row in scores)
        print("Earlier night signs", key, "grid size, observed, hits, trials, plus-one",
              1 if key == "fixed" else len(grid), threshold, hits, len(scores),
              (1+hits)/(1+len(scores)))
        assert len(scores) == 5000 and hits == (2884 if key == "fixed" else 0)

    # Add to actual data (including the candidate), with nuisance offsets
    # projected out of the sinusoid design. No search over injected frequencies.
    ordered = sorted(exposures.values())
    assert tuple(row[0] for row, _ in ordered) == z.t
    angles = [float(r["radians"]) for r in read("phases.csv")]
    _, _, _, _, cc, cs, ss, solve = z.design(center)
    amp = 1085.7*.0033
    for g, i, expected in [(1., 1., 115.87), (1.3, .9, 144.48)]:
        scale = {"zg": g, "zr": 1., "zi": i}
        strengths = [amp*scale[band] for _, band in ordered]
        improvements = []
        for angle in angles:
            a, b = solve([y+k*sin(tau*center*t+angle)
                          for t, y, k in zip(z.t, z.y, strengths)])
            improvements.append(cc*a*a + 2*cs*a*b + ss*b*b)
        print("Injections, mmag, scale, median fixed improvement",
              len(angles), amp, scale, median(improvements))
        assert len(angles) == 200 and round(median(improvements), 2) == expected


def matched_control(target, control, f):
    # Use the target's HJD for the difference. Fit an offset per pair of
    # object IDs and season, with independent measurement variances added.
    difference, comparison = [], []
    for expid, ((t, m, w, group, night), band) in target.items():
        row, other_band = control[expid]
        _, mc, wc, other_group, other_night = row
        assert band == other_band and night == other_night
        comparison.append(row)
        difference.append((t, m-mc, 1/(1/w+1/wc), (group, other_group), night))
    star = Fit(comparison)
    # The earlier broad scan used separate Lomb–Scargle powers per band.
    # Locate its logged r-band maximum on that grid, then refit the control.
    red, = [row for row in read("scan.csv") if row["band"] == "zr"]
    step = 1/(5*(max(r[0] for r in difference)-min(r[0] for r in difference)))
    start, peak = float(red["lower"]), float(red["peak"])
    shared = start + round((peak-start)/step)*step
    assert abs(shared-peak) < 1e-9
    star.describe("shared peak", shared)
    star.describe("matched star", f)
    Fit(difference).describe("difference", f)


def main():
    for line in (ROOT/"sha256.txt").read_text().splitlines():
        digest, name = line.split()
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != digest:
            raise ValueError("Changed input " + name)
    field = {r["source_id"]: coordinates(r) for r in read("field.csv")}
    ref = field.pop(SOURCE)
    print("ICRS J2016.0, proper motion", ref)
    print("nearest other DR3 at J2016.0 (arcsec)", min(separation(ref, x) for x in field.values()))
    for row in read("orbit.csv"):
        assert row["source_id"] == SOURCE
        print("Gaia DR4", row["solution_type"], round(float(row["period"]), 3),
              "+/-", round(float(row["period_error"]), 3), "days")
    seed, = read("seed.csv")
    assert seed["tic"] == "85294758"
    center = 1440/round(1440/float(seed["f1"]), 4)
    print("Original rounded TESS period, search center", 1440/center, center)
    t = Fit(tess())
    ft = t.peak(center, .002, 100)
    at, et, _ = t.describe("TESS (%)", ft, True)
    exposures = {}
    target = ztf("target.csv", by_exposure=exposures)
    z = Fit(target)
    f = z.peak(center, .000025, 400)
    amp, se, phase = z.describe("ZTF (mmag)", f, True)
    span = z.t[-1]-z.t[0]
    print("Accepted HJD bounds, span, cycles vs rounded seed", z.t[0]+2459000.5, z.t[-1]+2459000.5,
          span, span*(f-center))
    print("Cycles vs TESS refit and vs 29.715 min", span*(f-ft), span*(1440/29.715-f))
    fixed, err, _ = z.describe("rounded seed", center)
    print("Rounded seed A + 2 SE (mmag)", fixed + 2*err)
    z.describe("ZTF at TESS", ft)
    t.describe("at ZTF (%)", f)
    Fit(ztf("target.csv", ref, .5)).describe("within 0.5 as", f)
    for band in ("zg", "zr", "zi"):
        single = Fit(ztf("target.csv", band=band))
        strength, error, _ = single.describe(band, f)
        if band == "zi":
            print("i band A + 2 SE (mmag)", strength + 2*error)
            print("i-only local peak", single.peak(center, .000025, 400))
    for ratio in (.5, 1.5, 2):
        print("Added frequency ratio, improvement", ratio, z.added(f, ratio))
    for shift in (-2, -1, 1, 2):
        print("Daily alias, peak improvement", shift,
              max(z.score(center+shift*1.002738+j*.00005) for j in range(-200, 201)))
    seasons = defaultdict(list)
    for row in target:
        seasons[row[3][1]].append(row)
    assert len(seasons) == 6
    offsets, amplitudes = [], []
    for j, part in sorted(seasons.items()):
        if len(part) <= 50:
            print("Sparse season, joint fit only", j, len(part))
            continue
        a, _, p = Fit(part).describe(f"season {j}", f)
        offsets.append((p-phase+.5) % 1-.5)
        amplitudes.append(a)
    print("Seasons, amplitude range, phase offset range", len(offsets),
          min(amplitudes), max(amplitudes), min(offsets), max(offsets))
    for path in sorted(ROOT.glob("3*.csv")):
        control = {}
        star = Fit(ztf(path.name, by_exposure=control))
        overlap = len(exposures.keys() & control.keys())
        print("Common exposures", overlap)
        if overlap == len(exposures):
            matched_control(exposures, control, f)
        fc = star.peak(center, .000025, 400)
        star.describe("control fixed", f)
        star.describe("control peak", fc)
        assert star.score(fc) < z.score(f)
    earlier_controls(z, center, exposures)
    exceed = z.night_test(center)
    assert exceed == 0
    assert abs(at-.327292) < .00001 and abs(amp-4.917095) < .00001
    assert abs(ft-48.459692) < .00001 and abs(f-48.46019675) < .0000001
    z.fold(round(f, 9))


if __name__ == "__main__":
    main()
