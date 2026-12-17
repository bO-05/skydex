#!/usr/bin/env python3
"""HIP 48714 b, corrected analysis. Python 3.10+, numpy, scipy.

Default: offline, using the two attached tables. --figure also needs matplotlib
and Pillow. --expanded uses celerite2 and downloads Feng et al. Table 2, or
pass --feng FILE to use a local copy of the public machine-readable table.
The model choices and tests are conditional on a known, targeted claim.
"""

import argparse
import hashlib
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.stats import pearsonr

ROOT = Path(__file__).resolve().parent
P, ECC, TP = 17.818, 0.50, 2451539.8
FENG = "https://content.cld.iop.org/journals/0067-0049/250/2/29/revision3/apjsabb139t2_mrt.txt"
FENG_SHA256 = "e29a8c26fd3e5f78f026b6e10091ea6b5a3824b70d5c48399c73f892254e03fe"
# FLAG=128 on both epochs in the full J09561+627_SERVAL+RACOON.csv.
# https://carmenes.cab.inta-csic.es/gto/getDR1DataPublic.action?id=J09561%2B627_SERVAL%2BRACOON.csv
FLAGGED = [2458134.775194, 2458135.773491]


def orbit(t, ecc):
    """Two linear coefficients encode K and the periastron angle."""
    m = (2 * np.pi * (t - TP) / P) % (2 * np.pi)
    u = m.copy()
    for _ in range(10):
        u -= (u - ecc * np.sin(u) - m) / (1 - ecc * np.cos(u))
    return (
        np.column_stack(((1 - ecc**2) * np.cos(u), np.sqrt(1 - ecc**2) * np.sin(u)))
        / (1 - ecc * np.cos(u))[:, None]
    )


def profile(x, y, err):
    """Gaussian negative log likelihood, profiling linear terms and one jitter."""

    def at(j, details=False):
        v = err**2 + j**2
        w = v**-0.5
        b = np.linalg.lstsq(x * w[:, None], y * w, rcond=None)[0]
        loss = 0.5 * np.sum((y - x @ b) ** 2 / v + np.log(v))
        if details:
            cov = np.linalg.inv((x.T / v) @ x)
            return loss, b, np.sqrt(np.diag(cov))
        return loss

    opt = minimize_scalar(at, method="bounded", bounds=(0, 50))
    if not opt.success:
        raise ArithmeticError("Jitter fit failed")
    return at(opt.x if opt.fun < at(0) else 0, True)


def sine(t, y, p):
    a = 2 * np.pi * (t - 2457395.651027) / p
    x = np.column_stack([np.ones(len(t)), np.cos(a), np.sin(a)])
    b = np.linalg.lstsq(x, y, rcond=None)[0]
    r = y - x @ b
    cov = (r @ r) / (len(t) - 3) * np.linalg.inv(x.T @ x)
    c, s = b[1:]
    g = np.array([-s, c]) / (c * c + s * s)
    return (
        np.degrees(np.arctan2(s, c)),
        np.degrees(np.sqrt(g @ cov[1:, 1:] @ g)),
        1 - r @ r / np.sum((y - y.mean()) ** 2),
    )


def wrap(value):
    return (value + 180) % 360 - 180


def seasons(t):
    label = np.r_[0, np.cumsum(np.diff(t) > 60)]
    assert label.max() == 2
    return label


def original_drift(t, y, p):
    label = seasons(t)
    (a, da, _), (b, db, _) = [sine(t[label == i], y[label == i], p) for i in [0, 2]]
    return wrap(b - a), np.hypot(da, db)


