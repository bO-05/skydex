#!/usr/bin/env python3
"""Refit the 2-night, 8-epoch topocentric (F51) 2-body Keplerian orbit of TYC0001
directly from the bundled ADES PSV astrometry file.

Usage:
    python3 findings/code/tyc0001-ps1-dr2-inner-mba/reproduce.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import astropy.units as u
import numpy as np
from astropy.coordinates import EarthLocation, get_body_barycentric
from astropy.time import Time
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

GM_SUN = 0.0002959122082855911  # AU^3 / day^2 (Gaussian k^2)
C_AU_DAY = 173.1446326846693    # AU / day
OBLIQUITY_J2000 = math.radians(23.4392911)


def load_ades_psv(path: Path) -> list[dict[str, float | str]]:
    obs: list[dict[str, float | str]] = []
    header: list[str] | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("!"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if header is None:
            header = parts
            continue
        row = dict(zip(header, parts))
        t = Time(row["obsTime"], format="isot", scale="utc")
        obs.append({
            "obsTime": row["obsTime"],
            "mjd": float(t.mjd),
            "jd": float(t.jd),
            "ra": float(row["ra"]),
            "dec": float(row["dec"]),
            "mag": float(row["mag"]),
            "band": row["band"],
        })
    obs.sort(key=lambda x: float(x["mjd"]))
    return obs


def f51_heliocentric_xyz(mjds: np.ndarray) -> np.ndarray:
    loc = EarthLocation.from_geodetic(lon=-156.2570 * u.deg, lat=20.7075 * u.deg, height=3055.0 * u.m)
    t = Time(mjds, format="mjd", scale="utc")
    r_earth = get_body_barycentric("earth", t).xyz.to_value(u.AU).T
    r_sun = get_body_barycentric("sun", t).xyz.to_value(u.AU).T
    r_topo = loc.get_gcrs(t).cartesian.xyz.to_value(u.AU).T
    return (r_earth - r_sun) + r_topo


def unit_vec(ra_deg: float, dec_deg: float) -> np.ndarray:
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    return np.array([math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra), math.sin(dec)], dtype=float)


def propagate_2body(r0: np.ndarray, v0: np.ndarray, dts: np.ndarray) -> np.ndarray:
    t_min, t_max = float(np.min(dts)) - 0.05, float(np.max(dts)) + 0.05

    def rhs(_t: float, y: np.ndarray) -> np.ndarray:
        r = y[:3]
        rn = float(np.linalg.norm(r))
        return np.concatenate([y[3:], -GM_SUN * r / (rn ** 3)])

    y0 = np.concatenate([r0, v0])
    out = np.zeros((len(dts), 3), dtype=float)
    pos_idx = np.where(dts >= 0)[0]
    neg_idx = np.where(dts < 0)[0]
    if len(pos_idx) > 0:
        sol = solve_ivp(rhs, (0.0, t_max), y0, t_eval=dts[pos_idx], rtol=1e-11, atol=1e-13)
        out[pos_idx] = sol.y[:3].T
    if len(neg_idx) > 0:
        sol = solve_ivp(rhs, (0.0, t_min), y0, t_eval=dts[neg_idx][::-1], rtol=1e-11, atol=1e-13)
        out[neg_idx] = sol.y[:3].T[::-1]
    return out


def state_to_ecliptic_elements(r: np.ndarray, v: np.ndarray, epoch_jd: float) -> dict[str, float | bool]:
    R_ecl = np.array([
        [1.0, 0.0, 0.0],
        [0.0, math.cos(OBLIQUITY_J2000), math.sin(OBLIQUITY_J2000)],
        [0.0, -math.sin(OBLIQUITY_J2000), math.cos(OBLIQUITY_J2000)],
    ])
    re, ve = R_ecl @ r, R_ecl @ v
    rn = float(np.linalg.norm(re))
    vn2 = float(np.dot(ve, ve))
    energy = 0.5 * vn2 - GM_SUN / rn
    a = -GM_SUN / (2.0 * energy)
    h = np.cross(re, ve)
    hn = float(np.linalg.norm(h))
    k_vec = np.array([0.0, 0.0, 1.0])
    n_vec = np.cross(k_vec, h)
    nn = float(np.linalg.norm(n_vec))
    e_vec = np.cross(ve, h) / GM_SUN - re / rn
    e = float(np.linalg.norm(e_vec))
    inc = math.degrees(math.acos(max(-1.0, min(1.0, h[2] / hn))))
    node = math.degrees(math.acos(max(-1.0, min(1.0, n_vec[0] / nn)))) if nn > 1e-12 else 0.0
    if n_vec[1] < 0:
        node = 360.0 - node
    peri = math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(n_vec, e_vec)) / (nn * e))))) if (nn > 1e-12 and e > 1e-12) else 0.0
    if e_vec[2] < 0:
        peri = 360.0 - peri
    nu = math.acos(max(-1.0, min(1.0, float(np.dot(e_vec, re)) / (e * rn))))
    if float(np.dot(re, ve)) < 0:
        nu = 2.0 * math.pi - nu
    cos_E = (e + math.cos(nu)) / (1.0 + e * math.cos(nu))
    sin_E = (math.sqrt(max(0.0, 1.0 - e * e)) * math.sin(nu)) / (1.0 + e * math.cos(nu))
    E = math.atan2(sin_E, cos_E)
    M0 = math.degrees((E - e * math.sin(E)) % (2.0 * math.pi))
    n_deg_day = math.degrees(math.sqrt(GM_SUN / (a ** 3)))
    return {
        "a": round(a, 6),
        "e": round(e, 6),
        "i": round(inc, 4),
        "node": round(node, 4),
        "peri": round(peri, 4),
        "M0": round(M0, 4),
        "n": round(n_deg_day, 6),
        "epoch": round(epoch_jd, 6),
        "q_au": round(a * (1.0 - e), 4),
        "Q_au": round(a * (1.0 + e), 4),
        "is_bound": bool(energy < 0 and 0.0 <= e < 1.0),
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    obs = load_ades_psv(here / "astrometry.psv")
    mjds = np.array([float(o["mjd"]) for o in obs])
    jds = np.array([float(o["jd"]) for o in obs])
    ras = np.array([float(o["ra"]) for o in obs])
    decs = np.array([float(o["dec"]) for o in obs])
    r_obs = f51_heliocentric_xyz(mjds)
    t0 = mjds[0]
    dts = mjds - t0
    u_obs = np.array([unit_vec(float(o["ra"]), float(o["dec"])) for o in obs])

    def residuals(params: np.ndarray) -> np.ndarray:
        r0, v0 = params[:3], params[3:]
        r_ast = propagate_2body(r0, v0, dts)
        rho = np.linalg.norm(r_ast - r_obs, axis=1)
        r_ast = propagate_2body(r0, v0, dts - rho / C_AU_DAY)
        rho_vec = r_ast - r_obs
        rho = np.linalg.norm(rho_vec, axis=1)
        ra_p = np.degrees(np.arctan2(rho_vec[:, 1], rho_vec[:, 0])) % 360.0
        dec_p = np.degrees(np.arcsin(np.clip(rho_vec[:, 2] / rho, -1.0, 1.0)))
        dra = ((ra_p - ras + 180.0) % 360.0 - 180.0) * np.cos(np.radians(decs)) * 3600.0
        ddec = (dec_p - decs) * 3600.0
        return np.concatenate([dra, ddec])

    rho0 = 0.7
    r0_init = r_obs[0] + rho0 * u_obs[0]
    r_end_init = r_obs[-1] + rho0 * u_obs[-1]
    v0_init = (r_end_init - r0_init) / (mjds[-1] - mjds[0])
    sol = least_squares(residuals, np.concatenate([r0_init, v0_init]), max_nfev=400)
    r_sky = residuals(sol.x)
    n = len(obs)
    rms = float(math.sqrt(np.mean(r_sky[:n] ** 2 + r_sky[n:] ** 2)))
    max_res = float(np.max(np.abs(r_sky)))
    rho_fit = float(np.linalg.norm(sol.x[:3] - r_obs[0]))
    el = state_to_ecliptic_elements(sol.x[:3], sol.x[3:], float(jds[0]))

    result = {
        "designation": "TYC0001",
        "mpc_submission_id": "2026-12-17T13:25:28.759_0000CQIj",
        "observatory": "F51",
        "n_epochs": n,
        "arc_days": round(float(mjds[-1] - mjds[0]), 4),
        "rho0_au": round(rho_fit, 4),
        "rms_arcsec": round(rms, 4),
        "max_residual_arcsec": round(max_res, 4),
        "elements_j2000_ecliptic": el,
        "obs_jd": [round(float(x), 6) for x in jds],
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
