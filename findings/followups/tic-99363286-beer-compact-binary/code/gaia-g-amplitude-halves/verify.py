"""TIC 99363286. Offline Gaia G split at the median epoch.
Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)
"""
import csv
from collections import Counter
import hashlib
import math
from pathlib import Path
import random
from statistics import mean, median, pstdev
import sys

HERE = Path(__file__).resolve().parent
SID = "6833523216838630016"
P = 1.1811069  # fixed joint TESS S92 and Gaia G photometric period in days
T0 = 2460816.1813  # BJD(TDB) value used as a numerical phase zero on the TCB grid
P_SB1 = 1.1811194151  # Gaia DR4 SB1, sensitivity check
OFFSET = 2455197.5  # g_obs_time = BJD(TCB) - OFFSET
HASHES = {
    "epochs.csv": "bd4225b38778d9a67cd59e48e7af7955579a0e1a0eff13e4f82a81199a4647ce",
    "controls.csv": "ca4c6d0db638f44e33c30a3afbd9f10be2d25e22ab0d3e9153421602011067cf",
    "transits.csv": "339ca0abf1c302e8380e5f0c0d67b8a40b5a20272e0ab2185bdd1ad86be812b5",
    "nulls.csv": "adef15690b1eafb39e1e118bc016c6de63382c2d169a938a1e6f1f3b409ad8f7",
}