def timing(t, y, err, ecc, fixed=False):
    """Translate the whole RV curve. Compare one common shift to three shifts."""
    label = seasons(t)
    offsets = np.eye(3)[label]

    def loss(shifts):
        delay = np.broadcast_to(shifts, (3,))[label]
        wave = orbit(t - delay * P, ecc)
        if fixed:
            w = np.deg2rad(202.0)
            model = 9.35 * (wave @ [np.cos(w), -np.sin(w)])
            return profile(offsets, y - model, err)[0]
        if ecc == 0:
            # With a free timing zero, one amplitude suffices for a sinusoid.
            wave = wave[:, :1]
        return profile(np.column_stack([offsets, wave]), y, err)[0]

    def fit(n):
        trials = [
            minimize(
                loss,
                np.full(n, a),
                method="L-BFGS-B",
                bounds=[(-0.55, 0.55)] * n,
                options={"ftol": 1e-11, "maxls": 50},
            )
            for a in [-0.48, -0.25, -0.12, 0.0, 0.12, 0.25, 0.48]
        ]
        return min((r for r in trials if r.success), key=lambda r: r.fun)

    one, three = fit(1), fit(3)
    u = three.x
    step = 1.0e-4
    h = step * np.eye(3)
    curvature = np.array(
        [
            [
                (loss(u + i + j) - loss(u + i - j) - loss(u - i + j) + loss(u - i - j))
                / (4 * step**2)
                for i in h
            ]
            for j in h
        ]
    )
    delta = np.array([-1.0, 0.0, 1.0])
    sigma = 360 * np.sqrt(delta @ np.linalg.solve(curvature, delta))
    gain = 2 * (one.fun - three.fun) - 2 * np.log(len(t))
    return wrap(360 * delta @ u), sigma, gain


def nightly(rows):
    groups = np.split(rows, np.where(np.diff(rows[:, 0]) > 0.5)[0] + 1)
    means = []
    for g in groups:
        assert np.ptp(g[:, 0]) < 0.1
        w = g[:, 2] ** -2
        means.append([*np.average(g[:, :2], axis=0, weights=w), 1 / np.sqrt(w.sum())])
    return np.array(means)


def rotation_test(series):
    """RV-only profile comparison with separate offsets and jitter per series.

    Refit the rotation period, amplitude and lifetime, common slope and all
    series noise terms under both hypotheses. P, e and Tp fixed in alternative.
    """
    from celerite2 import GaussianProcess, terms

    arr = np.vstack(series)
    order = np.argsort(arr[:, 0])
    t, y, err = arr[order].T
    z = np.repeat(np.eye(len(series)), list(map(len, series)), axis=0)[order]
    x = np.column_stack((z, (t - t.mean()) / np.ptp(t)))

    def fit(design):
        def loss(theta):
            amp, cycles, period = theta[:3]
            decay = 1 / (np.exp(cycles) * period)
            f = 2 * np.pi / period
            a = np.exp(2 * amp)
            kernel = terms.ComplexTerm(a=0.8 * a, b=0.0, c=decay, d=f)
            kernel += terms.ComplexTerm(a=0.2 * a, b=0.0, c=decay, d=2 * f)
            gp = GaussianProcess(kernel)
            gp.compute(t, diag=err**2 + z @ np.exp(2 * theta[3:]))
            b = np.linalg.solve(
                design.T @ gp.apply_inverse(design), design.T @ gp.apply_inverse(y)
            )
            return -gp.log_likelihood(y - design @ b)

        limits = [np.log([0.05, 40]), np.log([0.5, 60]), (16.5, 19.0)] + [
            np.log([0.05, 40])
        ] * len(series)
        trials = []
        for p in [17.76, 17.818, 18.65]:
            for life in [3.0, 20.0]:
                start = np.r_[
                    np.log([6.0, life]), p, np.log([3.0, 3.0, 3.0, 3.0, 12.0, 12.0])
                ]
                opt = minimize(
                    loss,
                    start,
                    method="L-BFGS-B",
                    bounds=limits,
                    options={"ftol": 1e-11, "maxls": 60},
                )
                if opt.success:
                    trials.append(opt)
        return min(trials, key=lambda r: r.fun)

    a = fit(x)
    b = fit(np.column_stack([x, orbit(t, ECC)]))
    print(
        f"{len(t)} RVs, rotation and rotation+orbit coherence times "
        f"{np.exp(a.x[1]):.1f} and {np.exp(b.x[1]):.1f} cycles. "
        f"BIC(rotation) - BIC(rotation+orbit) = {2 * (a.fun - b.fun) - 2 * np.log(len(t)):+.2f}"
    )


