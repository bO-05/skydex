"""Fit A1 from measured sky positions and test four withheld nights.

Use Python 3.12 and the two JPL kernels listed in README.md. The only starting
state comes from the 2018 pair of nights. Neither the published elements nor the
forecast table is used to initialize, weight or select a fit.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple

import assist
import numpy as np
import rebound
from astropy import units as u
from astropy.coordinates import EarthLocation
from astropy.time import Time
from astropy.utils import iers

HERE = Path(__file__).resolve().parent
KERNELS = {
    "linux_p1550p2650.440": "29915576d0a6555766b99485ac3056ee415e86df4fce282611c31afb329ad062",
    "sb441-n16.bsp": "919d612ce3c72a78fc7158f9120156542d0f21e6b8b052e4c1339c759747fd90",
}
# State vectors are barycentric ICRS coordinates in au and au per day.
# Step sizes scale the three positions and three velocities for central differences.
STEPS = np.array([1.5e-7] * 3 + [1e-9] * 3)
EPOCH = 61200.0 - 51544.5  # MJD 61200.0 TDB in days since J2000
Row = dict[str, str]
Array = np.ndarray
Sky = Callable[[Array], Array]


class Visit(NamedTuple):
    jd: float
    stn: str


FORCES = ("SUN", "PLANETS", "ASTEROIDS", "EARTH_HARMONICS", "SUN_HARMONICS", "GR_EIH")


def station_vectors(lines: list[str]) -> dict[str, Array]:
    """Read MPC longitude and the two parallax constants as Earth-fixed km."""
    stations = {}
    for line in lines:
        try:
            angle = np.deg2rad(float(line[4:13]))
            radius, height = float(line[13:21]), float(line[21:30])
        except ValueError as exc:
            raise ValueError(f"Invalid station constants for {line[:3]}") from exc
        if line[:3] in stations:
            raise ValueError(f"Duplicate station {line[:3]}")
        stations[line[:3]] = (
            np.array([radius * np.cos(angle), radius * np.sin(angle), height]) * 6378.137
        )
    return stations


class AssistModel:
    """Propagate massless trial orbits and predict topocentric sky directions."""

    def __init__(self, planets: Path, asteroids: Path, stations: Path) -> None:
        self.stations = station_vectors(stations.read_text(encoding="ascii").splitlines())
        self.ephem = assist.Ephem(str(planets), str(asteroids))
        self.c = self.ephem.CLIGHT * 86400 / self.ephem.AU

    def _body(self, body: str, times: Array) -> Array:
        return np.array([self.ephem.get_particle(body, float(t)).xyz for t in times])

    def prepare(self, epoch: float, visits: tuple[Visit, ...]) -> Sky:
        """Cache observer positions and reception times for a batch of trial states."""
        if any(v.stn not in self.stations for v in visits):
            raise ValueError("Unknown or moving observatory")
        terrestrial = np.array([self.stations[v.stn] for v in visits])
        with iers.conf.set_temp("auto_download", False):
            utc = Time([v.jd for v in visits], scale="utc", format="jd")
            times = utc.tdb.jd - 2451545.0
            location = EarthLocation.from_geocentric(*terrestrial.T, unit=u.km)
            site_offsets = location.get_gcrs_posvel(utc)[0].xyz.to_value(u.au).T
        observer = self._body("Earth", times) + site_offsets
        return self.prepare_barycentric(epoch, times, observer)

    def prepare_barycentric(self, epoch: float, times: Array, observer: Array) -> Sky:
        """Predict from one barycentric ICRS observer vector per reception time.

        Times and state epoch use TDB days since JD 2451545.0. Positions are
        in au. Only the asteroid is evaluated at the retarded emission time.
        The returned function maps (trials, 6) to (trials, observations, 2)
        in right ascension and declination, both in degrees.
        """
        times = np.array(times, dtype=float, copy=True)
        observer = np.array(observer, dtype=float, copy=True)
        if (
            times.ndim != 1
            or not times.size
            or observer.shape != (times.size, 3)
            or not np.isfinite(times).all()
            or not np.isfinite(observer).all()
            or not np.isfinite(epoch)
            or np.any(abs(times) > 50000)
        ):
            raise ValueError("Expected finite TDB day offsets and one xyz vector per epoch")
        sun = self._body("Sun", times)

        def sky(states: Array) -> Array:
            rv = self.propagate(states, epoch, times)
            pos = rv[:, :, :3] - observer[:, None, :]
            solar = rv[:, :, :3] - sun[:, None, :]
            acc = (
                -0.00029591220828412
                * solar
                / np.linalg.norm(solar, axis=-1, keepdims=True) ** 3
            )
            # Short emission-time Taylor series used in the archived comparisons.
            ray = pos
            for _ in range(4):
                delay = np.linalg.norm(ray, axis=-1, keepdims=True) / self.c
                ray = pos - delay * (rv[:, :, 3:] - 0.5 * delay * acc)
            x, y, z = np.moveaxis(ray, -1, 0)
            ra = np.arctan2(y, x) % (2 * np.pi)
            dec = np.arctan2(z, np.hypot(x, y))
            return np.rad2deg(np.stack((ra, dec), axis=-1)).swapaxes(0, 1)

        return sky

    def propagate(self, states: Array, epoch: float, times: Array) -> Array:
        """Integrate outward from the epoch in both directions, retaining input order."""
        rv = np.empty((len(times), len(states), 6))
        for sign in (-1, 1):
            ids = np.flatnonzero(times < epoch if sign < 0 else times >= epoch)
            if not ids.size:
                continue
            sim = rebound.Simulation()
            sim.t = epoch
            extras = assist.Extras(sim, self.ephem)
            extras.forces = list(FORCES)
            sim.dt = sign * 0.5
            for x, y, z, vx, vy, vz in states:
                sim.add(x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)
            for i in ids[np.argsort(times[ids])[::sign]]:
                if sim.t != times[i]:
                    sim.integrate(float(times[i]))
                sim.serialize_particle_data(xyzvxvyvz=rv[i])
        return rv


def offsets(predicted: Array, reference: Array) -> Array:
    """Project predicted minus observed onto local east and north, in arcseconds.

    Both arrays end in (RA, Dec) in degrees. The two-component norm is the
    great-circle separation, including for points across the RA wrap.
    """
    a, d = np.moveaxis(np.deg2rad(predicted), -1, 0)
    a0, d0 = np.moveaxis(np.deg2rad(reference), -1, 0)
    east = np.cos(d) * np.sin(a - a0)
    north = np.sin(d) * np.cos(d0) - np.cos(d) * np.sin(d0) * np.cos(a - a0)
    dot = np.sin(d) * np.sin(d0) + np.cos(d) * np.cos(d0) * np.cos(a - a0)
    norm = np.hypot(east, north)
    if np.any((norm < 1e-14) & (dot < 0)):
        raise ValueError("Undefined direction at the antipode")
    angle = np.arctan2(norm, dot)
    scale = np.divide(angle, norm, out=np.ones_like(norm), where=norm > 0)
    return np.rad2deg(np.stack((east * scale, north * scale), axis=-1)) * 3600


def rms(errors: Array) -> float:
    if not errors.size or not np.isfinite(errors).all():
        raise ValueError("Expected finite residuals")
    return float(np.sqrt(np.mean(np.sum(errors**2, axis=-1))))


Residual = Callable[[Array], Array]


class FitError(ValueError):
    """A start failed to yield a numerically usable local solution."""


@dataclass(frozen=True)
class Solution:
    state: Array
    residuals: Array
    covariance: Array
    iterations: int


def stencil(x: Array, steps: Array) -> Array:
    delta = np.diag(steps)
    return np.vstack((x, x + delta, x - delta))


def slopes(values: Array) -> Array:
    """Derivatives per finite-difference step, with parameter axis last."""
    plus, minus = np.split(values[1:], 2)
    return np.moveaxis((plus - minus) / 2, 0, -1)


def minimize(residual: Residual, initial: Array, steps: Array, *, limit: int = 100) -> Solution:
    """Damped Gauss-Newton iteration with an SVD of the scaled Jacobian.

    Each trial has two residuals per observation. At convergence, estimate
    the common coordinate variance from residual sum of squares / (2N - 6).
    """
    x = np.asarray(initial, dtype=float)
    if x.ndim != 1 or steps.shape != x.shape or not np.all(steps > 0):
        raise ValueError("Invalid parameter scales")
    for iteration in range(limit):
        batch = residual(stencil(x, steps))
        if batch.ndim != 2 or len(batch) != 2 * x.size + 1 or batch.shape[1] <= x.size:
            raise FitError("Insufficient residual degrees of freedom or bad batch shape")
        if not np.isfinite(batch).all():
            raise FitError("Nonfinite model")
        y = batch[0]
        cost = float(y @ y)
        try:
            u, s, vh = np.linalg.svd(slopes(batch), full_matrices=False)
        except np.linalg.LinAlgError as exc:
            raise FitError("SVD failed") from exc
        if s[-1] <= 1e-12 * s[0]:
            raise FitError("Rank deficient or ill-conditioned")
        inverse = (vh.T / s) * steps[:, None]
        update = -inverse @ (u.T @ y)
        # Only accept convergence at the point where the Jacobian was evaluated.
        if np.max(np.abs(update / steps)) < 1e-4 or np.linalg.norm(u.T @ y) < 1e-5 * np.sqrt(
            cost
        ):
            variance = cost / (len(y) - len(x))
            return Solution(
                x,
                y,
                (inverse @ inverse.T) * variance,
                iteration + 1,
            )
        for k in range(9):
            trial = x + update / 2**k
            test = residual(trial[None, :])[0]
            if float(test @ test) < cost:
                x = trial
                break
        else:
            raise FitError("No descent step")
    raise FitError("Iteration limit")


# Barycentric seed fitted to the March and April 2018 measurements alone.
# The grid search started this trial at 2.5 au with zero radial velocity.
INITIAL = np.array(
    [
        -2.1607148125704736,
        -0.5587156482468575,
        -0.06363284438971155,
        0.004171927257178087,
        -0.010514061085765669,
        -0.0035830757180615263,
    ]
)
T0 = 6650.995233259047  # TDB days since J2000


def schedule(rows: list[Row]) -> tuple[Visit, ...]:
    return tuple(Visit(float(r["jd_utc"]), r["station"]) for r in rows)


def directions(rows: list[Row], *, peaks: bool = False) -> Array:
    """Choose one position per exposure. Only the CFHT rows have a second estimate."""

    def coordinates(row: Row) -> tuple[float, float]:
        prefix = "peak_" if peaks and row["exposure"] else ""
        return float(row[prefix + "ra_deg"]), float(row[prefix + "dec_deg"])

    return np.array([coordinates(r) for r in rows])


def refine(
    model: AssistModel, epoch: float, rows: list[Row], seed: Array, *, peaks: bool = False
) -> Solution:
    """Refine the six Cartesian state components with equal coordinate weights."""
    predict = model.prepare(epoch, schedule(rows))
    observed = directions(rows, peaks=peaks)

    def residual(states: Array) -> Array:
        return offsets(predict(states), observed).reshape(len(states), -1)

    return minimize(residual, seed, STEPS)


def elements(model: AssistModel, states: Array) -> Array:
    """Convert barycentric states at the comparison epoch to heliocentric elements.

    For A1's inclined elliptical orbit, the ascending node and perihelion are
    well defined. Output columns match orbit.json (au, dimensionless, degrees).
    """
    sun = model.ephem.get_particle("Sun", EPOCH)
    obliquity = np.radians(84381.448 / 3600)
    sn, cs = np.sin(obliquity), np.cos(obliquity)
    rotation = np.array([[1, 0, 0], [0, cs, -sn], [0, sn, cs]])
    relative = (states - np.r_[sun.xyz, sun.vxyz]).reshape(-1, 2, 3) @ rotation
    r, v = relative[:, 0], relative[:, 1]
    radius = np.linalg.norm(r, axis=1)
    a = 1 / (2 / radius - np.sum(v * v, axis=1) / sun.m)
    angular_momentum = np.cross(r, v)
    normal = angular_momentum / np.linalg.norm(angular_momentum, axis=1, keepdims=True)
    node = np.arctan2(normal[:, 0], -normal[:, 1])
    inclination = np.arccos(np.clip(normal[:, 2], -1, 1))
    eccentricity = np.cross(v, angular_momentum) / sun.m - r / radius[:, None]
    e = np.linalg.norm(eccentricity, axis=1)
    if not np.all((a > 0) & (e > 0) & (e < 1)):
        raise FitError("Expected an elliptical orbit with nonzero eccentricity")
    ascending = np.column_stack((np.cos(node), np.sin(node), np.zeros_like(node)))
    transverse = np.cross(normal, ascending)
    peri = np.arctan2(
        np.sum(transverse * eccentricity, axis=1), np.sum(ascending * eccentricity, axis=1)
    )
    # Kepler's equation with e sin E from the radial velocity and e cos E from r.
    e_sin = np.sum(r * v, axis=1) / np.sqrt(sun.m * a)
    mean = np.arctan2(e_sin, 1 - radius / a) - e_sin
    angles = np.degrees(np.column_stack((inclination, node, peri, mean))) % 360
    return np.column_stack((a, e, angles))


def element_errors(model: AssistModel, fit: Solution) -> tuple[Array, Array]:
    """Propagate the full state covariance along its six Cholesky directions."""
    delta = np.linalg.cholesky(fit.covariance).T
    batch = np.vstack((fit.state, fit.state + delta, fit.state - delta))
    values = elements(model, batch)
    # Keep angular differences continuous across the 0/360 degree boundary.
    values[1:, 2:] = (values[1:, 2:] - values[0, 2:] + 180) % 360 - 180
    sigma = np.linalg.norm(slopes(values), axis=1)
    return values[0], sigma


def forecast(
    model: AssistModel, early: list[Row], train: list[Row], test: list[Row]
) -> tuple[Array, Array]:
    """Fit through 2022, then score all three alternatives at the same 14 epochs."""
    middle = [r for r in train if r["utc"][:4] in {"2018", "2019"}]
    clean = [r for r in early if r["exposure"] != "765426"]
    if len(clean) != 5:
        raise ValueError("Expected one CFHT exposure numbered 765426")
    seed = refine(model, T0, middle, INITIAL).state
    baseline = refine(model, T0, train, seed).state
    extended = refine(model, T0, early + train, baseline, peaks=True).state
    trimmed = refine(model, T0, clean + train, baseline, peaks=True).state
    predict = model.prepare(T0, schedule(test))
    predicted = predict(np.stack([baseline, extended, trimmed]))
    errors = np.linalg.norm(offsets(predicted, directions(test)), axis=-1).T
    return baseline, errors


def check_predictions(test: list[Row], errors: Array) -> None:
    """Compare the three predicted separations for every withheld observation."""
    with (HERE / "forecast.csv").open(encoding="utf-8", newline="") as stream:
        reference = list(csv.DictReader(stream))
    columns = ("base_arcsec", "with_2004_arcsec", "omit_765426_arcsec")
    print("UTC                          Baseline    Add 2004   Omit 765426   (arcsec)")
    for obs, old, new in zip(test, reference, errors, strict=True):
        if any(obs[k] != old[k] for k in ("jd_utc", "station", "tracklet")):
            raise ValueError(f"Forecast rows disagree at {obs['utc']}")
        print(obs["utc"], *(f"{x:11.6f}" for x in new))
        np.testing.assert_allclose(
            new,
            [float(old[c]) for c in columns],
            rtol=0,
            atol=1e-4,
            err_msg=f"Forecast mismatch at {obs['utc']}",
        )
    print("RMS in arcseconds", np.sqrt(np.mean(errors**2, axis=0)))
    print(
        f"Improved {np.count_nonzero(errors[:, 1] < errors[:, 0])} of {len(test)} predictions"
    )


def check_orbits(
    model: AssistModel, baseline: Array, later: list[Row], early: list[Row]
) -> None:
    """Restore the four withheld nights and refit with the CFHT profile measurements."""
    seed = model.propagate(baseline[None, :], T0, np.array([EPOCH]))[0, 0]
    reference = json.loads((HERE / "orbit.json").read_text(encoding="utf-8"))
    if reference["epoch_mjd_tdb"] != EPOCH + 51544.5:
        raise ValueError("Inconsistent comparison epoch")
    for sample in (later, early + later):
        fit = refine(model, EPOCH, sample, seed)
        seed = fit.state
        radial_rms = rms(fit.residuals.reshape(-1, 2))
        values, sigma = element_errors(model, fit)
        expected = reference["fits"][str(len(sample))]
        print(f"{len(sample)} positions, RMS {radial_rms:.9f}″, {fit.iterations} iterations")
        for name, value, uncertainty in zip(reference["units"], values, sigma, strict=True):
            print(f"  {name:10} {value:.12g} ± {uncertainty:.5g}")
        # These are numerical replay tolerances, separate from measurement errors.
        np.testing.assert_allclose(radial_rms, expected["rms_arcsec"], atol=1e-5, rtol=0)
        np.testing.assert_allclose(sigma, expected["sigma"], rtol=1e-3, atol=0)
        shift = (values - expected["values"]) / expected["sigma"]
        if not np.all(np.abs(shift) < 0.01):
            raise FitError(f"{len(sample)}-position elements changed by {shift} formal sigma")
        if len(sample) == 35:
            predict = model.prepare(EPOCH, schedule(early))
            miss = np.linalg.norm(offsets(predict(seed[None, :])[0], directions(early)), axis=1)
            print("CFHT offsets from the ten-night fit in arcseconds", miss)
            np.testing.assert_allclose(
                miss,
                [float(r["itf_prediction_offset_arcsec"]) for r in early],
                rtol=0,
                atol=1e-3,
            )


def run(kernel_dir: Path) -> None:
    """Use local, checksum-verified JPL kernels. No files are downloaded or modified."""
    for name, expected in KERNELS.items():
        with (kernel_dir / name).open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError(f"SHA-256 mismatch for {name}")
    model = AssistModel(
        kernel_dir / "linux_p1550p2650.440", kernel_dir / "sb441-n16.bsp", HERE / "stations.txt"
    )
    with (HERE / "positions.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    early = [r for r in rows if r["utc"][:4] == "2004"]
    train = [r for r in rows if "2014" <= r["utc"][:4] <= "2022"]
    test = [r for r in rows if r["utc"][:4] in {"2025", "2026"}]
    if (len(rows), len(set(schedule(rows))), len(early), len(train), len(test)) != (
        41,
        41,
        6,
        21,
        14,
    ):
        raise ValueError("Check observation counts, times and station codes")
    baseline, errors = forecast(model, early, train, test)
    check_predictions(test, errors)
    check_orbits(model, baseline, train + test, early)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kernels", type=Path, help="Directory containing both JPL ephemerides")
    run(parser.parse_args().kernels)
