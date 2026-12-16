"""Offline checks of the HIP 54639 derived tables. Python 3 and NumPy only."""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def columns(rows, keys):
    return np.array([[float(row[k]) for row in rows] for k in keys.split()])


def fit(x, y, sigma):
    """Return coefficients, inverse normal matrix and weighted residual sum."""
    w = x / sigma[:, None]
    b = np.linalg.lstsq(w, y / sigma, rcond=None)[0]
    r = (y - x @ b) / sigma
    return b, np.linalg.inv(w.T @ w), r @ r


def astrometry():
    rows = read("transits.csv")
    t, angle, pf, y, s, n = columns(
        rows, "epoch_jy scan_angle_deg parallax_factor_al al_mas al_sigma_mas n_ccds"
    )
    assert len(set(r["transit_id"] for r in rows)) == len(t) == 99
    assert sum(n) == 880 and np.all(np.diff(t) > 0)
    groups = np.cumsum(np.diff(t, prepend=t[0]) > 4 / 365.25)
    print(len(t), "transits from", t[0], "to", t[-1], "Julian years")
    dt = (t - 2017.5)[:, None]
    psi = np.deg2rad(angle)

    def harmonic(k):
        return np.column_stack((np.sin(k * psi), np.cos(k * psi)))

    east_north = harmonic(1)
    x = np.column_stack((east_north, pf, dt * east_north, 0.5 * dt**2 * east_north))
    print("5- and 7-parameter chi2", [fit(x[:, :i], y, s)[2] for i in (5, 7)])
    for j, k in ((2, 3), (3, 5)):
        full = np.column_stack((x, harmonic(j), harmonic(k)))
        null = np.delete(full, [5, 6], axis=1)  # Same scan terms, no acceleration.
        b, cov, q = fit(full, y, s)
        reduced = q / (len(t) - len(b))
        a = b[5:7]
        print("Scan harmonics", j, k, "chi2", q, "reduced", reduced,
              "improvement vs null", fit(null, y, s)[2] - q)
        print("East and north (mas/yr^2)", a, "scaled formal SE",
              np.sqrt(np.diag(cov)[5:7] * reduced))
        print("Magnitude", np.linalg.norm(a), "PA deg", np.degrees(np.arctan2(*a)) % 360)
        amplitudes, scores = [], []
        for group in np.unique(groups):
            keep = groups != group
            test = []
            for design in (null, full):
                c = fit(design[keep], y[keep], s[keep])[0]
                test.append(np.sum(((y[~keep] - design[~keep] @ c) / s[~keep])**2))
            amplitudes.append(np.linalg.norm(c[5:7]))
            scores.append(test)
        print("Omission range", min(amplitudes), max(amplitudes),
              "improvements", sum(v < u for u, v in scores), "of", len(scores),
              "held-out chi2 (null, full)", np.sum(scores, axis=0))


def residuals():
    rows = read("residuals.csv")
    for group in ("target", "field", "fast"):
        r = [row for row in rows if row["group"] == group]
        peaks, east, north = columns(r, "peak_e_s east_mas north_mas")
        print(group, len(r), "peak range (e-/s)", min(peaks), max(peaks))
        if group == "target":
            print("Peak offset (mas), PA (deg)", np.hypot(east, north)[0],
                  np.degrees(np.arctan2(east, north))[0] % 360)


def velocities():
    t, rv, s = columns(read("velocities.csv"), "dt_yr_from_J2017_5 rv_kms error_kms")
    b, c, _ = fit(np.column_stack((np.ones_like(t), t)), rv, s)
    print(len(rv), "Gaia RVs, slope and formal error (km/s/yr)", b[1], np.sqrt(c[1, 1]))
    hip, diff, err = columns(read("rv_offsets.csv"), "hip gaia_minus_latham_kms formal_error_kms")
    target = hip == 54639
    controls = diff[~target]
    print("Gaia minus Latham and formal error (km/s)", diff[target][0], err[target][0])
    print(len(controls), "comparison stars, median and max (km/s)",
          np.median(controls), max(controls), "target minus median", diff[target][0] - np.median(controls))


if __name__ == "__main__":
    astrometry()
    residuals()
    velocities()