def expanded(c, h, path):
    if path is None:
        with urlopen(FENG, timeout=40) as response:
            raw = response.read(1_000_000)
    else:
        raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != FENG_SHA256:
        raise ValueError("Unexpected Feng et al. table revision")
    rows = [
        line.split()
        for line in raw.decode().splitlines()
        if line.startswith("HIP48714 ")
    ]
    apf, keck, sophie = [
        np.array([r[1:4] for r in rows if r[-1] == inst], dtype=float)
        for inst in ("APF", "KECK", "SOPHIE")
    ]
    assert (len(apf), len(keck), len(sophie)) == (129, 23, 12)
    distance = np.abs(keck[:, 0, None] - h["jd"][None, :])
    assert distance.min(1).max() < 0.005 and len(np.unique(distance.argmin(1))) == len(
        keck
    )
    # Keep only the CLS reduction of HIRES. Split HIRES and SOPHIE at their upgrades.
    hires = np.column_stack([h[k] for k in ("jd", "rv_ms", "rv_err_ms")])
    rest = [hires[h["tel"] == s] for s in ["j", "k"]]
    rest.extend([sophie[sophie[:, 0] < 2455730], sophie[sophie[:, 0] >= 2455730]])
    series = [c, apf, *rest]
    print(
        "Exposures by series (CARMENES, APF, HIRES j/k, SOPHIE pre/post)",
        list(map(len, series)),
    )
    rotation_test(series)
    means = [nightly(s) for s in series]
    print("Nightly means by series", list(map(len, means)))
    rotation_test(means)


