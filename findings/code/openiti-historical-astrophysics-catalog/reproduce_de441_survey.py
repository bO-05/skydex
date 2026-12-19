#!/usr/bin/env python3
"""
Portable NASA JPL DE441 + Morrison et al. (2021) Table S15 (v. 2020) verification script.
Requires: numpy, skyfield, and JPL de441_part-1.bsp (downloadable from JPL NAIF / Skyfield).
Usage: python3 <script.py> [--ephem de441_part-1.bsp]
"""
import argparse, math
import numpy as np
from skyfield.api import GREGORIAN_START, load, wgs84, Star
from skyfield.eclipselib import lunar_eclipses

R_SUN_KM = 696340.0
R_MOON_UMBRAL_KM = 1736.645  # IAU umbral radius k = 0.272281 * 6378.1366 km
R_MOON_MEAN_KM = 1737.4      # IAU mean lunar radius k = 0.27240
OMEGA_DEG_S = 360.0 / 86164.09053

# Official Morrison, Stephenson, Hohenkerk & Zawilski (2021, Proc. R. Soc. A 477: 20200776) Table S15 (v. 2020)
TABLE_S15 = [
    ( 400.0, 1000.0, 6535.116, -5671.519, -298.291, 1085.087),
    (1000.0, 1150.0, 1650.393,  -753.210,  184.811,  -25.346),
    (1150.0, 1300.0, 1056.647,  -459.628,  108.771,  -24.641),
    (1300.0, 1500.0,  681.149,  -421.345,   61.953,  -29.414),
    (1500.0, 1600.0,  292.343,  -192.841,   -6.572,   16.197),
    (1600.0, 1650.0,  109.127,   -78.697,   10.505,    3.018),
    (1720.0, 1800.0,   12.068,     2.507,   41.731,  -37.939),
]

def delta_t_s15(year: float) -> float:
    for k0, k1, a0, a1, a2, a3 in TABLE_S15:
        if k0 <= year <= k1:
            u = (year - k0) / (k1 - k0)
            return a0 + u * (a1 + u * (a2 + u * a3))
    u = (year - 1825.0) / 100.0
    return -320.0 + 32.5 * u * u

def circle_overlap(rs: float, rm: float, sep: float) -> float:
    if sep >= rs + rm: return 0.0
    if sep <= abs(rs - rm): return 1.0 if rm >= rs else (rm / rs) ** 2
    a1 = math.acos(max(-1.0, min(1.0, (sep*sep + rs*rs - rm*rm) / (2*sep*rs))))
    a2 = math.acos(max(-1.0, min(1.0, (sep*sep + rm*rm - rs*rs) / (2*sep*rm))))
    area = rs*rs*a1 + rm*rm*a2 - 0.5*math.sqrt(max(0.0, (-sep+rs+rm)*(sep+rs-rm)*(sep-rs+rm)*(sep+rs+rm)))
    return area / (math.pi * rs * rs)

def eval_eclipse(eph, ts, jd_tt_grid, lat, lon, dt_s, r_moon_km=R_MOON_UMBRAL_KM):
    t = ts.tt_jd(jd_tt_grid)
    lon_eff = lon - OMEGA_DEG_S * (dt_s - float(np.mean(t.delta_t)))
    obs = eph["earth"] + wgs84.latlon(lat, lon_eff)
    sun = obs.at(t).observe(eph["sun"]).apparent()
    moon = obs.at(t).observe(eph["moon"]).apparent()
    sep = sun.separation_from(moon).radians
    rs = np.arcsin(R_SUN_KM / sun.distance().km)
    rm = np.arcsin(r_moon_km / moon.distance().km)
    mag = (rs + rm - sep) / (2.0 * rs)
    alt = sun.altaz()[0].degrees
    obsc = np.array([circle_overlap(float(a), float(b), float(c)) for a, b, c in zip(rs, rm, sep)])
    return mag, obsc, alt, rs, rm