def read(name):
    path = HERE / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != HASHES[name]:
        raise ValueError("Input digest mismatch for " + name)
    with path.open() as f:
        return list(csv.DictReader(f))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def inverse(matrix):
    """Gauss-Jordan elimination with partial pivoting on the small normal matrix."""
    n = len(matrix)
    aug = [row + [float(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for j in range(n):
        k = max(range(j, n), key=lambda i: abs(aug[i][j]))
        aug[j], aug[k] = aug[k], aug[j]
        pivot = aug[j][j]
        if abs(pivot) < 1e-15:
            raise ValueError("Singular phase coverage")
        aug[j] = [x/pivot for x in aug[j]]
        for i in range(n):
            if i != j:
                factor = aug[i][j]
                aug[i] = [x - factor*y for x, y in zip(aug[i], aug[j])]
    return [row[n:] for row in aug]


def design(t, period=P, order=2):
    # No clock conversion in the main fits or plot. See timing_check below.
    phi = math.tau * ((t - T0) / period)
    return [1.] + [f(k*phi) for k in range(1, order+1) for f in (math.cos, math.sin)]


def fit(rows, scale=1., period=P, order=2):
    # The flux and error columns are already in ppm of the full sample median.
    X = [design(t, period, order) for t, y, e in rows]
    w = [1/(e*scale)**2 for t, y, e in rows]
    cols = list(zip(*X))
    wx = [[u*v for u, v in zip(w, col)] for col in cols]
    cov = inverse([[dot(a, b) for b in cols] for a in wx])
    rhs = [dot(a, [y for t, y, e in rows]) for a in wx]
    beta = [dot(a, rhs) for a in cov]
    c, s = beta[3:5]
    amp = math.hypot(c, s)
    err = math.sqrt(c*c*cov[3][3] + 2*c*s*cov[3][4] + s*s*cov[4][4])/amp
    chi = sum(u*(y-dot(x, beta))**2 for u, x, (_, y, _) in zip(w, X, rows))
    return amp, err, chi/(len(rows)-len(beta)), beta


def target():
    data = read("epochs.csv")
    assert all(r["source_id"] == SID for r in data)
    assert len(set(r["transit_id"] for r in data)) == len(data)
    valid = []
    for r in data:
        t, f, e, g = (float(r[k]) for k in ("g_obs_time", "g_flux", "g_flux_error", "g_mag"))
        if all(map(math.isfinite, (t, f, e))) and min(f, e) > 0:
            valid.append((t+OFFSET, f, e, g))
    valid.sort()
    norm = median(f for t, f, e, g in valid)
    rows = [(t, (f/norm-1)*1e6, e/norm*1e6) for t, f, e, g in valid]
    floor = median(e for t, y, e in rows)
    keep = list(range(len(rows)))
    for _ in range(2):
        beta = fit([rows[i] for i in keep])[3]
        res = [y-dot(design(t), beta) for t, y, e in rows]
        center = median(res[i] for i in keep)
        mad = median(abs(res[i]-center) for i in keep)
        keep = [i for i, r in enumerate(res) if abs(r) < 4*max(1.4826*mad, floor)]
    return [rows[i] for i in keep], median(valid[i][3] for i in keep)


def calibration(g):
    # One sufficient-statistic row per candidate, before the variability cut.
    controls = read("controls.csv")
    assert len({r["source_id"] for r in controls}) == len(controls)
    values = []
    for r in controls:
        n = int(r["n_kept"])
        if (r["source_id"] != SID and n >= 40 and abs(float(r["median_g"])-g) <= .5
                and abs(float(r["mean_g"])-g) < .8):
            values.append((float(r["median_g"]), math.sqrt(float(r["chi2"])/(n-1))))
    cut = 3*median(x for _, x in values)
    good = [(mag, x) for mag, x in values if x <= cut]
    edges = [g + i/4 for i in range(-2, 3)]
    bins = [[x for mag, x in good if lo <= mag < hi] for lo, hi in zip(edges, edges[1:])]
    factors = [median(b) for b in bins]
    assert [len(b) for b in bins] == [324, 411, 438, 578]
    assert [round(x, 2) for x in factors] == [2.28, 2.09, 1.99, 1.89]
    return len(values), len(good), median(x for _, x in good), factors


def plot(halves, results):
    """Emit the entry's plot, subtracting the nuisance fit in each half."""
    lines = ["plot:", "  mode: timeseries", "  x_label: Orbital phase",
             "  y_label: G flux after removing fitted constant and fundamental (ppm)", "  series:"]
    for label, color, rows, result in zip(("Early", "Late"), ("#2563eb", "#d55e00"), halves, results):
        beta = result[3]
        points = [(((t-T0)/P) % 1, y-dot(design(t)[:3], beta[:3])) for t, y, e in rows]
        curve = [(i/64, dot(design(T0+P*i/64)[3:], beta[3:])) for i in range(65)]
        for name, style, pairs in (("epochs", "points", sorted(points)), ("fit", "line", curve)):
            lines.extend([f"    - label: {label} {name}", f'      color: "{color}"',
                          f"      style: {style}", "      points:"])
            lines.extend(f"        - [{phase:.5f}, {value:.1f}]" for phase, value in pairs)
    return "\n".join(lines)


def timing_check(halves, results, scale):
    # IAU 2006 Resolution B3, in days. Keep P fixed and convert only the Gaia times.
    def shift(t):
        return -1.550519768e-8*(t-2443144.5003725) - 6.55e-5/86400
    for h, r in zip(halves, results):
        converted = [(t+shift(t), y, e) for t, y, e in h]
        change = fit(converted, scale)[0]-r[0]
        print(f"TCB to TDB: max phase shift {max(abs(shift(t))/P for t, _, _ in h):.7f}, "
              f"A2 change {change:+.5f} ppm")
        assert abs(change) < .06


def transit_checks(halves, results, scale):
    aux = read("transits.csv")
    assert [r["transit_id"] for r in aux] == [r["transit_id"] for r in read("epochs.csv")]
    assert len(aux) == sum(map(len, halves)) and min(int(r["n_comparison"]) for r in aux) >= 5
    print("Transit flags", Counter(r["transit_proc_flags"] for r in aux),
          "CCD patterns", len({r["phot_ccd_proc_flags"] for r in aux}))
    zp = [float(r["zero_point_ppm"]) for r in aux]
    print(f"Zero-point SD {pstdev(zp):.3f} ppm")
    assert round(pstdev(zp)) == 298
    offsets = iter(zp)
    errors = []
    first_line = 2  # Header is line 1 in epochs.csv.
    for h, r, expected, count in zip(halves, results, (12192, 9014), (15, 17)):
        corrected = [(t, (1e6+y)/(1+next(offsets)/1e6)-1e6, e) for t, y, e in h]
        a = fit(corrected, scale)[0]
        assert round(a) == expected
        shifts = [fit(h[:i]+h[i+1:], scale)[0]-r[0] for i in range(len(h))]
        print(f"Corrected A2 {a:.3f} ppm, largest single deletion {max(shifts, key=abs):+.3f} ppm")
        groups = []
        for i, (t, _, _) in enumerate(h):
            if not i or t-h[i-1][0] > 1:
                groups.append([])
            groups[-1].append(i)
        changes = [fit(h[:g[0]]+h[g[-1]+1:], scale)[0]-r[0] for g in groups]
        m = len(groups)
        assert m == count
        errors.append(math.sqrt(m-1)*pstdev(changes))
        idx = max(range(m), key=lambda i: abs(changes[i]))
        lines = [first_line+i for i in groups[idx]]
        print(f"  {m} groups, jackknife SE {errors[-1]:.3f} ppm, largest deletion "
              f"{changes[idx]:+.3f} ppm at epochs.csv lines {lines}")
        if h is halves[1]:
            assert lines == [44, 45] and round(changes[idx]) == 985
        first_line += len(h)
    se = math.hypot(*errors)
    ratio = (results[0][0]-results[1][0])/se
    print(f"Group jackknife: combined SE {se:.3f} ppm, difference/SE {ratio:.4f}")
    assert [round(x) for x in errors] == [535, 1025]
    assert (round(se), round(ratio, 2)) == (1157, 2.53)


def model_checks(halves, scale):
    # Independent Gaussian errors with the same fixed scale for both orders.
    for name, h, expected in zip(("Early", "Late", "Pooled"),
                                 [*halves, halves[0]+halves[1]], (43.7, -2.3, 48.3)):
        n = len(h)
        chi2 = fit(h, scale)[2]*(n-5)
        chi3 = fit(h, scale, order=3)[2]*(n-7)
        change = chi2-chi3-2*math.log(n)
        print(f"{name} BIC(2) - BIC(3) = {change:+.3f}")
        assert round(change, 1) == expected

    # The origin cancels in the phase difference. Half-period wrapping selects
    # the closest pair of minima. Per-half bootstrap SDs are inputs (inputs.md).
    for period, errors, expected in (
        (P, (.0041, .0041), (-.0030, .0058)),
        (P_SB1, (.0041, .0043), (-.0118, .0059)),
    ):
        phases = []
        for h in halves:
            c, s = fit(h, scale, period)[3][3:5]
            phases.append(math.atan2(-s, -c)/(2*math.tau))
        diff = (phases[1]-phases[0]+.25) % .5 - .25
        err = math.hypot(*errors)
        print(f"P={period} d: late minus early minimum phase {diff:+.6f} +/- {err:.4f} cycles")
        assert (round(diff, 4), round(err, 4)) == expected


def simulate(halves, scale):
    """Optional exact replay. Only the historical random stream requires NumPy."""
    import numpy as np
    rng = np.random.default_rng(99)
    for h in halves:  # Advance past the original bootstrap draws.
        rng.integers(0, len(h), size=(2000, len(h)))
    rows = halves[0]+halves[1]
    n = len(halves[0])
    for order, rescale in ((2, False), (2, True), (3, True)):
        if order == 3:
            rng = np.random.default_rng(7)
            scale = 2.036  # Rounded input in the three-harmonic simulation.
        _, _, chi, beta = fit(rows, scale, order=order)
        model = [dot(design(t, order=order), beta) for t, _, _ in rows]
        noise = [e*scale*(math.sqrt(max(chi, 1)) if rescale else 1) for _, _, e in rows]
        diffs = []
        for _ in range(4000):
            sample = [(t, y+dy, e) for (t, _, e), y, dy in zip(rows, model, rng.normal(0, noise).tolist())]
            diffs.append(fit(sample[:n], scale)[0]-fit(sample[n:], scale)[0])
        yield diffs


def null_checks(halves, scale, delta):
    trials = read("nulls.csv")
    assert len(trials) == 4000
    replay = simulate(halves, scale) if "--replay-nulls" in sys.argv else None
    for name, sd in (("field", 361), ("residual", 799), ("three_to_two", 727)):
        d = [float(r[name]) for r in trials]
        if replay is not None:
            assert max(abs(x-y) for x, y in zip(d, next(replay))) < 1e-5
        if name == "three_to_two":
            count = sum(x >= delta for x in d)
            assert round(mean(d)) == 319
        else:
            count = sum(abs(x) >= abs(delta) for x in d)
        print(f"Null {name}: mean {mean(d):+.3f}, SD {pstdev(d):.3f} ppm, {count}/{len(d)}")
        assert round(pstdev(d)) == sd and count == 0


def other_bands():
    # Gaia colour fits and TESS aperture-fit summaries in ppm, documented in inputs.md.
    for name, a, ea, b, eb in (
        ("BP", 13213.0824, 641.9061, 11032.1868, 1547.0028),
        ("RP", 11272.2510, 581.5179, 9874.1289, 982.7910),
        ("TESS S92", 9773.1561, 538.2080, 9497.8657, 646.0023),
    ):
        print(f"{name} split from input fits: z={(a-b)/math.hypot(ea, eb):.4f}")


def decile(t):
    return int(10*(((t-T0)/P) % 1))


def shared_deciles(halves, scale):
    counts = [Counter(decile(t) for t, _, _ in h) for h in halves]
    shared = sorted(counts[0].keys() & counts[1].keys())
    print("Shared deciles", shared)
    assert len(shared) == 8
    amplitudes = []
    for name, h, count, singleton in zip(("Early", "Late"), halves, counts, (6, 3)):
        matched = [row for row in h if decile(row[0]) in shared]
        if name == "Early":
            a = fit(matched, scale)[0]
            print(f"Early in populated late bins: {len(matched)} epochs, A2 {a:.3f} ppm")
            assert len(matched) == 22 and round(a) == 12431
        # Multiplying each error by sqrt(total bin weight) gives unit weight per bin.
        totals = Counter()
        for t, _, e in matched:
            totals[decile(t)] += 1/e**2
        balanced = [(t, y, e*math.sqrt(totals[decile(t)])) for t, y, e in matched]
        amplitudes.append(fit(balanced)[0])
        singles = [b for b in shared if count[b] == 1]
        print(f"{name} equal deciles A2 {amplitudes[-1]:.3f} ppm, singleton bins {singles}")
        assert singles == [singleton]
    print(f"Equal deciles difference {amplitudes[0]-amplitudes[1]:.3f} ppm")
    assert [round(x) for x in amplitudes] == [11942, 8584]
    assert round(amplitudes[0]-amplitudes[1]) == 3358


def main():
    rows, g = target()
    n, good, scale, factors = calibration(g)
    split = median(t for t, y, e in rows)
    halves = [[row for row in rows if (row[0] <= split) == early] for early in (True, False)]
    results = [fit(h, scale) for h in halves]
    if sys.argv[1:] == ["--plot"]:
        print(plot(halves, results))
        return
    print(f"Gaia DR4 {SID}, {len(rows)} epochs, median G {g:.6f}, P {P} d, T0 {T0}")
    print(f"Median time BJD(TCB) {split:.8f} = {split-OFFSET:.8f} Gaia days")
    print(f"Comparison stars {n} -> {good}, scale {scale:.8f}")
    print("Scale by 0.25 mag bin, bright to faint:", [round(x, 4) for x in factors])
    rng = random.Random(99)
    boot, boot3, a3 = [], [], []
    for name, h, (a, e, chi, beta) in zip(("Early", "Late"), halves, results):
        counts = [0]*10
        for t, _, _ in h:
            counts[decile(t)] += 1
        print(f"{name} n={len(h)}, A2={a:.4f} +/- {e:.4f} ppm, reduced chi2={chi:.5f}")
        print("  phase deciles", counts)
        print(f"  P={P_SB1} d: {fit(h, scale, P_SB1)[0]:.3f} ppm")
        a3.append(fit(h, scale, order=3)[0])
        print(f"  including harmonic 3: {a3[-1]:.3f} ppm")
        draws = [rng.choices(h, k=len(h)) for _ in range(2000)]
        boot.append(pstdev(fit(draw, scale)[0] for draw in draws))
        boot3.append(pstdev(fit(draw, scale, order=3)[0] for draw in draws))
    delta = results[0][0]-results[1][0]
    sigma = math.hypot(*(r[1] for r in results))
    adj = math.hypot(*(r[1]*math.sqrt(max(1., r[2])) for r in results))
    print(f"Early minus late {delta:.4f} +/- {sigma:.4f} ppm, z={delta/sigma:.4f}")
    print(f"Residual scaling: +/- {adj:.4f} ppm, z={delta/adj:.4f}")
    print(f"Epoch bootstrap SDs {boot[0]:.2f}, {boot[1]:.2f} ppm, z={delta/math.hypot(*boot):.4f}")
    d3, se3 = a3[0]-a3[1], math.hypot(*boot3)
    print(f"Order 3 bootstrap SDs {boot3[0]:.2f}, {boot3[1]:.2f} ppm, "
          f"delta {d3:.4f} +/- {se3:.4f} ppm, z={d3/se3:.4f}")
    assert (round(d3), round(se3), round(d3/se3, 2)) == (2302, 1308, 1.76)
    shared_deciles(halves, scale)
    model_checks(halves, scale)
    timing_check(halves, results, scale)
    transit_checks(halves, results, scale)
    null_checks(halves, scale, delta)
    other_bands()
    assert (n, good) == (2025, 1751) and [len(h) for h in halves] == [29, 28]
    assert [(round(a), round(e)) for a, e, _, _ in results] == [(11927, 225), (9005, 282)]
    assert round(delta/sigma, 2) == 8.11 and round(delta/adj, 2) == 4.23
    print("Agreement criterion |z| < 2:", "pass" if abs(delta/sigma) < 2 else "fail")
    print("OK")


if __name__ == "__main__":
    main()