def plot(c):
    """Generate the correction figure from the 71 original measurements."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator

    t, y, e = c["bjd"], c["avc_ms"], c["e_avc_ms"]
    navy, teal, amber, grey = "#102D44", "#007B76", "#B74D1E", "#476075"
    plt.rcParams.update(
        {
            "font.size": 13,
            "text.color": navy,
            "axes.labelcolor": navy,
            "xtick.color": grey,
            "ytick.color": grey,
            "axes.edgecolor": "#B5C3CE",
        }
    )
    fig = plt.figure(figsize=(12, 8.6), dpi=130, facecolor="white")
    fig.text(0.09, 0.939, "HIP 48714 b   /   GJ 373", weight="bold", fontsize=22)
    fig.text(
        0.09,
        0.89,
        "CARMENES DR1   ·   71 spectra   ·   2016–2018",
        color=grey,
        fontsize=14,
    )
    ax = fig.add_axes([0.09, 0.56, 0.85, 0.23])
    fig.text(
        0.09,
        0.819,
        "A    Activity and velocity peak near the same period",
        weight="bold",
        fontsize=16,
    )
    periods = np.linspace(15.8, 20, 1100)
    for key, label, color in [("halpha", "Hα", teal), ("avc_ms", "Velocity", navy)]:
        power = [sine(t, c[key], p)[2] for p in periods]
        ax.plot(periods, power, lw=2.5, color=color, label=label)
    ax.axvline(P, ls="--", lw=1.6, color=amber, label="Published orbit")
    ax.set(xlim=(15.8, 20), ylim=(0, 0.69), ylabel="LS power", xlabel="Period (days)")
    ax.yaxis.set_major_locator(MultipleLocator(0.2))
    ax.grid(axis="y", color="#E4EAEE")
    ax.legend(loc="upper right", frameon=False, fontsize=12)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.09,
        0.409,
        "B    Seasonal timing depends on the waveform",
        weight="bold",
        fontsize=16,
    )
    bx = fig.add_axes([0.34, 0.14, 0.415, 0.22])
    fits = [
        original_drift(t, y, P),
        timing(t, y, e, 0),
        timing(t, y, e, ECC),
        timing(t, y, e, ECC, fixed=True),
    ]
    bx.axvline(0, color=grey, linestyle="--", linewidth=1.3)
    for i, fit in enumerate(fits):
        v, s = fit[:2]
        color = navy if i < 2 else teal
        bx.errorbar(
            v, 3 - i, xerr=s, fmt="o", markersize=8, lw=2.5, capsize=6, color=color
        )
        bx.text(
            1.06,
            3 - i,
            f"{v:+.1f}° ± {s:.1f}°".replace("-", "−"),
            va="center",
            color=color,
            weight="bold",
            transform=bx.get_yaxis_transform(),
        )
    bx.set(
        yticks=[3, 2, 1, 0],
        yticklabels=[
            "Original sine fit",
            "Sine, shared amplitude",
            "Eccentric, fitted K and ω",
            "Eccentric, fixed K and ω",
        ],
        xlim=(-75, 35),
        ylim=(-0.5, 3.5),
        xlabel="2018 minus 2016 phase (degrees)",
    )
    bx.xaxis.set_major_locator(MultipleLocator(20))
    bx.tick_params(axis="y", length=0, pad=12)
    bx.grid(axis="x", color="#E4EAEE")
    bx.spines[["top", "right", "left"]].set_visible(False)
    fig.text(
        0.09,
        0.025,
        "All timing fits use 17.818 days. Bars show formal 1σ errors. Eccentric fits use e = 0.50.",
        color=grey,
        fontsize=12,
    )
    target = ROOT.parents[1] / "assets" / ROOT.name / "figure.webp"
    fig.savefig(target, format="webp", pil_kwargs={"quality": 94})
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expanded", action="store_true")
    parser.add_argument("--feng", type=Path)
    parser.add_argument("--figure", action="store_true")
    args = parser.parse_args()
    c = np.genfromtxt(ROOT / "carmenes_dr1_gj373.csv", delimiter=",", names=True)
    h = np.genfromtxt(
        ROOT / "hires_cls_gj373.csv",
        delimiter=",",
        names=True,
        dtype=None,
        encoding="utf8",
    )
    t, y, e = c["bjd"], c["avc_ms"], c["e_avc_ms"]
    assert len(t) == 71 and len(h) == 25 and np.all(np.diff(t) > 0)
    clean = ~np.isin(t, FLAGGED)
    assert clean.sum() == 69
    good = np.column_stack([t, y, e])[clean]
    for k in ["halpha", "cairt1", "cairt2", "cairt3", "avc_ms", "ccf_fwhm"]:
        # Equal-weight floating-mean periodograms with a refined maximum.
        f = np.linspace(1 / 120, 0.5, 8000)
        loss = lambda freq: -sine(t, c[k], 1 / freq)[2]
        best = f[np.argmin([loss(x) for x in f])]
        peak = minimize_scalar(
            loss,
            bounds=(best - 0.00007, best + 0.00007),
            method="bounded",
            options={"xatol": 1e-12},
        )
        print(f"{k} peak {1 / peak.x:.4f} d")
    print("Pearson r(AVC, BIS)", pearsonr(y, c["ccf_bis"]).statistic)
    print(
        "RV minus H-alpha phase at 17.73 d",
        wrap(sine(t, y, 17.73)[0] - sine(t, c["halpha"], 17.73)[0]),
    )

    def report(case, values):
        print(case, ", ".join(f"{v:+.2f}" for v in values))

    for label, arr in [
        ("all", np.column_stack([t, y, e])),
        ("unflagged", good),
        ("nights", nightly(good)),
    ]:
        print(
            label,
            len(arr),
            "rows. Shift in degrees, formal uncertainty, optional BIC gain for separate timing",
        )
        report("Separate sine fits", original_drift(*arr.T[:2], P))
        report("Shared-amplitude sine", timing(*arr.T, 0))
        report("Shared eccentric curve", timing(*arr.T, ECC))
        report("Published K and angle", timing(*arr.T, ECC, fixed=True))
    report("Separate sine fits at 17.76 d", original_drift(t, y, 17.76))
    j = h["tel"] == "j"
    for title, dates, vel, err in [
        ("AVC", t, y, e),
        ("RVC", t, c["rvc_ms"], c["e_rvc_ms"]),
        ("HIRES j", h["jd"][j], h["rv_ms"][j], h["rv_err_ms"][j]),
    ]:
        x = np.column_stack([np.ones(len(dates)), (dates - dates.mean()) / 365.25])
        _, b, s = profile(x, vel, err)
        print(f"{title}, N={len(dates)}, slope {b[1]:+.2f} +/- {s[1]:.2f} m/s/yr")
    b, cov = np.polyfit((t - t.mean()) / 365.25, y - c["rvc_ms"], 1, cov=True)
    print(f"AVC - RVC slope {b[0]:+.2f} +/- {np.sqrt(cov[0, 0]):.2f} m/s/yr")
    if args.expanded or args.feng:
        expanded(good, h, args.feng)
    if args.figure:
        plot(c)


if __name__ == "__main__":
    main()