def local_peak(eph, ts, jd_tt_max, lat, lon, dt_s, r_moon_km=R_MOON_UMBRAL_KM):
    g0 = jd_tt_max + np.linspace(-4/24, 4/24, 241)
    m0, _, _, _, _ = eval_eclipse(eph, ts, g0, lat, lon, dt_s, r_moon_km)
    t0 = float(g0[int(np.argmax(m0))])
    g1 = t0 + np.linspace(-6/1440, 6/1440, 721)  # 1-second resolution
    m1, o1, a1, rs, rm = eval_eclipse(eph, ts, g1, lat, lon, dt_s, r_moon_km)
    idx = int(np.argmax(m1))
    tot_s = int(np.sum((m1 >= 1.0) & (rm >= rs) & (a1 > -0.85)))
    lmt = ((((float(g1[idx]) - dt_s/86400.0) + 0.5) % 1.0) * 24.0 + lon/15.0) % 24.0
    return float(m1[idx]), float(o1[idx]), tot_s, lmt, float(a1[idx]), float(g1[idx])

PRE1650_ECLIPSES = [
    ("732-03-01 Mecca",    732.16,  1988481.072106, 21.4225, 39.8262),
    ("1176-04-11 Aleppo", 1176.28,  2150692.749664, 36.2021, 37.1343),
    ("1187-09-04 Aleppo", 1187.68,  2154855.994861, 36.2021, 37.1343),
    ("1337-03-03 Damascus",1337.17, 2209458.861586, 33.5138, 36.2765),
    ("1433-06-17 Aleppo", 1433.46,  2244629.117153, 36.2021, 37.1343),
    ("1434-06-07 Sa'da",  1434.43,  2244983.837037, 16.9402, 43.7639),
    ("1488-07-09 Cairo",  1488.52,  2264739.764479, 30.0444, 31.2357),
    ("1593-05-30 Sanaa",  1593.41,  2303041.046887, 15.3694, 44.1910),
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ephem", default="de441_part-1.bsp", help="Path to JPL DE441 part-1 BSP file")
    args = ap.parse_args()
    ts = load.timescale()
    eph = load(args.ephem)
    print("Pre-1650 OpenITI Eclipses on Morrison et al. (2021) Table S15 (IAU umbral k=0.272281, 1s grid):")
    for lbl, yr, jd_max, lat, lon in PRE1650_ECLIPSES:
        dt = delta_t_s15(yr)
        mag, obsc, tot_s, lmt, alt, _ = local_peak(eph, ts, jd_max, lat, lon, dt)
        print(f"  {lbl:20s} | S15={dt:6.1f}s | m={mag:.4f} ({obsc*100:5.2f}%) | tot={tot_s:3d}s | {int(lmt):02d}:{int((lmt%1)*60):02d} LMT | alt={alt:5.2f} deg")
    # Separate textual check, outside the eight pre-1650 rotation brackets.
    # 8 May 1491 Julian, 12:00 TT = JD 2265773.0. Search ±4 h from noon.
    dt1491 = delta_t_s15(1491 + 127.5 / 365)
    mag, obsc, tot_s, *_ = local_peak(eph, ts, 2265773.0, 30.0444, 31.2357, dt1491)
    print(f"  1491-05-08 Cairo (textual check) | S15={dt1491:.1f}s | m={mag:.4f} ({obsc*100:.2f}%) | tot={tot_s}s")
    # Find maximum in TT. Apply the rotation model once, to the observer.
    # Compare NASA LEcat5 07864 (9 July 1256, 06:59:02 TD, Julian).
    tscale = load.timescale(delta_t=delta_t_s15(1256.52))
    tscale.julian_calendar_cutoff = GREGORIAN_START
    times, kinds, _ = lunar_eclipses(tscale.tt(1256, 7, 1), tscale.tt(1256, 7, 15), eph)
    if len(times) != 1 or kinds[0] != 1:
        raise RuntimeError("Expected one partial lunar eclipse")
    peak = times[0]
    print("  Lunar maximum:", peak.tt_strftime("%Y-%m-%d %H:%M:%S TT"),
          peak.ut1_strftime("(%H:%M:%S UT1)"))
    for city, lat, lon in [("Damascus", 33.5138, 36.2765), ("Huth", 16.21, 43.98)]:
        here = (eph["earth"] + wgs84.latlon(lat, lon)).at(peak)
        moon = here.observe(eph["moon"]).apparent().altaz()[0].degrees
        sun = here.observe(eph["sun"]).apparent().altaz()[0].degrees
        print(f"  {city:8s} | Moon alt = {moon:+.2f} deg | Sun alt = {sun:+.2f} deg")
        if not moon < 0 < sun:
            raise RuntimeError(f"Check daylight geometry at {city}")

if __name__ == "__main__":
    main()
